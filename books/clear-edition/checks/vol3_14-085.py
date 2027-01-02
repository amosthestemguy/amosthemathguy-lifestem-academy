from sympy import *
S=sqrt; hyp=lambda a,b:S(a*a+b*b); leg=lambda c,a:S(c*c-a*a)
# examples 1-11
assert [hyp(5,12),hyp(8,15),hyp(6,7),hyp(4,8)]==[13,17,S(85),4*S(5)]
assert [leg(10,6),leg(15,12),leg(26,24),leg(9,5)]==[8,9,10,2*S(14)]
assert [hyp(15,20),leg(39,15),hyp(14,48)]==[25,36,50]
# 12-14
iso=lambda b,s:(leg(s,Rational(b,2)),Rational(b,2)*leg(s,Rational(b,2)))
assert iso(10,13)==(12,60) and hyp(40,9)==41
x=symbols('x',positive=True); assert solve(x**2+(x+7)**2-169)==[5]
# practice
assert [hyp(3,4),leg(17,8),hyp(7,24),hyp(1,1),hyp(2,6),leg(26,10),leg(12,6),leg(7,4),hyp(27,36),leg(65,25),hyp(5,9)]==[5,15,25,S(2),2*S(10),24,6*S(3),S(33),45,60,S(106)]
assert iso(16,17)==(15,120) and iso(12,10)==(8,48) and solve(x**2+(x+2)**2-100)==[6]
# Added examples (numbers above are from before they were added):
assert (leg(25,20),hyp(9,12),leg(25,7))==(15,15,24)
