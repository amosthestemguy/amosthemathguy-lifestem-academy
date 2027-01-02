from math import *
t=tan; c=lambda x:1/tan(x); s=lambda x:1/cos(x); k=lambda x:1/sin(x)
def chk(f,p,a0,gap,rng=None):  # smallest period p; the asymptotes are exactly a0+gap*k; range outside (lo,hi)
    X=[.0173+i*.0419 for i in range(200)]
    X=[x for x in X if abs(f(x))<1e4 and abs(f(x+p))<1e4]
    assert all(abs(f(x+p)-f(x))<1e-5*(1+f(x)**2) for x in X)
    for q in (2,3): assert any(abs(f(x+p/q)-f(x))>1e-3 for x in X)
    e=1e-7
    for j in range(-3,4): assert abs(f(a0+gap*j+e))>1e4
    N=4000; assert all(abs(f(a0+gap*(i+.5)/N*1.0))<1e6 for i in range(N))
    for i in range(20,N-20): assert abs(f(a0+gap*i/N))<1e4
    if rng: lo,hi=rng; v=[f(.00317+i*p/20011) for i in range(20011)]; assert abs(max(y for y in v if y<(lo+hi)/2)-lo)<1e-3 and abs(min(y for y in v if y>(lo+hi)/2)-hi)<1e-3
P=pi
# examples
chk(lambda x:t(2*x),P/2,P/4,P/2); chk(lambda x:t(x/3),3*P,1.5*P,3*P); chk(lambda x:2*t(x-P/4),P,.75*P,P)
f=lambda x:2*t(x-P/4); assert abs(f(P/4))<1e-9 and abs(f(P/2)-2)<1e-9 and abs(f(0)+2)<1e-9
chk(lambda x:c(x-P/4),P,P/4,P); chk(lambda x:3*c(4*x),P/4,0,P/4); f=lambda x:5*t(4*x); chk(f,P/4,P/8,P/4); assert abs(f(P/16)-5)<1e-9
chk(lambda x:2*s(x),2*P,P/2,P,(-2,2)); chk(lambda x:k(2*x),P,0,P/2,(-1,1)); chk(lambda x:s(2*x),P,P/4,P/2)
chk(lambda x:k(x-P/4),2*P,P/4,P,(-1,1)); chk(lambda x:2*s(3*x-P)+1,2*P/3,P/2,P/3,(-1,3))
# practice
chk(t,P,P/2,P); chk(c,P,0,P); chk(lambda x:t(3*x),P/3,P/6,P/3); chk(lambda x:s(4*x),P/2,P/8,P/4); chk(k,2*P,0,P,(-1,1)); chk(lambda x:3*s(x),2*P,P/2,P,(-3,3))
chk(lambda x:t(x/2),2*P,P,2*P); chk(lambda x:c(2*x),P/2,0,P/2); chk(lambda x:t(x-P/3),P,5*P/6,P); chk(lambda x:c(x+P/6),P,-P/6,P)
chk(lambda x:s(3*x),2*P/3,P/6,P/3); chk(lambda x:4*k(2*x),P,0,P/2,(-4,4)); chk(lambda x:2*k(x)-3,2*P,0,P,(-5,-1))
f=lambda x:3*t(2*x); chk(f,P/2,P/4,P/2); assert abs(f(P/8)-3)<1e-9 and abs(t(P/4)-1)<1e-9
# 16: explanation, read by hand
# added examples
import math as _m
assert all(abs(_m.tan(5*(t+_m.pi/5))-_m.tan(5*t))<1e-6 for t in(.1,.25)) and all(abs(_m.sin(k*_m.pi))<1e-9 for k in range(4))
assert abs(1/_m.tan((.7+2*_m.pi)/2)-1/_m.tan(.35))<1e-9 and (4/_m.cos(0)-1,4/_m.cos(_m.pi)-1)==(3,-5)
