import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from geo_helper import Topic
from sympy import *
R=Rational;para=lambda b,h:b*h;tri=lambda b,h:R(1,2)*b*h
# by hand: cross sections (examples 8-11, practice 11-14)
T=Topic('vol3/19-119.tex')
ADDED=(4, 8, 10)  # examples added later: T.ex below counts without them, ADD counts only them
ALL=T.E;T.E=[e for i,e in enumerate(ALL,1) if i not in ADDED]
def ADD(i,*v):
    for q in v:T.has(ALL[ADDED[i-1]-1][1],q,'added%d'%i)
pr=lambda n:(n+2,2*n,3*n);py=lambda n:(n+1,n+1,2*n)
for F,V,E in[pr(n) for n in range(3,12)]+[py(n) for n in range(3,12)]:assert F+V==E+2
for k,c in[(1,pr(4)),(2,pr(3)),(3,pr(5)),(4,py(6))]:T.ex(k,*c)
T.ex(5,30+2-12);T.ex(6,8+12-2);T.ex(7,R(8*3,2),12+2-8)
F,V,E=pr(4);T.pr(1,'%d faces, %d edges, %d vertices'%(F,E,V))
for k,c in[(2,pr(6)),(3,py(4)),(4,py(3))]:T.pr(k,*c)
T.pr(5,12+2-6);T.pr(6,30+2-20);T.pr(7,7+10-2);T.pr(8,18+2-10);T.pr(9,R(12*5,2),30+2-12);n=10-2;T.pr(10,'%d sides'%n,3*n,2*n)
T.done(byhand_ex=(8,9,10,11),byhand_pr=(11,12,13,14))
# Added examples (numbers above are from before they were added):
ADD(1,*pr(9));ADD(2,10,py(5)[2]);assert py(5)==(6,6,10);ADD(3,R(12*5+20*6,2),90+2-32);assert 32+60==90+2
