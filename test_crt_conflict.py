from math import lcm
from random import Random
from unittest import TestCase

from crt_conflict import Schedule, Conflict, solve


def matching(rules, interval):
    return [x for x in interval if all((a*x-b)%m == 0 for a,b,m in rules)]


class Tests(TestCase):
    def test_empty_and_constant(self):
        self.assertEqual(solve([]), Schedule(0,1))
        self.assertEqual(solve([(0,-9,3),(42,-3,1)]), Schedule(0,1))
        self.assertEqual(solve([(1,0,5),(0,1,3)]), Conflict((1,)))

    def test_noninvertible(self):
        self.assertEqual(solve([(6,4,8),(-3,-6,9)]), Schedule(2,12))
        self.assertEqual(solve([(-6,5,9)]), Conflict((0,)))

    def test_conflict(self):
        self.assertEqual(solve([(1,1,6),(1,3,10),(1,4,15)]), Conflict((1,2)))

    def test_signed_windows(self):
        s = Schedule(3,7)
        for a in range(-25,20):
            self.assertEqual(s.first(a), matching([(1,3,7)],range(a,a+7))[0])
            for b in range(a-1,40):
                self.assertEqual(s.count(a,b),len(matching([(1,3,7)],range(a,b))))

    def test_random(self):
        rng = Random(1234)
        for _ in range(2000):
            rules = [(rng.randint(-8,8),rng.randint(-9,9),rng.randint(1,8))
                     for _ in range(rng.randrange(7))]
            width = lcm(*(m for _,_,m in rules))
            actual = solve(iter(rules))
            values = matching(rules,range(width))
            if isinstance(actual,Schedule):
                self.assertEqual(values,list(range(actual.residue,width,actual.period)))
            else:
                self.assertFalse(values)
                bad = [rules[i] for i in actual.indices]
                self.assertFalse(matching(bad,range(width)))
                for i in range(len(bad)):
                    self.assertTrue(matching(bad[:i]+bad[i+1:],range(width)))

    def test_very_large_and_lazy(self):
        m = 10**1000
        self.assertEqual(solve([(1,-1,m),(1,-1,m+1)]),
                         Schedule(m*(m+1)-1,m*(m+1)))
        def feed():
            yield (1,2,4)
            yield (1,3,6)
            raise AssertionError("excess input read")
        self.assertEqual(solve(feed()),Conflict((0,1)))

    def test_errors(self):
        with self.assertRaises(ValueError):
            solve([(1,1,0)])
        with self.assertRaises(TypeError):
            solve([(False,3,8)])
        with self.assertRaises(ValueError):
            Schedule(3,3)
