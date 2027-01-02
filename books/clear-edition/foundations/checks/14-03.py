from kit_14 import *
t = T('topics/14-03.tex'); E, P = t.E, t.P
a = {1:2,2:3,3:5,4:6,5:4}; E(1, 67, 20, mean(a)); b = {2:3,3:5,4:8,5:3,6:1}; E(2, 74, mean(b)); E(3, 29, mean({0:4,1:6,2:7,3:3}))
assert mode(b) == median(spread(b)) == 4; E(4, 4); c = {1:5,2:3,3:2,4:1}; assert mode(c) == 1 and median(spread(c)) == 2; E(5, 1, 2)
E(6, F(20*50+30*45, 50)); E(7, 10*17-9*15); k = [k for k in range(99) if mean({1:4,2:k,3:2}) == F(9, 5)]; assert k == [4]; E(8, 'k=4')
m = [14,15,13,16,2]; w = m[:4]; E(9, F(sum(m), 5), F(sum(w), 4), 'Median%d' % median(m), 'Median%s' % float(median(w)), max(m)-min(m), max(w)-min(w)); x = [7,8,6,30,7]; E(10, F(sum(x), 5), median(x))
r = [50,51,49,50,5,52,51]; r.remove(5); t.W(sum(r), F(sum(r), 6))
q = {1:2,2:5,3:3}; P(1, mean(q)); assert mode(q) == median(spread(q)) == 2; P(2, 2); P(3, mean({10:1,20:4,30:3,40:2})); g = {0:2,1:4,2:3,3:1}; P(4, mean(g)); P(5, median(spread(g)))
P(6, 22-8); P(7, 5); P(8, 37, 2); v = [21,24,22,23,80]; P(9, F(sum(v), 5), median(v)); P(11, F(4*9+6*14, 10)); P(12, 8*15-7*14)
p = [p for p in range(99) if mean({1:3,2:p,3:5,4:2}) == F(5, 2)]; assert p == [2]; P(13, 2); P(14, F(11+12+11+12+12, 5)); P(15, 5*41-4*40); t.done(pr=(10,))
