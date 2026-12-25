from sympy import *
R=Rational; x=symbols('x'); S=lambda e:solve(e,x)[0]; f=lambda e:round(float(e))
assert 180-68==112 and 2*(68+112)==360
A,B=Point(2,3),Point(10,9); assert A.midpoint(B)==Point(6,6) and A.distance(B)==10
assert R(25,2)*9*4==450 and (2*R(25,2)+18)*3==129
assert R(48)-R(37,2)==R(59,2)
a=S(x+2*x+8-74); assert (a,2*a+8)==(22,52)
A,B=Point(-3,2),Point(9,7); assert A.distance(B)==13 and A.midpoint(B)==Point(3,R(9,2))
assert 180-72==108; a=S(x+x+14-90); assert (a,a+14)==(38,52)
assert R(45,2)==R('22.5') and 8*R(7,2)*2==56 and f(36*pi)==113 and f(260*pi)==817 and 24*12-20*8==128
