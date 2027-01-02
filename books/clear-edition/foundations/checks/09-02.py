from kit_789 import *
from sympy import Rational as R, Integer as I, symbols, simplify
T = Topic('09-02'); E, P, W = T.E, T.P, T.W
f = lambda q: F(int(q.p), int(q.q))
E(1, 1); E(2, 2); E(3, f(I(2)**-3)); E(4, F(1, 100), .01); E(5, f(R(2,3)**-2)); x = symbols('x', positive=True); assert simplify(x**2/x**5-1/x**3) == 0; E(6, 'frac{1}{a^3}')
E(7, f(I(16)**R(1,2))); E(8, f(I(27)**R(1,3))); E(9, f(I(8)**R(2,3))); E(10, f(I(4)**R(3,2))); E(11, f(I(16)**R(-3,4))); E(12, f(R(4,9)**R(-1,2))); W(f(I(10)**(-4+5)))
A = [I(7)**0, I(3)**-2, None, 1+I(2)**-3, R(1,2)**-3, None, I(25)**R(1,2), I(64)**R(1,3), I(27)**R(2,3), I(4)**R(3,2), I(32)**R(3,5), I(100)**R(-3,2), R(8,27)**R(-2,3), I(9)**R(1,2)*I(27)**R(-1,3)*I(81)**R(3,4), I(49)**R(1,2), 1/I(10)**-3]
for n, v in enumerate(A, 1):
    if v is not None: P(n, f(v))
P(3, 10**-3); assert simplify(x**3/x**7-x**-4) == 0; P(6, 'frac{1}{x^4}'); T.done()
