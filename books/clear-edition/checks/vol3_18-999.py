import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from geo_helper import Topic
from sympy import *
R=Rational;para=lambda b,h:b*h;tri=lambda b,h:R(1,2)*b*h
T=Topic('vol3/18-999.tex');K=lambda r:pi*r**2
T.ex(1,48*30,R(48*30,250),'6\\text{ gallons}');assert ceiling(R(48*30,250))==6;T.ex(2,50*26*pi,round(N(50*26*pi)));T.ex(3,R(120,360)*K(15))
V=[tri(14,18),R(1,2)*(45+65)*30,tri(24,36),6*4**2,K(8)/8,R(135,360)*2*pi*40,K(8)-K(6)]
for i,v in enumerate(V,1):T.pr(i,v)
assert round(N(5*R(1,2)*3*sqrt(3)*36))==468;T.pr(8,'468');a,b=N(8/K(5)),N(14/K(7));assert b<a and round(100*a)==10 and round(100*b)==9;T.pr(9,'14 in');T.pr(10,K(20)/100**2)
T.done()
