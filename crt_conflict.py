"""Simultaneous affine congruences with a minimal conflict witness."""
from dataclasses import dataclass
from math import gcd
from typing import Iterable


def _integer(value):
    if type(value) is not int:
        raise TypeError("expected integers, not booleans or other numeric types")
    return value


@dataclass(frozen=True)
class Schedule:
    """Exactly the integers x congruent to residue modulo period."""

    residue: int
    period: int

    def __post_init__(self):
        if not 0 <= _integer(self.residue) < _integer(self.period):
            raise ValueError("expected 0 <= residue < period")

    def first(self, lo: int) -> int:
        """The smallest solution >= lo."""
        return _integer(lo)+(self.residue-lo)%self.period

    def count(self, lo: int, hi: int) -> int:
        """Number of solutions in [lo, hi)."""
        return max(0, (_integer(hi)-1-self.first(lo))//self.period+1)


@dataclass(frozen=True)
class Conflict:
    """Indices of one impossible rule or two mutually inconsistent rules."""

    indices: tuple[int, ...]


def _inverse(a, m):
    return 0 if m == 1 else pow(a, -1, m)


def _normalize(a, b, m):
    for x in (a,b,m):
        _integer(x)
    if m < 1:
        raise ValueError("positive modulus required")
    g = gcd(a,m)
    if b%g:
        return None
    m //= g
    return Schedule((_inverse(a//g,m)*(b//g))%m,m)


def _merge(left, right):
    a, m = left.residue, left.period
    step = _normalize(m, right.residue-a, right.period)
    if step is None:
        return None
    return Schedule(a+m*step.residue,m*step.period)


def solve(rules: Iterable[tuple[int, int, int]]) -> Schedule | Conflict:
    """Solve a*x == b (mod m) for the supplied triples.

    Returns a canonical schedule or an inclusion-minimal contradiction at
    the first impossible prefix. Later rules are neither read nor validated.
    """
    known = []
    combined = Schedule(0,1)
    for i, (a,b,m) in enumerate(rules):
        rule = _normalize(a,b,m)
        if rule is None:
            return Conflict((i,))
        joined = _merge(combined,rule)
        if joined is None:
            for j, previous in enumerate(known):
                g = gcd(previous.period,rule.period)
                if (previous.residue-rule.residue)%g:
                    return Conflict((j,i))
            raise AssertionError("generalized CRT invariant violated")
        known.append(rule)
        combined = joined
    return combined
