# pictures: \cyl draws radius and height in one scale; stack: 5 coins of radius 7, each 1 thick
from _ch13_15 import *
t=T('13-09'); p=F(22,7); q=F(314,100); V=lambda P,r,h:P*F(str(r))**2*F(str(h))
assert V(p,7,5)==770
t.E(1,V(p,7,10));t.E(2,V(q,10,5));t.E(3,V(p,14,10));t.E(4,V(p,7,20));t.E(5,V(q,10,6));t.E(6,V(p,35,100)/1000);t.E(7,V(p,.7,10));t.E(8,1540/V(p,7,1));t.E(9,sqrt(616/4/p));t.E(10,V(p,7,15)/330)
t.W(V(p,14,50),V(p,14,50)/1000)
for i,v in enumerate([V(p,7,5),V(q,5,10),V(p,7,2),V(q,10,2),V(p,7,3),V(p,14,5),V(p,3.5,4),V(p,21,10),V(p,7,20)/1000,3080/V(p,7,1),3140/V(q,10,1),V(p,1.4,5),V(p,7,10)/154],1): t.P(i,v)
t.done()
