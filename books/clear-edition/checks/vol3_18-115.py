import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from geo_helper import Topic
from sympy import *
R=Rational;para=lambda b,h:b*h;tri=lambda b,h:R(1,2)*b*h
T=Topic('vol3/18-115.tex');C=lambda r:2*pi*r;L=lambda n,r:R(n,360)*C(r)
ADDED=(3, 4, 10)  # examples added later: T.ex below counts without them, ADD counts only them
ALL=T.E;T.E=[e for i,e in enumerate(ALL,1) if i not in ADDED]
def ADD(i,*v):
    for q in v:T.has(ALL[ADDED[i-1]-1][1],q,'added%d'%i)
T.ex(1,C(9),round(N(C(9)),2));T.ex(2,pi*10);T.ex(3,20*pi/(2*pi));T.ex(4,L(60,12));T.ex(5,L(90,8));T.ex(6,L(120,10));T.ex(7,L(240,9));T.ex(8,10*pi/L(150,1));T.ex(9,8*pi/L(72,1));T.ex(10,6*pi/C(9)*360)
A=[C(4),7*pi,C(7),30*pi/(2*pi),L(60,6),L(180,9),L(90,12),L(45,16),L(150,8),L(300,5),15*pi/L(135,1),4*pi/L(40,1),5*pi/C(10)*360,14*pi/C(12)*360]
for i,a in enumerate(A,1):T.pr(i,a)
T.pr(3,round(N(C(7)),2))
T.done()
# Added examples (numbers above are from before they were added):
ADD(1,C(8));assert pi*16==C(8);ADD(2,10*C(35),round(N(700*pi)));ADD(3,120,L(120,15))
