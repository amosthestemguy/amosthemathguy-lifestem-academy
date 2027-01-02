# pictures: 8 slices of 45 degrees (spacing sin 22.5 = .3827, height cos 22.5 = .9239); sectors drawn at 90 and 60 degrees; ring radii 1.6 and .8; pond 7 in lawn 20 to scale
from _ch13_15 import *
from math import sin,cos,radians
t=T('13-07'); p=F(22,7); q=F(314,100); A=lambda P,r:P*F(str(r))**2
assert isclose(sin(radians(22.5)),.3827,abs_tol=1e-4) and isclose(cos(radians(22.5)),.9239,abs_tol=1e-4) and q*10*10==314
t.E(1,A(p,7));t.E(2,A(q,10));t.E(3,A(p,14));t.E(4,A(p,7)/2);t.E(5,A(p,14)/4);t.E(6,A(p,21)/6);t.E(7,A(q,10)*F(72,360));t.E(8,A(p,14)-A(p,7));t.E(9,sqrt(154/p));t.E(10,400-A(p,7))
t.W(A(q,20)/8)
for i,v in enumerate([A(p,14),A(p,21),A(q,5),A(q,10),A(p,3.5),A(p,35),A(p,14)/2,A(p,7)/4,A(p,21)/3,A(q,10)/10,A(q,10)-A(q,5),sqrt(616/p),A(p,7),196-A(p,7)],1): t.P(i,v)
t.done()
