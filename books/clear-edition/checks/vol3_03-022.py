from sympy import sqrt,Rational as R,sin as S,cos as C,tan as T,pi,simplify
from math import sin,cos,tan,radians as r
def tri(o,a): h=sqrt(o*o+a*a); return h,o/h,a/h,R(o,a)
assert tri(3,4)==(5,R(3,5),R(4,5),R(3,4)) and tri(8,15)==(17,R(8,17),R(15,17),R(8,15)) and tri(7,24)==(25,R(7,25),R(24,25),R(7,24))
assert [12*S(pi/6),12*C(pi/6),4*T(pi/3),simplify(5/C(pi/4))]==[6,6*sqrt(3),4*sqrt(3),5*sqrt(2)]
assert [round(v,2) for v in(20*sin(r(70)),50*tan(r(38)),25*sin(r(65)),25*cos(r(65)))]==[18.79,39.06,22.66,10.57] and round(80/tan(r(22)))==198
two=lambda w,a,b:w/(1/tan(r(a))-1/tan(r(b)))
assert [round(two(40,35,50),1),round(two(20,45,60),1),round(two(100,20,32),1)]==[67.9,47.3,87.2]
assert [round(1/tan(r(a)),4) for a in(35,50,60,20,32)]==[1.4281,.8391,.5774,2.7475,1.6003]
# practice
assert tri(5,12)==(13,R(5,13),R(12,13),R(5,12)) and tri(9,12)[1]==R(3,5) and sqrt(29**2-20**2)==21 and tri(6,8)==(10,R(3,5),R(4,5),R(3,4))
assert sqrt(1-R(1,9))==2*sqrt(2)/3 and sqrt(1-R(1,9))*3==2*sqrt(2)
assert [10*S(pi/6),10*C(pi/6),14*S(pi/4),14*C(pi/4),6/C(pi/3)]==[5,5*sqrt(3),7*sqrt(2),7*sqrt(2),12]
assert [round(v,2) for v in(10*sin(r(40)),7/tan(r(42)),16*sin(r(72)),50*tan(r(62)))]==[6.43,7.77,15.22,94.04] and round(120/tan(r(8)))==854
assert [round(v,1) for v in(120*sin(r(48)),120*cos(r(48)),3/sin(r(5)),two(60,30,45))]==[89.2,80.3,34.4,82.0]
# added examples
import math as _m
assert round(2/_m.sin(_m.radians(6)),2)==19.13 and abs(16*_m.sin(_m.radians(60))-8*3**.5)<1e-9 and abs(16*_m.cos(_m.radians(60))-8)<1e-9
