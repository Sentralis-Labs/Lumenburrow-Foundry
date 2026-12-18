from pathlib import Path
import tempfile
import unittest

from quality.stages import Session, Stage, impact


class Checkpoints(unittest.TestCase):
    def test_dependencies(self):
        stages = [Stage("mesh",("source/mesh.py",)),
                  Stage("render",("camera",),("mesh",)), Stage("pixels",("atlas",))]
        self.assertEqual(impact(stages,{"camera"}),{"render"})
        self.assertEqual(impact(stages,{"source/mesh.py"}),{"mesh","render"})
        self.assertEqual(impact(stages,{"docs/a.md"}),set())
        self.assertEqual(len(impact(stages,{"unknown"})),3)

    def test_resume(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp)/"input"
            source.write_text("original")
            task = Stage("delivery",(str(source),))
            def run():
                session = Session(tmp, {"tool":"1"})
                output = session.run(task, lambda p:(p/"ok").write_text(source.read_text()))
                return session.events[-1]["status"], output/"ok"
            self.assertEqual(run()[0],"generated")
            state, file = run()
            self.assertEqual(state,"reused")
            file.write_text("corrupt")
            self.assertEqual(run()[0],"generated")
            source.write_text("updated")
            state, file = run()
            self.assertEqual((state,file.read_text()),("generated","updated"))

    def test_interrupted(self):
        for exc, attempts in [(TimeoutError(),2), (OSError(28,"full"),1),
                              (ValueError("license"),1), (RuntimeError("watchdog"),1)]:
            with tempfile.TemporaryDirectory() as tmp:
                session = Session(tmp, {})
                def broken(p):
                    (p/"partial").touch()
                    raise exc
                self.assertRaises(type(exc),session.run,Stage("partial",()),broken)
                self.assertEqual(len(session.events),attempts)
                self.assertFalse((Path(tmp)/"partial/record.json").exists())

    def test_invalidation(self):
        with tempfile.TemporaryDirectory() as tmp:
            a = Stage("source",())
            b = Stage("output",(),("source",))
            def replay(version):
                session = Session(tmp, {})
                session.run(Stage(a.name,(),version=version),lambda p:(p/"mesh").touch())
                session.run(b,lambda p:(p/"preview").touch())
                return [e["status"] for e in session.events]
            self.assertEqual(replay("1"),["generated"]*2)
            self.assertEqual(replay("1"),["reused"]*2)
            self.assertEqual(replay("2"),["generated"]*2)

    def test_transient_recovers(self):
        with tempfile.TemporaryDirectory() as tmp:
            session = Session(tmp, {})
            def once(p):
                if not session.events:
                    raise ConnectionError()
                (p/"complete").touch()
            session.run(Stage("test",()),once)
            self.assertEqual([e["status"] for e in session.events],["failed","generated"])

    def test_failure_scope(self):
        import subprocess
        from quality.stages import WatchdogStop
        for name,error,category,attempts in (
            ("discover",ValueError("license"),"provenance",1),
            ("geometry",ValueError("normals"),"geometry",1),
            ("collision",ValueError("chair"),"collision",1),
            ("generate",FileNotFoundError("recipe"),"missing input",1),
            ("generate",OSError(28,"disk"),"disk full",1),
            ("engine",subprocess.CalledProcessError(-15,["godot"]),"external stop",1),
            ("render",subprocess.CalledProcessError(-15,["blender"]),"interrupted",2),
            ("render",subprocess.CalledProcessError(1,["blender"]),"subprocess failure",1),
            ("render",WatchdogStop("shutdown"),"watchdog",1),
            ("render",subprocess.TimeoutExpired(["blender"],300),"watchdog",1),
            ("fetch",ConnectionError("runner"),"transient",2),
        ):
            with self.subTest(category=category), tempfile.TemporaryDirectory() as tmp:
                session = Session(tmp,{})
                def fail(out):
                    (out/"partial").write_bytes(b"never reusable")
                    raise error
                stage = Stage(name,())
                self.assertRaises(type(error),session.run,stage,fail)
                self.assertEqual([e["category"] for e in session.events],[category]*attempts)
                self.assertNotIn(name,session.completed)
                self.assertFalse((Path(tmp)/name/"record.json").exists())
                new = Session(tmp,{})
                restored = new.run(stage,lambda p:(p/"good").write_bytes(b"ok"))
                self.assertEqual(new.events[0]["output_bytes"],2)
                self.assertFalse((restored/"partial").exists())

    def test_incremental_matches_clean_after_shared_and_missing_inputs(self):
        from quality.stages import manifest
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            helper, chair, table, camera = (root/n for n in ("helper","chair","table","camera"))
            for file in (helper,chair,table,camera):
                file.write_bytes(file.name.encode())
            graph = (Stage("chair",(str(helper),str(chair))),
                     Stage("table",(str(helper),str(table))),
                     Stage("preview",(str(camera),),("chair","table")),
                     Stage("archive",(),("chair","table","preview")))

            def run(folder):
                session = Session(root/folder,{})
                outputs = {}
                for task in graph:
                    def produce(out):
                        pieces = [Path(i).read_bytes() for i in task.inputs]
                        pieces += [(outputs[n]/"data").read_bytes() for n in task.parents]
                        (out/"data").write_bytes(b"|".join(pieces))
                    outputs[task.name] = session.run(task,produce)
                changed = {e["stage"] for e in session.events if e["status"]=="generated"}
                return changed,{k:manifest(v) for k,v in outputs.items()}

            run("incremental")
            for i,file in enumerate((camera,chair,helper)):
                file.write_bytes(b"revision")
                actual,outputs = run("incremental")
                self.assertEqual(actual,impact(graph,{str(file)}))
                self.assertEqual(outputs,run(f"cold{i}")[1])
            helper.unlink()
            self.assertRaises(FileNotFoundError,run,"incremental")
