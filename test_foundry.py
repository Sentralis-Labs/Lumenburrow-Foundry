import unittest
from foundry import resolve


class Dependencies(unittest.TestCase):
    def test_shared(self):
        db={k:dict(dependencies=d) for k,d in [('a',['b','c']),('b',['c']),('c',[])]}
        self.assertEqual(list(resolve(db,['a','c'])),['c','b','a'])

    def test_invalid(self):
        for dep in ['missing','a']:
            with self.assertRaises(ValueError):
                list(resolve({'a':dict(dependencies=[dep])},['a']))
