from kit_14 import *
t = T('missions/14.tex'); E, P = t.E, t.P; e, b, w, h = 15, 24, 12, 9; n = e+b+w+h; assert n == 60
E(1, 100*b//n); assert e/6 == 2.5; E(2, '2\\tfrac12')
P(1, b-h); P(2, F(e, n), 1-F(w, n)); P(3, 360*h//n); g = {2:1,3:3,4:1}; assert sum(k*v for k, v in g.items()) == e and mode(g) == mean(g) == 3; P(4, 3)
m = [60,58,63,8,61]; P(5, 8, F(sum(m), 5), median(m)); P(6, 18+16-(30-6)); P(7, F(40, 50), F(4, 5)*30); P(8, .08); P(9, F(14, 40)*800); t.done()
