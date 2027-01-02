import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from geo_helper import Topic
from sympy import *
R=Rational;para=lambda b,h:b*h;tri=lambda b,h:R(1,2)*b*h
T=Topic('vol3/18-113.tex');tz=lambda a,b,h:R(1,2)*(a+b)*h;x=symbols('x',positive=True);s=lambda e:solve(e,x)[0]
ADDED=(4, 9, 10)  # examples added later: T.ex below counts without them, ADD counts only them
ALL=T.E;T.E=[e for i,e in enumerate(ALL,1) if i not in ADDED]
def ADD(i,*v):
    for q in v:T.has(ALL[ADDED[i-1]-1][1],q,'added%d'%i)
T.ex(1,tz(14,8,6));T.ex(2,tz(10,6,4));T.ex(3,tz(6,10,R(15,2)));T.ex(4,s(tz(8,12,x)-60));T.ex(5,s(tz(10,x,7)-91));T.ex(6,tri(18,12));T.ex(7,tri(6,9))
T.ex(8,s(tri(9,x)-54));T.ex(9,s(tri(12,x)-84));d=2*sqrt(R(52,4)**2-12**2);T.ex(10,d,tri(24,d))
A=[tz(8,14,5),tri(8,10),tri(8,14),tz(7,11,6),tz(12,5,6),tri(10,16),tri(9,12),tz(R(5,2),R(11,2),3),s(tz(11,19,x)-90),s(tz(6,x,10)-75),s(tri(10,x)-65)]
for i,a in enumerate(A,1):T.pr(i,a)
d=2*sqrt(10**2-6**2);T.pr(12,d,tri(12,d));b=s(tz(x,x+4,7)-84);T.pr(13,b,b+4);T.pr(14,tri(16,2*sqrt(17**2-8**2)))
T.done()
# Added examples (numbers above are from before they were added):
ADD(1,tz(5,9,4));ADD(2,tri(60,80));ADD(3,8,6,tri(8,6));v=[(4,0),(0,3),(-4,0),(0,-3)];assert abs(sum(v[i][0]*v[(i+1)%4][1]-v[(i+1)%4][0]*v[i][1] for i in range(4)))/2==24
