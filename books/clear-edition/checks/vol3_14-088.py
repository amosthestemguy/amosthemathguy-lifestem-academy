from sympy import *
c=lambda d:cos(pi*d/180); s=lambda d:sin(pi*d/180); eq=lambda *p:all(simplify(a-b)==0 for a,b in p)
r2,r3=sqrt(2),sqrt(3)
H=lambda l:l/c(45); G=lambda h:h*c(45)               # 45-45-90
sh=lambda x:(x/tan(pi/6),x/s(30)); hy=lambda h:(h*s(30),h*c(30)); lg=lambda L:(L*tan(pi/6),L/c(30))
assert eq((H(7),7*r2),(H(3*r2),6),(G(10),5*r2),(G(8*r2),8))
P=lambda t,u:eq(*zip(t,u))
assert P(sh(6),(6*r3,12)) and P(hy(14),(7,7*r3)) and P(lg(9*r3),(9,18)) and P(lg(15),(5*r3,10*r3))
eqt=lambda a:(sqrt(a*a-Rational(a,2)**2),Rational(a,2)*sqrt(a*a-Rational(a,2)**2))
assert eq((H(6),6*r2),(G(14),7*r2),(G(14)**2,98)) and P(eqt(12),(6*r3,36*r3))
# practice
assert eq((H(5),5*r2),(H(4*r2),8),(G(8),4*r2),(G(3),3*r2/2),(H(9),9*r2),(G(20),10*r2),(G(20)**2,200))
assert P(sh(4),(4*r3,8)) and P(sh(5),(5*r3,10)) and P(hy(20),(10,10*r3)) and P(hy(9),(Rational(9,2),9*r3/2))
assert P(lg(6*r3),(6,12)) and P(lg(12),(4*r3,8*r3)) and P(eqt(10),(5*r3,25*r3)) and eq((9/s(60),6*r3))
# Added examples (numbers above are from before they were added):
assert P((G(12),),(6*r2,)) and P(hy(16),(8,8*r3)) and round(float(8*r3),1)==13.9 and P(lg(15),(5*r3,10*r3))
