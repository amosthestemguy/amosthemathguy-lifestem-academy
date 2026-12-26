from fractions import Fraction as F
from sympy import symbols,solve,sqrt,Rational,simplify
T=lambda *r:1/sum(F(1,a) for a in r)   # negative = drain
assert [T(6,3),T(4,6),T(12,18),T(8,8)]==[2,F(12,5),F(36,5),4]
assert [T(4,-6),T(3,-8),T(3,-12)]==[12,F(24,5),4]
assert [T(10,-15),T(5,-8),T(6,-9)]==[30,F(40,3),18]
assert [T(4,12),T(20,30),T(3,5),T(6,12,12),T(6,-10),T(2,-3),T(5,-8),T(4,-6),T(9,-45)]==[3,12,F(15,8),3,15,6,F(40,3),12,F(45,4)]
x=symbols('x',positive=True)
for d,t,a in [(3,2,3),(5,6,10),(2,3,2+sqrt(10)),(6,4,6),(10,12,20),(9,6,9),(1,2,(3+sqrt(17))/2)]: # faster x, slower x+d
    r=solve(1/x+1/(x+d)-Rational(1,t),x); assert len(r)==1 and simplify(r[0]-a)==0,(d,t,r)
assert round(float(2+sqrt(10)),1)==5.2 and round(float((3+sqrt(17))/2),1)==3.6
# added examples
assert [T(8,12,24),T(10,15),T(12,-20)]==[4,6,30] and solve(1/x+1/(2*x)-Rational(1,6),x)==[9]
