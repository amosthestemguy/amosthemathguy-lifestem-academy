from kit_789 import *
T = Topic('08-05'); E, P, W = T.E, T.P, T.W
yn = lambda b: 'Yes' if b else 'No'; pyn = lambda b: 'yes' if b else 'no'
E(1, yn(3 < 4)); E(2, yn(1+5 <= 5)); E(3, yn(2 >= 2)); assert 0 <= 1 and 0 > -1 and not 0 >= 4 and 0 < 3
assert [p for p in [(1,1),(3,0),(0,4)] if sum(p) < 4 and p[1] >= 1] == [(1,1)]; E(8, 'Only}(1,1)'); E(9, 4*4/2); c = {(x,y): 3*x+2*y for x,y in [(0,0),(4,0),(0,4)]}; assert max(c, key=c.get) == (4,0); E(10, *c.values())
W(4+2*2, 3+2*3); assert 4+4 <= 8 and not 9 <= 8
P(1, pyn(0 > 2)); P(2, pyn(1 < 3)); P(3, pyn(4 <= 4)); P(4, 'solid', pyn(0 >= -2)); P(5, 'dashed', pyn(0 < -3)); assert 0 <= 2 and not 0 > 3
assert [p for p in [(1,1),(4,1),(2,3)] if sum(p) <= 5 and p[0] >= 2] == [(4,1),(2,3)]; P(10, '(4,1)', '(2,3)')
q = [(x,y) for x in range(1,4) for y in range(1,4) if x+y <= 3]; P(11, *['(%d,%d)' % p for p in q]); assert len(q) == 3
P(12, 12.5); P(13, max(2*x+4*y for x,y in [(0,0),(5,0),(0,5)]), '(0,5)'); P(14, pyn(4+3*3 <= 12), r'x+3y\le12')
T.done(ex=(4,5,6,7), pr=(6,7,8,9))   # graphs, checked by eye
