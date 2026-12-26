from kit_14 import *
t = T('topics/14-06.tex'); E, P = t.E, t.P; D = range(1, 7); bag = lambda s, ok: prob(s, lambda c: c in ok)
E(1, prob(D, lambda x: x == 4)); E(2, prob(D, lambda x: x % 2 == 0)); E(3, F(3, 8)); E(4, bag('NIGERIA', 'I')); E(5, prob(range(1, 21), lambda x: x % 4 == 0)); assert prob(D, lambda x: x == 7) == 0; E(6, 0, 1)
E(7, 1-F(4, 12)); E(8, 0.7); E(9, F(600, 6)); E(10, F(3,4)*600, 150); E(11, 6*4-6); E(12, 12/(F(4,7)-F(3,7))); t.W(F(1, 10), F(9, 10)*4000)
P(1, F(1, 2)); P(2, prob(D, lambda x: x > 4)); P(3, F(2, 10)); P(4, bag('LAGOS', 'AEIOU')); P(5, prob(range(1, 11), lambda x: x % 3 == 0)); P(6, prob(D, lambda x: x in (2,3,5))); P(7, bag('MATHEMATICS', 'M'), bag('MATHEMATICS', 'AEIOU')); P(8, F(4, 8), 0)
P(9, F(10, 20)); P(10, .85); P(11, F(15, 40)); P(12, F(21, 24)); P(13, 250); P(14, 8/F(2, 5)-8); P(15, prob(range(1, 31), lambda x: x % 3 == 0 or x % 5 == 0)); t.done()
