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
