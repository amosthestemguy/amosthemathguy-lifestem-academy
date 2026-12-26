from math import *
from sympy import symbols,Interval,Intersection,Rational,oo
x=symbols('x');iv=lambda *q:Intersection(*[i.as_set() for i in q]);third=lambda a,b,t:sqrt(a*a+b*b-2*a*b*cos(radians(t)))
opp=lambda a,b,c:degrees(acos((a*a+b*b-c*c)/(2*a*b)))
assert third(9,12,70)>third(9,12,55) and third(6,9,72)<third(6,9,80) and third(8,11,40)>third(8,11,35)
assert opp(8,8,11)>opp(8,8,9) and opp(7,10,12)>opp(7,10,9)
assert iv(3*x+5>65,3*x+5<180)==Interval.open(20,Rational(175,3))
assert iv(2*x+15>55,2*x+15<180)==Interval.open(20,Rational(165,2))
# practice
assert third(5,7,60)>third(5,7,40) and third(4,6,100)>third(4,6,85) and third(6,9,30)<third(6,9,48)
assert opp(10,12,14)<opp(10,12,17) and opp(15,15,20)>opp(15,15,16)
assert iv(4*x>60,4*x<180)==Interval.open(15,45) and iv(5*x-10>80,5*x-10<180)==Interval.open(18,38)
assert iv(2*x-4>x+3)==Interval.open(7,oo) and 3*5+4==19 and 3*60==180
# Examples 8-11 and practice 9-13 are statements or proofs, checked by hand
# Added examples (numbers above are from before they were added):
assert third(2,1,120)>third(2,1,100) and 6+8>11 and 6+9>12 and 2*4+1==9
