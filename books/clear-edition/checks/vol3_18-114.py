import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from geo_helper import Topic
from sympy import *
R=Rational;para=lambda b,h:b*h;tri=lambda b,h:R(1,2)*b*h
T=Topic('vol3/18-114.tex')
ADDED=(3, 9, 10)  # examples added later: T.ex below counts without them, ADD counts only them
ALL=T.E;T.E=[e for i,e in enumerate(ALL,1) if i not in ADDED]
def ADD(i,*v):
    for q in v:T.has(ALL[ADDED[i-1]-1][1],q,'added%d'%i)
rt=lambda a,b:'%s:%s'%(Rational(a,b).p,Rational(a,b).q)
def side(a,b):q=sqrt(R(a,b));return q
T.ex(1,R(4,6),R(4,6)**2);T.ex(2,rt(25,64));T.ex(3,'4:7');assert side(16,49)==R(4,7);T.ex(4,side(50,72));T.ex(5,24*R(5,3),27*R(25,9));T.ex(6,32*R(3,4));T.ex(7,3*25);T.ex(8,260*R(9,25));T.ex(9,side(54,96),36/side(54,96))
for i,v in enumerate([R(2,5),R(2,5)**2,R(7,4)**2,side(9,64),side(49,81),side(18,32)],1):T.pr(i,rt(v.p,v.q))
for i,v in enumerate([21*R(5,3),20*R(9,4),150*R(4,25),90*R(4,9),12*4,30*R(6,5),18*R(30,18)**2,sqrt(3)],7):T.pr(i,v)
T.done()
# Added examples (numbers above are from before they were added):
ADD(1,'9:25');assert R(15,25)**2==R(9,25);ADD(2,10*4);ADD(3,R(14,10)**2,'about 2 times')
