from sympy import *
from math import radians,degrees,isclose
import math
d=lambda x:x*pi/180
near=lambda a,b,t=.051:abs(float(a)-b)<t or (_ for _ in ()).throw(AssertionError((float(a),b)))
at=lambda t:math.degrees(math.atan(float(t)))
S,C,T=lambda a:sin(d(a)),lambda a:cos(d(a)),lambda a:tan(d(a))
assert S(30)+C(60)==1 and C(30)**2+T(45)**2==Rational(7,4) and 2*S(60)*C(30)==Rational(3,2)
assert sqrt(17**2-8**2)==15 and simplify(8*S(60)-4*sqrt(3))==0 and simplify(S(60)*T(30)/C(45)**2)==1
near(60/T(30)-60,43.9);h=symbols('h');near(solve(h/T(30)-h/T(60)-20,h)[0],17.3);near(12/T(60)+12,18.9);near(40*(T(42)-T(35)),8.0)
assert sqrt(144+81)==15 and sqrt(225+64)==17;near(at(Rational(8,15)),28.1)
assert sqrt((4*sqrt(2))**2+49)==9;near(at(7/(4*sqrt(2))),51.1);near(at(Rational(7,4)),60.3);near(at(1/sqrt(2)),35.3);near(50*T(20),18.2)
near(at(.828),39.6);near(at(828/500),58.9)
# practice
assert simplify(T(30)*T(60))==1 and C(45)**2+S(60)**2==Rational(5,4) and S(60)*C(30)+S(30)*C(60)==1 and 4*S(45)*C(45)==2
assert sqrt(1-Rational(5,13)**2)==Rational(12,13);assert 6*S(60)==3*sqrt(3) and simplify(45*T(30)-15*sqrt(3))==0
assert sqrt(9+16+144)==13;near(at(Rational(12,5)),67.4);near(50/T(30)-50,36.6);near(solve(h/T(30)-h/T(60)-30,h)[0],26.0);near(9+9/T(30),24.6)
near(25*(T(54)-T(50)),4.6);near(sqrt(18+16),5.83,.006);near(at(4/sqrt(18)),43.3);near(at(Rational(4,3)),53.1);near(at(Rational(10,25)),21.8)
assert (T(45)-S(30))/C(60)==1 and sqrt(25+144)==13;near(at(Rational(12,5)),67.4)
print('ok')
