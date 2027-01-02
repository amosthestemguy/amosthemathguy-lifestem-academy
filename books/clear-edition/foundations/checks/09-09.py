from kit_789 import *
from math import log
T = Topic('09-09'); E, P, W = T.E, T.P, T.W
def ok(l, r, x): close(l(x), r(x)); return x
E(1, ok(lambda x: 2**x, lambda x: 32, 5)); E(2, ok(lambda x: 3**(2*x-1), lambda x: 27, 2)); E(3, ok(lambda x: 5.0**x, lambda x: 1/25, -2)); ok(lambda x: 4**x, lambda x: 32, 2.5); E(4, r'2\tfrac12')
E(5, ok(lambda x: 8**(x-1), lambda x: 4**(x+1), 5), 4096); E(6, ok(lambda x: 2**(2*x)*4**(x-1), lambda x: 64, 2)); E(7, ok(lambda x: log(x, 3), lambda x: 2, 9)); E(8, ok(lambda x: log(x+3, 2), lambda x: 4, 13))
E(9, ok(lambda x: log(x+3, 2)+log(x-3, 2), lambda x: 4, 5)); E(10, round(1.3010/.4771, 2)); close(round(log(20, 3), 2), 2.73); W(1024, ok(lambda x: 2**x, lambda x: 1024, 10))
P(1, ok(lambda x: 3**x, lambda x: 81, 4)); P(2, ok(lambda x: 10**x, lambda x: 10000, 4)); P(3, ok(lambda x: 2**(x+1), lambda x: 16, 3)); P(4, ok(lambda x: 5**(2*x-1), lambda x: 125, 2)); P(5, ok(lambda x: 2.0**x, lambda x: 1/8, -3))
ok(lambda x: 9**x, lambda x: 27, 1.5); P(6, '1frac{1}{2}'); P(7, ok(lambda x: 4**(x+1), lambda x: 8**x, 2)); P(8, ok(lambda x: 3**x*9**x, lambda x: 27, 1)); P(9, 5**3); P(10, ok(lambda x: log(2*x, 10), lambda x: 2, 50)); P(11, ok(lambda x: log(3*x-1, 2), lambda x: 3, 3))
ok(lambda x: log(x, 3)+log(2, 3), lambda x: 2, 4.5); P(12, '4frac{1}{2}'); P(13, ok(lambda x: log(x+4, 3)+log(x-4, 3), lambda x: 2, 5)); P(14, round(.6990/.3010, 2)); close(round(log(5, 2), 2), 2.32)
P(15, ok(lambda x: 5*2**x, lambda x: 320, 6)); P(16, ok(lambda x: 80*.5**(x/3), lambda x: 5, 12)); T.done()
