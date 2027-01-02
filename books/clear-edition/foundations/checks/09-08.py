from kit_789 import *
from math import log10, log
T = Topic('09-08'); E, P, W = T.E, T.P, T.W
l2, l3 = .3010, .4771; r = lambda x: round(x, 4)
def I_(x): assert abs(x-round(x)) < 1e-9, x; return round(x)
close(round(log10(2), 4), l2); close(round(log10(3), 4), l3)
E(1, I_(log10(2)+log10(5))); E(2, I_(log(48, 2)-log(3, 2))); E(3, I_(log(4, 6)+log(9, 6))); E(4, I_(2*log10(5)+log10(4))); E(5, I_(log(27**2, 3))); close(log(27)/log(9), 1.5); E(6, F(3, 2))
E(7, r(2*l2+l3)); E(8, r(3*l2)); E(9, r(1+l2)); E(10, r(2-l2)); E(11, 'No', 110); W(r(64*l2), len(str(2**64)))
P(1, I_(log10(100))); P(2, I_(log(8, 2))); P(3, I_(log(36, 6))); P(4, I_(log(25, 5))); P(5, I_(log10(1000))); P(6, I_(log(8**5, 2))); P(7, I_(log10(80)-3*log10(2))); P(8, I_(.5*log10(25)+log10(40)-log10(2)))
close(log(32)/log(8), 5/3); P(9, F(5, 3)); P(10, r'\log(a^2b)'); P(11, r(l2+l3)); P(12, r(3*l2+2*l3)); P(13, r(1-l2)); P(14, len(str(2**30))); T.done()
