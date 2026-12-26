from sympy import *
x=symbols('x',positive=True); E=lambda a,b:solve(Eq(a,b),x)
assert E(Rational(300,4),x/7)==[525] and E(Rational(1,6)+Rational(1,12),1/x)==[4]
assert E(45/(12+x),27/(12-x))==[3]
assert E(174/S(6),435/x)==[15] and E(S(2)/35,9/x)==[Rational(315,2)] and E(x/18,S(5)/3)==[30]
assert E(S(1)/3+S(1)/6,1/x)==[2] and E(S(1)/10+1/x,S(1)/6)==[15]
assert E(1/x+1/(2*x),S(1)/8)==[12]
assert E(900/(x+25),750/(x-25))==[275] and E(24/x+24/(2*x),3)==[12]
assert set(E(x+1/x,Rational(13,6)))=={Rational(2,3),Rational(3,2)} and cancel((x**2+7*x+12)/(x+3))==x+4
