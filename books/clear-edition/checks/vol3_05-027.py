from sympy import *
F=Rational; d=pi/180; r2,r3,r6=sqrt(2),sqrt(3),sqrt(6)
eq=lambda a,b:abs(N(a-b,30))<1e-20
L=[(cos(75*d),(r6-r2)/4),(sin(15*d),(r6-r2)/4),(cos(15*d),(r6+r2)/4),(sin(7*pi/12),(r6+r2)/4),(tan(105*d),-2-r3),
(cos(80*d)*cos(20*d)+sin(80*d)*sin(20*d),F(1,2)),(sin(40*d)*cos(10*d)-cos(40*d)*sin(10*d),F(1,2)),((tan(20*d)+tan(25*d))/(1-tan(20*d)*tan(25*d)),1),
(sin(asin(F(3,5))+acos(-F(12,13))),-F(16,65)),(cos(asin(F(4,5))-acos(F(5,13))),F(63,65)),(tan(atan(F(1,2))+atan(F(1,3))),1),
(sin(75*d),(r6+r2)/4),(cos(105*d),(r2-r6)/4),(tan(75*d),2+r3),(tan(15*d),2-r3),(sin(5*pi/12),(r6+r2)/4),(sin(50*d)*cos(40*d)+cos(50*d)*sin(40*d),1),
(cos(70*d)*cos(25*d)+sin(70*d)*sin(25*d),r2/2),(cos(100*d)*cos(35*d)-sin(100*d)*sin(35*d),-r2/2),
(sin(asin(F(3,5))-asin(F(5,13))),F(16,65)),(cos(asin(F(3,5))+acos(-F(5,13))),-F(56,65)),(tan(atan(3)-atan(2)),F(1,7))]
assert all(eq(a,b) for a,b in L)
for x,y in ((F(3,10),F(8,7)),(2,F(5,3))):
    for a,b in [(cos(x+pi/2),-sin(x)),(cos(pi-x),-cos(x)),(sin(x+y)+sin(x-y),2*sin(x)*cos(y)),(sin(pi/2-x),cos(x)),(sin(x+pi),-sin(x)),(tan(x+pi),tan(x)),(sin(x+pi/2),cos(x)),(cos(x+y)+cos(x-y),2*cos(x)*cos(y))]: assert eq(a,b)
# added examples
import sympy as sp; _x=sp.Symbol('x'); _d=sp.pi/180
assert sp.cos(90*_d)==0 and round(float(sp.cos(60*_d)+sp.cos(30*_d)),2)==1.37 and abs(sp.N(sp.cos(50*_d)*sp.cos(40*_d)-sp.sin(50*_d)*sp.sin(40*_d)))<1e-12 and sp.sin(sp.pi-_x)==sp.sin(_x)
