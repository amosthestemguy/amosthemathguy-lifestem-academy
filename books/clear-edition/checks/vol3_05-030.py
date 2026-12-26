from math import *
s,c,t=sin,cos,tan
def sol(f,ans,wrap=True):  # ans in multiples of pi on [0,2pi): each works, and a scan finds no others
    assert all(abs(f(a*pi))<1e-9 and 0<=a<2 for a in ans)
    for i in range(20001):
        x=2*pi*i/20000
        if min([abs(x-a*pi) for a in ans]+[abs(x-2*pi)*(0 in ans)+9*(0 not in ans)])>.01: assert abs(f(x))>1e-6,(x/pi)
r3,r2=sqrt(3),sqrt(2); A,B,C,D=1/6,5/6,7/6,11/6; T=1/3
# examples
sol(lambda x:2*s(x)-1,[A,B]); sol(lambda x:2*c(x)+r3,[B,C]); sol(lambda x:t(x)+1,[.75,1.75]); sol(lambda x:2*s(x)+r2,[1.25,1.75]); sol(lambda x:c(x)-1,[0]); assert 2>1
assert (round(asin(.3),4),round(asin(.3),2),round(pi-asin(.3),2))==(.3047,.3,2.84)
for k in range(-3,4):
    assert abs(s(pi/6+2*k*pi)-.5)<1e-9 and abs(s(5*pi/6+2*k*pi)-.5)<1e-9 and abs(t(pi/3+k*pi)-r3)<1e-9 and abs(c(pi/2+k*pi))<1e-9
    assert abs(c(pi/4+2*k*pi)-r2/2)<1e-9 and abs(c(7*pi/4+2*k*pi)-r2/2)<1e-9 and abs(t(3*pi/4+k*pi)+1)<1e-9
sol(lambda x:s(x)-.5,[A,B]); sol(lambda x:t(x)-r3,[T,4*T]); sol(c,[.5,1.5])   # general solutions list every angle in one turn
sol(lambda x:2*c(x)**2-c(x)-1,[2*T,4*T,0]); sol(lambda x:2*s(x)**2-3*s(x)+1,[A,B,.5]); sol(lambda x:t(x)**2-3,[T,2*T,4*T,5*T])
sol(lambda x:s(2*x)-c(x),[.5,1.5,A,B]); sol(lambda x:s(2*x)+s(x),[0,1,2*T,4*T]); sol(lambda x:c(2*x)-3*c(x)+2,[T,5*T,0]); sol(lambda x:c(2*x)-.5,[A,B,C,D]); sol(lambda x:s(3*x)-1,[A,B,1.5])
# practice
sol(s,[0,1]); sol(lambda x:2*c(x)-1,[T,5*T]); sol(lambda x:t(x)-1,[.25,1.25]); sol(lambda x:2*s(x)+r3,[4*T,5*T]); sol(lambda x:r2*c(x)+1,[.75,1.25])
assert (round(acos(.8),2),round(2*pi-acos(.8),2))==(.64,5.64)
sol(lambda x:c(x)-r2/2,[.25,1.75]); sol(lambda x:t(x)+1,[.75,1.75])
sol(lambda x:2*c(x)**2-3*c(x)+1,[0,T,5*T]); sol(lambda x:2*s(x)**2+s(x)-1,[A,B,1.5]); sol(lambda x:4*s(x)**2-1,[A,B,C,D]); sol(lambda x:s(x)*t(x)-s(x),[0,.25,1,1.25])
sol(lambda x:s(2*x)-s(x),[0,T,1,5*T]); sol(lambda x:c(2*x)+c(x),[T,1,5*T]); sol(lambda x:s(2*x)-1,[.25,1.25]); sol(lambda x:2*c(3*x)-2,[0,2*T,4*T])
# added examples
import math as _m
_n=lambda f:[k for k in range(48) if abs(f(k*_m.pi/24))<1e-9]
assert _n(lambda t:_m.sin(t)+1)==[36] and _n(lambda t:_m.sin(t)*(_m.cos(t)-1))==[0,24] and _n(lambda t:2*_m.sin(t)-1)[0]==4 and round(_m.pi/6,2)==.52
