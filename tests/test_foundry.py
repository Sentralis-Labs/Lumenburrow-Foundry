import unittest
from foundry import resolve
from tools.plan import plan


class RenderPlan(unittest.TestCase):
    db = {'a': dict(subcategory='a', file='portable/a.glb', preview='README.md')}

    def test_render_scope(self):
        self.assertEqual(plan(self.db, None), (['a'], True))
        self.assertEqual(plan(self.db, {'source/market.py'}), ([], True))
        self.assertEqual(plan(self.db, {'portable/a.glb'}), (['a'], True))
        self.assertEqual(plan(self.db, {'tests/godot_test.py'}), ([], False))


class Dependencies(unittest.TestCase):
    def test_shared(self):
        db={k:dict(dependencies=d) for k,d in [('a',['b','c']),('b',['c']),('c',[])]}
        self.assertEqual(list(resolve(db,['a','c'])),['c','b','a'])

    def test_invalid(self):
        for dep in ['missing','a']:
            with self.assertRaises(ValueError):
                list(resolve({'a':dict(dependencies=[dep])},['a']))
