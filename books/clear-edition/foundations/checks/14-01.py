from kit_14 import *
from collections import Counter
t = T('topics/14-01.tex'); E, P = t.E, t.P
E(1, 2*5+3); assert 17 == 3*5+2; E(2, '\\tal{3}{2}')
s = [5,6,6,7,5,8,6,7,6,5,7,6,8,6,7,5,6,9,7,6]; c = Counter(s); assert len(s) == 20
E(3, *['%d&\\tal{%d}{%d}&%d' % (k, f//5, f % 5, f) for k, f in c.items()]); E(4, mode(c), c[6])
k = 2; E(5, 6*k); E(6, int(2.5*k)); E(7, (6-4)*k); E(8, '2\\tfrac12'); assert 10/4 == 2.5; E(9, 40//5); E(14, F(18, 60)*1200)
t.W((6.5-4)*20)
P(1, 4*5+1); P(2, 9); assert divmod(28, 5) == (5, 3); P(3, 5, 3)
c = Counter([2,3,3,1,2,3,4,2,3,3]); P(4, 'frequency %d, %d, %d, %d' % tuple(c[i] for i in (1,2,3,4))); P(5, c[3]+c[4])
P(6, 20); P(7, 3.5*6); P(8, '2\\frac12'); assert 25/10 == 2.5; P(9, (5-3)*10); P(10, 21/7); P(14, 40-12-15-9, F(15, 40)); P(15, F(20, 50)*3000)
t.done(ex=(10, 11, 12, 13), pr=(11, 12, 13))   # word answers, read by hand; pictogram table and tally pictures checked by eye
