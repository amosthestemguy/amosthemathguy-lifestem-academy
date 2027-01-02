from sympy import *
R=lambda r,t:(simplify(r*cos(t)),simplify(r*sin(t)))
def P(x,y): return sqrt(x*x+y*y),(atan2(y,x)+2*pi)%(2*pi)
s2,s3=sqrt(2),sqrt(3)
for (r,t),w in {(4,5*pi/6):(-2*s3,2),(6,2*pi/3):(-3,3*s3),(5,pi):(-5,0),(4,pi/3):(2,2*s3),(6,5*pi/6):(-3*s3,3),(1,pi):(-1,0),(2*s2,7*pi/4):(2,-2),(-4,pi/2):(0,-4)}.items(): assert R(r,t)==w
for (x,y),w in {(-3,3):(3*s2,3*pi/4),(1,-s3):(2,5*pi/3),(-2*s3,-2):(4,7*pi/6),(0,-4):(4,3*pi/2),(1,1):(s2,pi/4),(0,5):(5,pi/2),(-2,2):(2*s2,3*pi/4),(s3,-1):(2,11*pi/6),(-1,-s3):(2,4*pi/3)}.items(): assert tuple(map(simplify,P(x,y)))==w
same=lambda *n:len({R(*q) for q in n})==1
assert same((-3,pi/4),(3,5*pi/4)) and same((2,pi/3),(2,7*pi/3),(-2,4*pi/3)) and same((-5,pi/6),(5,7*pi/6)) and same((3,pi/4),(3,9*pi/4),(-3,5*pi/4))
t=symbols('t')
def curve(r,F): x,y=r*cos(t),r*sin(t);assert simplify(F(x,y))==0
curve(4*cos(t),lambda x,y:x*x+y*y-4*x);curve(3/sin(t),lambda x,y:y-3);curve(12/(3*cos(t)+4*sin(t)),lambda x,y:3*x+4*y-12)
curve(4,lambda x,y:x*x+y*y-16);curve(2*sec(t),lambda x,y:x-2);curve(6*sin(t),lambda x,y:x*x+y*y-6*y);curve(5/(2*cos(t)-sin(t)),lambda x,y:2*x-y-5)
# added examples
import math as _m
_c=lambda r,t:(r*_m.cos(t),r*_m.sin(t)); _q=lambda p,q:all(abs(a-b)<1e-9 for a,b in zip(p,q))
assert _q(_c(3,-_m.pi/2),_c(3,1.5*_m.pi)) and _q(_c(-2,_m.pi/3),(-1,-3**.5)) and _q(_c(8**.5,1.25*_m.pi),(-2,-2))
