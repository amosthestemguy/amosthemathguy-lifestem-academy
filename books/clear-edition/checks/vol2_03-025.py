from sympy import *
x=symbols('x',real=True); r=Rational; I=Interval; s=lambda e:solveset(e,x,S.Reals)
G=lambda a:I.open(a,oo); g=lambda a:I(a,oo); L=lambda a:I.open(-oo,a); l=lambda a:I(-oo,a); R=S.Reals
T=[(x+4>9,G(5)),(3*x<=12,l(4)),(-2*x>8,L(-4)),(x/-3>=2,l(-6)),(x-5>=-2,g(3)),(-4*x+7>23,L(-4)),(5-x<=1,g(4)),(3*(x-2)<=5*x+4,g(-5)),((2*x-1)/3<5,L(8)),((2-3*x)/4>=(x+5)/2,l(-r(8,5))),
(x-7<-3,L(4)),(5*x>=-15,g(-3)),(-3*x<12,G(-4)),(x/3<2,L(6)),(x/-2<=1,g(-2)),(2*x+5>11,G(3)),(5-x>=8,l(-3)),(-3*(x-2)>=12,l(-2)),(9-2*x>=3*x-1,l(2)),(4*x+3<7*x-12,G(5)),(2*(3*x+1)<=4*x-6,l(-4)),((3*x+2)/2>7,G(4)),((1-x)/3>=(x+1)/6,l(r(1,3)))]
for e,a in T: assert s(e)==a,(e,s(e))
d=lambda a,b:simplify(expand(a-b))
assert d(2*(x+3),2*x+1)>0 and not d(5*x-4,5*x+2)>=0 and d(3*x+7,3*(x+4))<0 and d(4*(x-1),4*x+3)<0 and not d(6*x+5,6*x-2)<=0
# added examples: 6, 12, 13, 17
assert s(-5*x<=20)==g(-4) and s(9>2*x+1)==L(4) and s(4*x+18<=50)==l(8) and not d(4*x-1,2*(2*x-3))<=0
