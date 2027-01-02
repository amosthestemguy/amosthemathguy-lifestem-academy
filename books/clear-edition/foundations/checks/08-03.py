from kit_789 import *
T = Topic('08-03'); E, P, W = T.E, T.P, T.W
k = [32, 34, 35, 33, 36]; d = [b-a for a, b in zip(k, k[1:])]; assert d == [2, 1, -2, 3]; E(1, max(k), max(d), 'Thursday to Friday')
E(2, (5+7)/2); h = [4, 7, 10, 13]; assert {b-a for a, b in zip(h, h[1:])} == {3}; E(3, 16); E(4, 25*1.6, 64/1.6); E(5, 160)
f = lambda c: 1.8*c+32
E(6, f(0), f(50), f(25)); E(7, 42000/(15000/10)); W(.6, 39-.3); assert close(39-.6*3, 37.2) is None
P(1, 'fall'); r = dict(April=40, May=90, June=150, July=200); m = list(r); P(2, max(m[1:], key=lambda q: r[q]-r[m[m.index(q)-1]])); P(3, 175); P(4, 11-3); P(5, 50*1.6); P(6, 48/1.6)
P(7, f(10)); P(8, f(100)); P(9, 20*11/5); P(10, 9000/2000)
b = [80, 100, 130, 140, 120, 100]; P(11, b[2], b.index(140)); D = [y-x for x, y in zip(b, b[1:])]; P(12, D.index(max(D)), D.index(max(D))+1, b[3]-b[5]); T.done()
# by eye: all plotted points equal the numbers in the text
