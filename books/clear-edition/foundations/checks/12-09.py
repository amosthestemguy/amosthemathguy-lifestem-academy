from _c12 import *
t=T('12-09');E,P=t.E,t.P;S=lambda l,w,h:2*(F(l)*F(w)+F(l)*F(h)+F(w)*F(h));pr=lambda A,sides,L:2*F(A)+sum(map(F,sides))*L
E(1,S(5,4,3));E(2,S(8,5,3));E(3,S(5,5,5));E(4,root(F(54,6)));E(5,S(30,20,10)-600);E(6,pr(6,(3,4,5),10));assert 3**2+4**2==5**2;E(7,pr(12,(6,5,5),8));E(8,S(3,2,'1.5'),S(3,2,'1.5')*1200)
t.W(F(3*2,2)*2,2*F('2.5')*4,pr(3,('2.5','2.5'),4));assert root(F(9,4)+4)==F(5,2)
P(1,S(4,4,4));P(2,S(6,4,2));P(3,S(10,5,4));P(4,root(25));P(5,S(12,10,5)-120);P(6,S(7,3,2));P(7,pr(24,(6,8,10),10));P(8,S(4,3,2));P(9,2*(8+6)*3);P(10,F(100*S(10,10,10),10000));P(11,S(2,1,1)/5);P(12,pr(12,(6,5,5),5))
t.end()
# pictures seen: box 5x4x3 beside its net (base 5 by 4 shaded, sides 3 high); prisms with true end triangles
