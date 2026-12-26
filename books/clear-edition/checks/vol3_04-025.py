from sympy import *
F=Rational; s,c,t=asin,acos,atan
eq=lambda a,b:abs(N(a-b,30))<1e-20
E=[(s(F(1,2)),pi/6),(c(F(1,2)),pi/3),(t(1),pi/4),(s(-sqrt(3)/2),-pi/3),(c(-F(1,2)),2*pi/3),(t(-sqrt(3)),-pi/3),(c(0),pi/2),
(s(sin(5*pi/6)),pi/6),(c(cos(5*pi/3)),pi/3),(c(cos(3*pi/4)),3*pi/4),(t(tan(3*pi/4)),-pi/4),
(sin(c(F(3,5))),F(4,5)),(cos(s(F(5,13))),F(12,13)),(tan(s(-F(5,13))),-F(5,12))]
P=[(s(0),0),(c(1),0),(s(sqrt(2)/2),pi/4),(c(sqrt(3)/2),pi/6),(t(-1),-pi/4),(s(-F(1,2)),-pi/6),(c(-sqrt(2)/2),3*pi/4),(c(-1),pi),(s(sin(3*pi/4)),pi/4),
(c(cos(7*pi/6)),5*pi/6),(t(tan(pi/5)),pi/5),(cos(s(F(3,5))),F(4,5)),(tan(c(F(5,13))),F(12,5)),(sin(c(-F(1,3))),2*sqrt(2)/3),(sin(t(-F(3,4))),-F(3,5))]
assert all(eq(a,b) for a,b in E+P)
assert not s(2).is_real
for x in (F(1,7),F(3,5),F(9,10)): assert eq(tan(c(x)),sqrt(1-x**2)/x) and eq(cos(s(x)),sqrt(1-x**2)) and eq(cos(s(-x)),sqrt(1-x**2))
# added examples
import sympy as sp
assert sp.acos(-sp.sqrt(3)/2)==5*sp.pi/6 and sp.asin(sp.sin(4*sp.pi/3))==-sp.pi/3 and sp.simplify(sp.cos(sp.atan(2))-sp.sqrt(5)/5)==0
