import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from geo_helper import Topic
from sympy import *
R=Rational;para=lambda b,h:b*h;tri=lambda b,h:R(1,2)*b*h
T=Topic('vol3/19-125.tex');rt=lambda q:'%s:%s'%(q.p,q.q);sim=lambda a,b:len({R(x,y) for x,y in zip(a,b)})==1
ADDED=(4, 12, 13)  # examples added later: T.ex below counts without them, ADD counts only them
ALL=T.E;T.E=[e for i,e in enumerate(ALL,1) if i not in ADDED]
def ADD(i,*v):
    for q in v:T.has(ALL[ADDED[i-1]-1][1],q,'added%d'%i)
assert sim((4,10),(6,15)) and not sim((3,2,4),(6,4,10)) and sim((3,9),(5,15)) and sim((2,7),(6,21)) and not sim((2,3,5),(4,6,9))
T.ex(1,R(4,6),R(10,15));T.ex(2,R(4,10),'not similar');T.ex(3,R(3,5));T.ex(4,rt(R(2,3)**2),rt(R(2,3)**3));T.ex(5,R(3,5)**2,R(3,5)**3);T.ex(6,rt(cbrt(R(8,125))));T.ex(7,sqrt(R(50,72))**3);T.ex(8,32*pi*R(10,4)**3);T.ex(9,30*4);T.ex(10,112/cbrt(R(64,216))**2)
T.pr(1,'yes','1:3');T.pr(2,'no');q=cbrt(R(27,64))
for i,v in enumerate([R(3,4)**2,R(3,4)**3,cbrt(R(27,1000)),sqrt(R(9,16)),q**2,sqrt(R(16,49))**3],3):T.pr(i,rt(v))
for i,v in enumerate([5*8,40*R(27,8),100*R(4,25),216*pi*R(2,6)**3,90/cbrt(R(54,128))**2],9):T.pr(i,v)
assert 3**3==27;T.pr(14,'27 times')
T.done()
# Added examples (numbers above are from before they were added):
ADD(1,'Yes');assert sim((4,4,4),(7,7,7));ADD(2,4*27);ADD(3,5*100)
