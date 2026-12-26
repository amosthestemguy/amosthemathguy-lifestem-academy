from kit_14 import *
from itertools import product
t = T('topics/14-07.tex'); E, P = t.E, t.P; D = range(1, 7); dd = list(product(D, D)); cc = list(product('HT', 'HT')); cd = list(product('HT', D))
E(1, .38, 190); E(2, F(15, 50)); E(3, .7, .492); E(4, prob(cc, lambda x: x == ('H','H')), prob(cc, lambda x: 'H' in x)); E(5, len(cd), prob(cd, lambda x: x[0] == 'H' and x[1] % 2 == 0))
E(6, prob(dd, lambda x: sum(x) == 7)); E(7, prob(dd, lambda x: x[0] == x[1])); E(8, prob(D, lambda x: x in (1, 6))); E(9, .8); E(10, prob(cd, lambda x: x == ('H', 6))); E(11, .01); E(12, F(1, 2)); t.W(.84, F(42, 50)*25)
P(1, F(92, 200)); P(2, F(18, 24)); P(3, F(45, 50)*300); P(4, prob(cc, lambda x: x[0] != x[1])); P(5, prob(cc, lambda x: 'H' not in x)); P(6, prob(cd, lambda x: x == ('T', 5)))
for i, ok in ((7, lambda x: sum(x) == 12), (8, lambda x: sum(x) == 5), (9, lambda x: sum(x) >= 10)): P(i, prob(dd, ok))
P(10, prob(D, lambda x: x % 2 == 0 or x == 5)); P(11, F(5, 10)); P(12, F(1, 4)); h = [''.join(x) for x in product('HT', repeat=3)]; P(13, ','.join(h), prob(h, lambda x: x.count('H') == 2)); P(14, F(1, 5)**2); P(15, F(2, 100)**2); t.done()   # Galileo's 27 and 25 of 216:
s = [sum(x) for x in product(D, repeat=3)]; assert (s.count(10), s.count(9), len(s)) == (27, 25, 216)
