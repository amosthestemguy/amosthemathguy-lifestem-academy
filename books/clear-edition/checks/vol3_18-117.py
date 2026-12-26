import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from geo_helper import Topic
from sympy import *
R=Rational;para=lambda b,h:b*h;tri=lambda b,h:R(1,2)*b*h
T=Topic('vol3/18-117.tex');ap=lambda n,s:simplify(R(s,2)/tan(pi/n));A=lambda a,P:R(1,2)*a*P;reg=lambda n,s:simplify(A(ap(n,s),n*s))
ADDED=(7, 8, 9)  # examples added later: T.ex below counts without them, ADD counts only them
ALL=T.E;T.E=[e for i,e in enumerate(ALL,1) if i not in ADDED]
def ADD(i,*v):
    for q in v:T.has(ALL[ADDED[i-1]-1][1],q,'added%d'%i)
T.ex(1,60);T.ex(2,R(360,10));T.ex(3,R(360,24));T.ex(4,A(R(11,2),40));T.ex(5,A(R(121,10),80));T.ex(6,R(240,40));T.ex(7,ap(6,8),reg(6,8));T.ex(8,ap(6,12),reg(6,12));T.ex(9,ap(4,10),reg(4,10));T.ex(10,ap(3,6),reg(3,6))
# the given apothems fit the given sides (rounded)
for n,s,a in[(5,8,5.5),(8,10,12.1),(5,10,6.9),(8,8,9.7),(10,4,6.2)]:assert abs(N(ap(n,s))-a)<.06
V=[72,30,9,A(5,40),A(R(69,10),50),A(R(97,10),64),A(R(62,10),40),R(220,40),R(180,5),ap(6,10),reg(6,6),reg(6,4),reg(6,10),ap(3,12)]
for i,v in enumerate(V,1):T.pr(i,v)
assert (R(360,5),R(360,12),R(360,40))==(72,30,9);T.pr(12,round(N(reg(6,4)),2));T.pr(14,reg(3,12))
T.done()
# Added examples (numbers above are from before they were added):
ADD(1,48,A(R(72,10),48));assert A(R(72,10),6)*8==A(R(72,10),48);ADD(2,R(300,5));assert A(5,60)==150;ADD(3,120,A(R(173,10),120))
for n,z,a in[(8,6,7.2),(6,20,17.3)]:assert abs(N(ap(n,z))-a)<.06
