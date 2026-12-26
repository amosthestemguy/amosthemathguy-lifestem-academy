from math import *
s,c=sin,cos; z=lambda a,b:abs(a-b)<1e-10; d=pi/180
for x in (.31,1.7,4.2):
    A,B=x,x/3+.2
    for a,b in [(s(5*x)*c(3*x),(s(8*x)+s(2*x))/2),(2*c(4*x)*c(2*x),c(2*x)+c(6*x)),(s(5*x)*s(3*x),(c(2*x)-c(8*x))/2),(c(3*x)*s(x),(s(4*x)-s(2*x))/2),
    (s(9*x)+s(3*x),2*s(6*x)*c(3*x)),(c(7*x)+c(3*x),2*c(5*x)*c(2*x)),(s(6*x)-s(2*x),2*c(4*x)*s(2*x)),(c(5*x)-c(3*x),-2*s(4*x)*s(x)),
    ((s(A)+s(B))/(c(A)+c(B)),tan((A+B)/2)),(2*s(A)*c(B),s(A+B)+s(A-B)),(s(3*x)*c(x),(s(4*x)+s(2*x))/2),(c(6*x)*c(x),(c(5*x)+c(7*x))/2),(s(7*x)*s(2*x),(c(5*x)-c(9*x))/2),
    (2*c(5*x)*s(3*x),s(8*x)-s(2*x)),(s(5*x)+s(x),2*s(3*x)*c(2*x)),(c(8*x)+c(2*x),2*c(5*x)*c(3*x)),(s(7*x)-s(x),2*c(4*x)*s(3*x)),(c(9*x)-c(x),-2*s(5*x)*s(4*x)),((s(4*x)+s(2*x))/(c(4*x)+c(2*x)),tan(3*x))]: assert z(a,b)
for a,b in [(s(75*d)+s(15*d),sqrt(6)/2),(c(75*d)-c(15*d),-sqrt(2)/2),(s(75*d)*s(15*d),.25),(c(75*d)+c(15*d),sqrt(6)/2),(s(75*d)-s(15*d),sqrt(2)/2),(c(75*d)*c(15*d),.25),(s(7*pi/12)*c(pi/12),(2+sqrt(3))/4)]: assert z(a,b)
def sol(f,ans):
    assert all(abs(f(a*pi))<1e-9 for a in ans)
    for i in range(20001):
        x=2*pi*i/20000
        if min(abs(x-a*pi) for a in ans+[2])>.01: assert abs(f(x))>1e-6
sol(lambda x:s(3*x)+s(x),[0,.5,1,1.5]); sol(lambda x:c(3*x)+c(x),[.25,.5,.75,1.25,1.5,1.75]); sol(lambda x:s(3*x)-s(x),[0,.25,.75,1,1.25,1.75])
# added examples
import math as _m
for _v in(.3,.7,1.9,2.6):
    assert abs(_m.sin(7*_v)+_m.sin(3*_v)-2*_m.sin(5*_v)*_m.cos(2*_v))<1e-9 and abs((_m.sin(5*_v)-_m.sin(_v))/(_m.cos(5*_v)+_m.cos(_v))-_m.tan(2*_v))<1e-9
_z=[k for k in range(24) if abs(_m.cos(3*k*_m.pi/12)-_m.cos(k*_m.pi/12))<1e-9]; assert _z==[0,6,12,18]
