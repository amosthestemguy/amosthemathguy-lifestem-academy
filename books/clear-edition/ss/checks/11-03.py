from sympy import *
S,C,T=[(lambda f:lambda a:f(a*pi/180))(f) for f in(sin,cos,tan)]
z=lambda e:simplify(e)==0 or abs(N(e))<1e-12
assert [a%360 for a in(-50,-130,-400)]==[310,230,320]
assert z(S(-60)+sqrt(3)/2) and z(C(-45)-1/sqrt(2)) and z(T(-30)+1/sqrt(3)) and C(-120)==-Rational(1,2) and S(-210)==Rational(1,2) and 4*S(-30)+2*C(-60)==-1
assert z(S(35)-C(55)) and round(float(S(40)),4)==.6428==round(float(C(50)),4) and z(S(65)-C(25)) and z(C(30)-S(60)) and 4*20+10==90
assert z(S(28)/C(62)+2*C(-60)-2) and (-205)%360==155 and round(float(2*S(155)),2)==.85
assert [a%360 for a in(-120,-210,-500)]==[240,150,220] and 325-360==-35
assert [T(-45),S(-90),C(-180),T(-60),C(-300),S(-225)]==[-1,-1,-1,-sqrt(3),Rational(1,2),sqrt(2)/2]
assert round(float(C(25)),4)==.9063==round(float(S(65)),4) and z(C(72)-S(18)) and z(C(55)-S(35)) and z(S(50)-C(40)) and z(S(34)-C(56)) and 14+20+56==90
t=symbols('t');assert simplify(sin(-t)/cos(-t)+tan(t))==0 and simplify(S(30)*C(-60)-C(30)*S(-60))==1 and z(T(20)*T(70)-1)
print('ok')  # Example 10 is a proof: both ratios are a/c in the same triangle
