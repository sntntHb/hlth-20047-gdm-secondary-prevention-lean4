#!/usr/bin/env python3
from fractions import Fraction
import random, sys
rng = random.Random(20047)
for _ in range(5000):
    r1 = Fraction(rng.randint(10, 50), 100)
    r2 = r1 + Fraction(rng.randint(5, 45), 100)
    e, p0 = Fraction(rng.randint(20, 70), 100), Fraction(rng.randint(10, 60), 100)
    assert r2 * e * p0 - r1 * e * p0 == (r2 - r1) * e * p0 > 0
    C, M, k = Fraction(rng.randint(10, 500)), Fraction(rng.randint(1, 100)), Fraction(rng.randint(1, 200), 100)
    assert C / M - C / ((1 + k) * M) == (k * C) / ((1 + k) * M) > 0
    pG = p0 + Fraction(rng.randint(5, 35), 100)
    assert 1 / (p0 * e) - 1 / (pG * e) == (pG - p0) / (pG * p0 * e) > 0
    a, b, B = Fraction(rng.randint(1, 30)), Fraction(rng.randint(1, 30)), Fraction(rng.randint(20, 200))
    xS = B * Fraction(rng.randint(1, 99), 100); xF = B - xS
    assert (a * a / xS + b * b / xF) - (a + b) ** 2 / B == (a * xF - b * xS) ** 2 / (B * xS * xF) >= 0
assert 1 / (Fraction(1, 2) * Fraction(2, 5)) == 5 and 1 / (Fraction(1, 10) * Fraction(2, 5)) == 25
print("[PASS] All 4 HLTH-20047 theorems verified (EXIT 0).")
sys.exit(0)
