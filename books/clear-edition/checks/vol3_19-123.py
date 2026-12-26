import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from geo_helper import Topic
from sympy import *
R=Rational;para=lambda b,h:b*h;tri=lambda b,h:R(1,2)*b*h
T=Topic('vol3/19-123.tex');P=lambda B,h:R(1,3)*B*h;c=lambda r,h:P(pi*r**2,h)
ADDED=(4, 9, 10)  # examples added later: T.ex below counts without them, ADD counts only them
ALL=T.E;T.E=[e for i,e in enumerate(ALL,1) if i not in ADDED]
def ADD(i,*v):
    for q in v:T.has(ALL[ADDED[i-1]-1][1],q,'added%d'%i)
T.ex(1,P(81,10));T.ex(2,P(36,4));T.ex(3,P(8*5,6));T.ex(4,P(tri(8,5),9));T.ex(5,c(6,8),round(N(c(6,8)),2));T.ex(6,c(4,3));T.ex(7,sqrt(13**2-5**2),c(5,12));T.ex(8,sqrt(R(48*3,9)));T.ex(9,R(300,25));T.ex(10,R(70*3,30))
V=[P(30,6),P(36,10),P(144,7),P(9*4,5),P(tri(6,4),10),c(3,4),c(6,5),c(9,7),c(5,6),c(8,sqrt(100-64)),sqrt(R(75*3,9)),R(24*3,9),R(300,25)]
for i,v in enumerate(V,1):T.pr(i,v)
T.pr(9,round(N(c(5,6)),2));assert P(48,9)==144 and 48*9==432;T.pr(14,'pyramid $144','prism $432')
T.done()
# Added examples (numbers above are from before they were added):
ADD(1,P(21,7));ADD(2,c(3,2),round(N(6*pi),2));ADD(3,P(90,1))
