import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from geo_helper import Topic
from sympy import *
R=Rational;para=lambda b,h:b*h;tri=lambda b,h:R(1,2)*b*h
T=Topic('vol3/19-120.tex');S=lambda B,P,h:2*B+P*h;box=lambda a,b,c:2*(a*b+b*c+a*c);cy=lambda r,h:2*pi*r**2+2*pi*r*h;x=symbols('x',positive=True);s=lambda e:solve(e,x)[0]
ADDED=(5, 6, 10)  # examples added later: T.ex below counts without them, ADD counts only them
ALL=T.E;T.E=[e for i,e in enumerate(ALL,1) if i not in ADDED]
def ADD(i,*v):
    for q in v:T.has(ALL[ADDED[i-1]-1][1],q,'added%d'%i)
T.ex(1,box(5,4,3));T.ex(2,box(3,2,4));T.ex(3,box(4,4,4));T.ex(4,S(24,6+8+sqrt(100),12));T.ex(5,cy(3,5));T.ex(6,cy(4,12),round(N(cy(4,12)),2));T.ex(7,cy(5,7));T.ex(8,s(cy(5,x)-100*pi))
V=[box(7,7,7),box(8,5,2),20*5,S(15,16,10),box(6,3,4),S(tri(3,4),3+4+5,10),cy(3,10),cy(6,9),cy(2,6),cy(4,3),2*pi*7*2,sqrt(R(150,6)),s(cy(4,x)-80*pi),s(box(5,3,x)-94)]
for i,v in enumerate(V,1):T.pr(i,v)
T.pr(7,round(N(cy(3,10)),2))
T.done()
# Added examples (numbers above are from before they were added):
ADD(1,box(7,2,3));ADD(2,s(S(24,20,x)-148));assert box(6,4,5)==148;ADD(3,cy(4,11)-2*pi*16,round(N(88*pi),2))
