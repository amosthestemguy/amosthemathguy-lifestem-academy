import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from geo_helper import Topic
from sympy import *
R=Rational;para=lambda b,h:b*h;tri=lambda b,h:R(1,2)*b*h
T=Topic('vol3/19-999.tex')
T.ex(1,pi*25+2*pi*5*12);T.ex(2,25*12*5,1500*R(15,2));V=R(1,3)*pi*36*15;T.ex(3,V,V/(36*pi))
for i,v in enumerate([2*(80+24+30),2*(5+4)*3+20,pi*7*12,round(1000*N(pi*3)),R(1,3)*pi*36*5,R(1,3)*230**2*147,4*pi*25],1):T.pr(i,v) if i!=4 else T.pr(4,'9{,}425');assert v!=0
assert round(1000*N(pi*3))==9425 and R(4,3)*pi*27==R(1,3)*pi*9*12==36*pi;T.pr(8,'36\\pi','Yes');T.pr(9,90+2-32);T.pr(10,'55{,}296');assert R(1,2)*48**3==55296
T.done()
