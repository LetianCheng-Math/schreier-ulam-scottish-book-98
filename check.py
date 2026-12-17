"""Exact checks for the geometric constants and sample words, using only Python.

This tests the values on the prescribed compact sets. It does not implement
smooth cutoffs, bound the derivatives of the infinite sum or certify the proof.
"""
from fractions import Fraction as F
from math import isqrt
from itertools import product


def dot(x):
    return sum(t*t for t in x)


def scale(f, x):
    return tuple(f*t for t in x)


def shift(x, s):
    return (x[0]+s,) + x[1:]


def A(x):
    return shift(scale(F(1, 8), x), F(1, 2))


def T(x):
    return shift(scale(F(1, 4), x), F(-3, 8))


def Q(x):
    return scale(F(2)/(1+dot(x)), x)


def R(y):
    t = 1-dot(y)
    assert t > 0
    s = F(isqrt(t.numerator), isqrt(t.denominator))
    assert s*s == t
    return scale(1/(1+s), y)


def b(j):
    return F(7, 16) + F(17, 128*4**j)


def r(j):
    return F(1, 512*4**j)


def interval_checks():
    # Endpoints on the e_1 axis. All constants are dimension independent.
    assert tuple(A(A((F(s),)))[0] for s in (-1, 1)) == (F(35, 64), F(37, 64))
    assert tuple(A((F(s, 8),))[0] for s in (-1, 1)) == (F(31, 64), F(33, 64))
    assert F(-1, 2) < T((F(35, 64),))[0] < T((F(37, 64),))[0] < F(-1, 5)
    assert F(-1, 5) < F(-1, 8) < F(1, 8) < F(43, 100)
    assert F(43, 100) < F(7, 16) < b(1)+2*r(1) < F(48, 100) < F(31, 64)
    assert F(33, 64) < F(35, 64)
    assert F(35, 4) < 33
    for j in range(1, 101):
        assert b(j)-2*r(j) == F(7, 16) + F(33, 256*4**j)
        assert b(j)+2*r(j) == F(7, 16) + F(35, 256*4**j)
        assert b(j+1)+2*r(j+1) < b(j)-2*r(j)


def samples(n):
    zero = (F(0),)*n
    yield zero
    for k in range(n):
        for u in (F(-1), F(1), F(-1, 3), F(2, 5)):
            yield zero[:k]+(u,)+zero[k+1:]
    if n >= 2:
        yield (F(3, 5), F(-4, 5))+zero[2:]
    yield (F(1, n),)*n


def word(j, m, x):
    # Targets F_j = Q composed with an interior affine map.
    y = Q(shift(scale(F(j, j+2), x), F(1, j+2)))
    state = A(A(x))
    for _ in range(j):
        state = T(state)
    cell = A(state)
    assert cell == shift(scale(r(j), x), b(j))
    original = scale(1/r(j), shift(cell, -b(j)))
    assert original == x
    state = scale(F(1, 8*2**m), R(y))
    for _ in range(m):
        assert dot(state) <= F(1, 64)
        state = scale(2, state)
    assert dot(state) <= F(1, 64)
    assert Q(scale(64, shift(A(state), F(-1, 2)))) == y


if __name__ == '__main__':
    interval_checks()
    count = 0
    for n, j, m in product((1, 2, 3, 7), (1, 2, 3, 8, 31, 100), (1, 2, 19, 53)):
        for x in samples(n):
            word(j, m, x)
            count += 1
    print('Exact interval checks passed and', count, 'sample words recovered their targets.')
