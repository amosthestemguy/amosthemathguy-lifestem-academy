import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from geo_helper import Topic
from sympy import *
R=Rational;para=lambda b,h:b*h;tri=lambda b,h:R(1,2)*b*h
T=Topic('vol3/19-122.tex');cy=lambda r,h:pi*r**2*h
T.ex(1,6*4*9);T.ex(2,5**3);T.ex(3,tri(6,4)*10);T.ex(4,24*6);T.ex(5,cy(4,7),round(N(cy(4,7)),2));T.ex(6,cy(3,8));T.ex(7,cy(5,4));T.ex(8,R(60,12));T.ex(9,R(250,25));T.ex(10,sqrt(R(216,24)))
V=[60,6**3,35*4,8*5*3,tri(5,4)*9,cy(2,10),cy(3,7),cy(3,5),cy(7,2),R(96,16),cbrt(64),R(144,36),sqrt(R(200,8)),cy(6,20)-cy(5,20)]
for i,v in enumerate(V,1):T.pr(i,v)
assert 3*4*5==60;T.pr(7,round(N(cy(3,7)),2))
T.done()
