import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from geo_helper import Topic
from sympy import *
R=Rational;para=lambda b,h:b*h;tri=lambda b,h:R(1,2)*b*h
T=Topic('vol3/18-112.tex')
ADDED=(3, 9, 11)  # examples added later: T.ex below counts without them, ADD counts only them
ALL=T.E;T.E=[e for i,e in enumerate(ALL,1) if i not in ADDED]
def ADD(i,*v):
    for q in v:T.has(ALL[ADDED[i-1]-1][1],q,'added%d'%i)
def shoe(p):return abs(sum(p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p))))*R(1,2)
T.ex(1,para(12,7));T.ex(2,para(10,6));T.ex(3,12*8*sin(pi/6));T.ex(4,tri(15,8));T.ex(5,tri(10,7));T.ex(6,tri(6,5));T.ex(7,shoe([(0,0),(6,0),(2,5)]))
T.ex(8,R(48*2,16));T.ex(9,R(60,5));T.ex(10,R(13*8,10))
A=[36,30,121,63,45,27,35,tri(7,R(54,10)),R(120,15),R(96,12),R(168,12),10*8*sin(pi/6)]
for i,a in enumerate(A,1):T.pr(i,a)
assert shoe([(1,1),(9,1),(4,7)])==24;T.pr(13,'24 square units');T.pr(14,R(15*8,10))
assert A[:7]==[para(9,4),tri(12,5),11**2,tri(14,9),para(9,5),tri(9,6),tri(7,10)]
T.done()
# Added examples (numbers above are from before they were added):
ADD(1,para(11,5));ADD(2,tri(4,9),tri(4,9)*6);ADD(3,54*2,R(54*2,9));assert tri(12,9)==54
