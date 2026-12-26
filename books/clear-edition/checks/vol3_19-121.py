import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from geo_helper import Topic
from sympy import *
R=Rational;para=lambda b,h:b*h;tri=lambda b,h:R(1,2)*b*h
T=Topic('vol3/19-121.tex');lat=lambda s,l:R(1,2)*4*s*l;sq=lambda s,l:s**2+lat(s,l);sl=lambda s,h:sqrt(R(s,2)**2+h**2);co=lambda r,l:pi*r**2+pi*r*l;hy=lambda a,b:sqrt(a**2+b**2)
ADDED=(5, 6, 11)  # examples added later: T.ex below counts without them, ADD counts only them
ALL=T.E;T.E=[e for i,e in enumerate(ALL,1) if i not in ADDED]
def ADD(i,*v):
    for q in v:T.has(ALL[ADDED[i-1]-1][1],q,'added%d'%i)
T.ex(1,sq(10,13));T.ex(2,sq(6,5));T.ex(3,sl(12,8),sq(12,sl(12,8)));T.ex(4,sl(10,12),lat(10,sl(10,12)));T.ex(5,co(3,5));T.ex(6,co(5,hy(5,12)),round(N(co(5,13)),2));T.ex(7,co(6,hy(6,8)));T.ex(8,13,sqrt(13**2-5**2));assert pi*5*13==65*pi
assert (sl(10,12),sl(6,4),hy(3,4))==(13,5,5) and abs(sl(8,6.708)-7.8)<.05 # pictures match
V=[hy(9,12),sl(16,6),R(1,2)*24*10,36+R(1,2)*24*10,sq(8,R(78,10)),sq(8,sl(8,3)),lat(14,25),sq(30,sl(30,8)),co(3,7),pi*4*9,co(8,hy(8,6)),co(7,hy(7,24)),R(48,6),R(300-100,20)]
for i,v in enumerate(V,1):T.pr(i,v)
T.pr(7,sq(14,25));T.pr(12,round(N(co(7,25)),2))
T.done()
# Added examples (numbers above are from before they were added):
ADD(1,lat(8,5));ADD(2,5);assert sq(4,5)==56;ADD(3,hy(8,15),co(8,17))
