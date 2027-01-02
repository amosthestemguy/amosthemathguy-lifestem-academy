from sympy import *
V=lambda *a:Matrix(a);m=lambda v:sqrt(v.dot(v))
ang=lambda u,v:deg(acos(u.dot(v)/(m(u)*m(v))))
assert V(4,6)-V(1,2)==V(3,4) and m(V(3,4))==5 and m(V(3,-4))==5 and V(2,3)-V(5,-1)==V(-3,4) and m(V(-3,4))==5
assert V(2,3)+V(1,-1)==V(3,2) and 3*V(1,-2)==V(3,-6) and 2*V(3,-4)-3*V(-1,2)==V(9,-14)
R=Rational;assert V(-5,12)/m(V(-5,12))==V(R(-5,13),R(12,13)) and V(-6,8)/m(V(-6,8))==V(R(-3,5),R(4,5))
c=lambda r,a:V(r*cos(a*pi/180),r*sin(a*pi/180));assert c(12,150)==V(-6*sqrt(3),6) and c(3*sqrt(2),135)==V(-3,3) and c(10,60)==V(5,5*sqrt(3)) and c(sqrt(2),315)==V(1,-1)
assert V(1,2).dot(V(3,4))==11 and simplify(ang(V(3,4),V(-1,7)))==45 and V(3,-4).dot(V(-1,2))==-11 and round(-11/(5*5**.5),4)==-.9839 and round(float(ang(V(3,-4),V(-1,2))),1)==169.7
assert V(4,-2).dot(V(1,2))==0 and V(R(9,2),3).dot(V(4,-6))==0
assert V(8,-3)-V(2,5)==V(6,-8) and m(V(6,-8))==10 and m(V(5,12))==13 and m(V(2,-6))==2*sqrt(10)
assert V(2,-3)+V(5,1)==V(7,-2) and V(4,1)-V(6,-2)==V(-2,3) and -2*V(3,-5)==V(-6,10) and 3*V(1,4)+2*V(-2,3)==V(-1,18)
assert V(0,5)/5==V(0,1) and V(8,-15)/m(V(8,-15))==V(R(8,17),R(-15,17)) and V(4,-1).dot(V(3,5))==7
assert round(float(ang(V(3,1),V(-2,4))),1)==98.1 and simplify(ang(V(1,0),V(1,sqrt(3))))==60 and V(6,4).dot(V(-2,3))==0 and V(2,10).dot(V(5,-1))==0
# added examples
assert (2+3,-1+5)==(5,4) and (5-1,2+4)==(4,6) and (8**2+6**2)**.5==10
