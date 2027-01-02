from sympy import *
F=Rational; d=pi/180; r2,r3=sqrt(2),sqrt(3)
eq=lambda a,b:abs(N(a-b,30))<1e-20
q2=pi-asin(F(4,5)); q4=2*pi-acos(F(5,13)); q3=2*pi-acos(-F(7,25)); p3=acos(-F(12,13)); a15=2*pi-acos(-F(4,5)); a16=2*pi-acos(F(1,9)); q1=asin(F(3,5))
L=[(sin(2*q2),-F(24,25)),(cos(2*q2),-F(7,25)),(sin(2*q4),-F(120,169)),(cos(2*q4),-F(119,169)),(tan(2*atan(F(3,4))),F(24,7)),(2*sin(pi/8)*cos(pi/8),r2/2),(1-2*sin(15*d)**2,r3/2),
(cos(15*d),sqrt(2+r3)/2),(sin(pi/8),sqrt(2-r2)/2),(tan(pi/8),r2-1),(sin(acos(-F(3,5))/2),2*sqrt(5)/5),(cos(q3/2),-F(3,5)),
(sin(2*q1),F(24,25)),(cos(2*q1),F(7,25)),(sin(2*p3),-F(120,169)),(cos(2*p3),F(119,169)),(tan(2*atan(F(1,3))),F(3,4)),(2*sin(15*d)*cos(15*d),F(1,2)),
(cos(pi/8)**2-sin(pi/8)**2,r2/2),(2*cos(75*d)**2-1,-r3/2),(sin(15*d),sqrt(2-r3)/2),(cos(pi/8),sqrt(2+r2)/2),(tan(pi/12),2-r3),
(sin(acos(F(7,25))/2),F(3,5)),(sin(a15/2),3*sqrt(10)/10),(cos(a16/2),-sqrt(5)/3)]
assert all(eq(a,b) for a,b in L)
assert pi<q3<3*pi/2 and pi<a15<3*pi/2 and 3*pi/2<a16<2*pi and 3*pi/2<q4<2*pi and pi/2<q2<pi
for x in (F(3,10),F(17,9)):
    for a,b in [(cos(3*x)**2,(1+cos(6*x))/2),(6*sin(5*x)**2,3-3*cos(10*x)),(sin(x)**2*cos(x)**2,(1-cos(4*x))/8),(sin(x)**4,(3-4*cos(2*x)+cos(4*x))/8),(sin(4*x)**2,(1-cos(8*x))/2),(10*cos(x)**2,5+5*cos(2*x)),(cos(x)**4,(3+4*cos(2*x)+cos(4*x))/8)]: assert eq(a,b)
# added examples
import math as _m
assert abs(_m.cos(2*_m.acos(1/3))+7/9)<1e-12 and abs(_m.cos(_m.radians(67.5))-_m.sqrt(2-_m.sqrt(2))/2)<1e-12 and abs(_m.sin(_m.pi))<1e-12
