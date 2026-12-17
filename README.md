# CRT conflict

Solve recurring scheduling constraints without enumerating a calendar.
This Python 3.10+ module has no dependencies. A rule (a, b, m) means
a*x equals b modulo the positive integer m. Negative coefficients, shared
factors and zero slopes are supported.

    >>> from crt_conflict import solve
    >>> plan = solve([(6, 4, 8), (-3, -6, 9)])
    >>> plan
    Schedule(residue=2, period=12)
    >>> plan.first(-15)
    -10
    >>> plan.count(-15, 15)
    3
    >>> solve([(1, 1, 6), (1, 3, 10), (1, 4, 15)])
    Conflict(indices=(1, 2))

If a solution exists, all answers form the displayed residue class.
Intervals are half-open. A reversed interval has count zero. Otherwise the
result identifies either one impossible rule or two inconsistent rules, by
zero-based input position. The solver stops on the first impossible prefix;
it does not read or validate later rules. Inputs use plain Python integers,
not booleans.

Each affine congruence reduces to one residue class after division by
the gcd, or is individually impossible. Two classes merge by solving an
affine congruence for the step number in the first. If merging fails, the
generalized Chinese remainder theorem guarantees a conflicting pair:
compatibility can be checked one prime power at a time, using the rule
with the highest exponent for that prime. The solver makes a single
backward check against the earlier rules only on failure. This takes a
linear number of arithmetic operations and linear storage in the rule
count, with integer sizes governed by the growing combined period.

Run python -m unittest and python -m doctest README.md. MIT license.
