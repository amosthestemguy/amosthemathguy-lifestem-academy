from sympy import Matrix as M, sqrt, Rational as R
from math import *
v=lambda *a:M(a);ang=lambda a,b:round(degrees(acos(float(a.dot(b))/float(a.norm()*b.norm()))),1)
assert ang(v(2,1),v(1,3))==45 and v(4,2).dot(v(3,-6))==0 and (3*v(1,2)+2*v(6,12))/5==v(3,6)
assert v(2,1,3).cross(v(1,4,2))==v(-10,-1,7) and v(3,1,0).cross(v(1,2,0))==v(0,0,5)
c=v(-1,2,0).cross(v(-1,0,2));assert c==v(4,2,2) and abs(float(c.norm())/2-sqrt(6))<1e-9 and round(sqrt(6.0),2)==2.45
s=lambda d:sin(radians(d));k=lambda d:cos(radians(d))
T1,T2=40*s(150),40*s(120);assert round(T1,9)==20 and round(T2,1)==34.6 and abs(T1*k(30)-T2*k(60))<1e-9 and abs(T1*s(30)+T2*s(60)-40)<1e-9
assert round(50*s(30),9)==25 and round(50*k(30),1)==43.3
# practice
assert ang(v(5,12),v(4,-3))==104.3 and v(6,-2).dot(v(3,9))==0 and (2*v(-1,4)+3*v(9,-1))/5==v(5,1) and v(1,2,-1).cross(v(3,0,2))==v(4,-5,-6)
assert R(4*5-1*2,2)==9 and hypot(7,24)==25 and round(80*s(30),9)==40 and round(80*k(30),1)==69.3 and round(50/(2*s(45)),1)==35.4
