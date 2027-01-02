import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from geo_helper import Topic
from sympy import *
R=Rational;para=lambda b,h:b*h;tri=lambda b,h:R(1,2)*b*h
T=Topic('vol3/19-124.tex');S=lambda r:4*pi*r**2;V=lambda r:R(4,3)*pi*r**3
ADDED=(5, 7, 11)  # examples added later: T.ex below counts without them, ADD counts only them
ALL=T.E;T.E=[e for i,e in enumerate(ALL,1) if i not in ADDED]
def ADD(i,*v):
    for q in v:T.has(ALL[ADDED[i-1]-1][1],q,'added%d'%i)
T.ex(1,S(6),V(6));T.ex(2,S(3),V(3));T.ex(3,S(9),V(9),round(N(S(9)),2),round(N(V(9)),2));T.ex(4,V(5));T.ex(5,V(3)/2);T.ex(6,S(4)/2+pi*16);T.ex(7,V(3)/(pi*9*6));T.ex(8,sqrt(R(100,4)));T.ex(9,cbrt(288*R(3,4)));T.ex(10,cbrt(R(32,4)))
for i,v in enumerate([S(5),S(4),V(12),S(2),S(10),S(7),V(3),V(6)/2,S(5)/2+pi*25,sqrt(16),V(sqrt(36)),cbrt(27),cbrt(125),1000-V(5)],1):T.pr(i,v)
T.pr(4,V(2));T.pr(5,V(10));T.pr(6,round(N(S(7)),2));T.pr(7,'113.10');assert '%.2f'%N(V(3))=='113.10';T.pr(13,S(5))
T.done()
# Added examples (numbers above are from before they were added):
ADD(1,11,S(11));ADD(2,V(9)/2);ADD(3,8,V(8));assert S(8)==256*pi
