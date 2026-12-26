import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from geo_helper import Topic
from sympy import *
R=Rational;para=lambda b,h:b*h;tri=lambda b,h:R(1,2)*b*h
T=Topic('vol3/18-118.tex');K=lambda r:pi*r**2
ADDED=(5, 7, 9)  # examples added later: T.ex below counts without them, ADD counts only them
ALL=T.E;T.E=[e for i,e in enumerate(ALL,1) if i not in ADDED]
def ADD(i,*v):
    for q in v:T.has(ALL[ADDED[i-1]-1][1],q,'added%d'%i)
T.ex(1,R(11-6,20));T.ex(2,R(6,4+6+5));T.ex(3,R(4,15));T.ex(4,R(10-4,18));T.ex(5,R(3*2,8*6));T.ex(6,K(3)/100);T.ex(7,K(2)/K(10));T.ex(8,1-K(4)/64)
assert '%.3f %.3f'%(N(K(3)/100),N(1-pi/4))=='0.283 0.215'
V=[R(4,10),R(7-3,12),R(12-2,16),R(5,20),R(24-15,24),R(40,40+5+45),R(4,20),K(4)/144,K(3)/36,K(3)/K(12),1-K(2)/K(6),R(2,6),R(6**2,10**2),1-K(5)/300]
for i,v in enumerate(V,1):T.pr(i,v)
T.done()
# Added examples (numbers above are from before they were added):
ADD(1,R(12-9,12));ADD(2,120-20,1-R(5*4,12*10));ADD(3,R(16,64));assert K(4)/K(8)==R(1,4)
