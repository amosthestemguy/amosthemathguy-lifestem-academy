# pictures: \sqg 5x3, 6x4; L shapes and the trapezoid measured with the shoelace rule from their corners
from _ch13_15 import *
t=T('13-02'); R=lambda a,b:2*(a+b)
def sh(p): return abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1])))/2
assert 4*3==12
t.E(1,5*3);t.E(2,sh([(0,0),(5,0),(5,2),(2,2),(2,4),(0,4)]));t.E(3,sh([(0,0),(5,0),(3,2),(2,2)]),6);t.E(4,9*4);t.E(5,49);t.E(6,round(1.5*.8,3));t.E(7,48/8);t.E(8,(20/4)**2);t.E(9,R(5,3),15);t.E(10,R(6,2),R(4,3));t.E(11,9*7*3000)
assert 6*2==4*3==12; t.W(20*3)
for i,v in enumerate([24,sh([(0,0),(6,0),(6,2),(3,2),(3,3),(0,3)]),54,72,81,400,2.5*.4,56/7,R(12,5),(32/4)**2,18,8*3/6,15*24,R(8,3)-R(6,4)],1): t.P(i,v)
t.P(9,60);t.P(14,R(8,3),R(6,4)); assert 8*3==6*4==24 and 9*2==6*3==18; t.done()
