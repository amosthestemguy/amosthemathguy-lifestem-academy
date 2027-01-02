# pictures drawn to scale by \rct, \Lsh, \regp; triangle corners (0,0),(9,0),(2.333,4.422) and (0,0),(8,0),(4,3) measured below
from _ch13_15 import *
t=T('13-01'); R=lambda a,b:2*(a+b); L=lambda W,H,a,b:sum([W,b,W-a,H-b,a,H])
assert isclose(hypot(2.333,4.422),5,abs_tol=.01) and isclose(hypot(9-2.333,4.422),8,abs_tol=.01) and hypot(4,3)==5
assert R(20,15)==70 and '70' in t.t
t.E(1,5+8+9);t.E(2,R(7,3));t.E(3,4*6);t.E(4,R(12,8));t.E(5,6*7);t.E(6,5*4);t.E(7,9-4,7-3,L(9,7,4,3));t.E(8,12-5,8-3,L(12,8,5,3));t.E(9,36/4);t.E(10,30/2-9);t.E(11,R(45,30),R(45,30)*500);t.E(12,3*4*20)
t.W(R(105,68),5*R(105,68))
for i,v in enumerate([R(8,5),8+5+5,36,R(14,9),6+7+10,8*4,4*2.5,L(10,7,4,3),48/4,54/6,50/2-16,3*4*25,R(60,35)*400,4*12/2-15],1): t.P(i,v)
t.P(8,10-4,7-3); t.done()
