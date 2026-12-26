import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from geo_helper import Topic
from sympy import *
R=Rational;para=lambda b,h:b*h;tri=lambda b,h:R(1,2)*b*h
T=Topic('vol3/18-116.tex');K=lambda r:pi*r**2;S=lambda n,r:R(n,360)*K(r);seg=lambda r:S(90,r)-tri(r,r)
ADDED=(3, 5, 6)  # examples added later: T.ex below counts without them, ADD counts only them
ALL=T.E;T.E=[e for i,e in enumerate(ALL,1) if i not in ADDED]
def ADD(i,*v):
    for q in v:T.has(ALL[ADDED[i-1]-1][1],q,'added%d'%i)
T.ex(1,K(7),round(N(K(7)),2));T.ex(2,K(6));T.ex(3,2*sqrt(64));T.ex(4,S(72,10));T.ex(5,S(90,6));T.ex(6,S(210,12));T.ex(7,12*pi/K(6)*360);T.ex(8,sqrt(18*pi/S(45,1)));T.ex(9,K(12)-K(10));T.ex(10,seg(8));T.ex(11,seg(6))
A=[K(9),K(7),K(5),sqrt(81),S(180,4),S(36,10),S(60,6),S(120,10),S(225,8),27*pi/K(9)*360,sqrt(4*pi/S(40,1)),24*pi/K(12)*360,K(9)-K(5),seg(10)]
for i,a in enumerate(A,1):T.pr(i,a)
T.pr(3,round(N(K(5)),2));T.pr(12,R(60,360)*2*pi*12)
T.done()
# Added examples (numbers above are from before they were added):
ADD(1,11,K(11));ADD(3,K(4),round(N(K(4)),2));ADD(2,S(180,10))
