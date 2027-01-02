from kit_789 import *
from sympy import log, Integer as I, Rational as R, simplify, nsimplify
T = Topic('09-07'); E, P, W = T.E, T.P, T.W
def L(n, b):
    v = nsimplify(simplify(log(n)/log(b))); v = R(v); assert I(b)**v == n; return int(v) if v.q == 1 else F(int(v.p), int(v.q))
E(1, L(32, 2)); E(2, L(R(1,100), 10)); E(3, 5**3); E(4, L(81, 3)); E(5, L(1000, 10)); E(6, 0, 1); E(7, L(R(1,64), 4)); assert L(3, 9) == F(1,2); E(8, r'\tfrac12'); E(9, 3**4)
assert 4**3 == 64 and I(4)**R(5,2) == 32; E(10, 4); E(11, 4); W(10**(7-5))
P(1, L(16, 2)); P(2, L(49, 7)); P(3, 3**3); P(4, L(64, 2)); P(5, L(25, 5)); P(6, L(100000, 10)); P(7, 0); P(8, L(R(1,1000), 10)); P(9, L(R(1,8), 2)); P(10, L(5, 25)); P(11, L(4, 8)); P(12, 2**7); P(13, 5); assert 5**3 == 125
P(14, 4); assert I(4)**R(3,2) == 8; P(15, 10**3); P(16, L(64, 2)); T.done()
