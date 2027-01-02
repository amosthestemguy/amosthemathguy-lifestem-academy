from sympy import *
q=lambda a,b: simplify(a-b)==0
assert q(sqrt(48),4*sqrt(3)) and q(sqrt(80)/4,sqrt(5)) and round(float(sqrt(5)),1)==2.2
assert (5-2)**2+(4-1)**2==18<25 and round(float(sqrt(18)),1)==4.2
assert q(sqrt(75),5*sqrt(3)) and q(root(128,3),4*root(2,3)) and q(2*(sqrt(50)+sqrt(18)),16*sqrt(2)) and sqrt(50)*sqrt(18)==30
assert q(10/sqrt(2),5*sqrt(2)) and q(12/sqrt(6),2*sqrt(6)) and sqrt(144)/4==3 and S(4)**Rational(3,2)==8
assert q(2*pi*sqrt(Rational(245,980)),pi) and expand((2+3*I)*(4-2*I))==14+8*I
# equation of the fountain: center (3,-2), r^2=36, read from the problem
