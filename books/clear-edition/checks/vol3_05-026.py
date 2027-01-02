from math import *
X=[.37,1.1,2.2,2.9,3.7,4.4,5.3,6.1]
sec=lambda x:1/cos(x); csc=lambda x:1/sin(x); cot=lambda x:1/tan(x)
same=lambda f,g:all(abs(f(x)-g(x))<1e-8*(1+abs(f(x))) for x in X)
s,c,t=sin,cos,tan
I=[(lambda x:(1-c(x)**2)/s(x),s),(lambda x:s(x)*cot(x),c),(lambda x:(s(x)**2-1)/c(x),lambda x:-c(x)),(lambda x:sec(x)-sec(x)*s(x)**2,c),(lambda x:(cot(x)+t(x))/csc(x),sec),
(lambda x:sec(x)-c(x),lambda x:s(x)*t(x)),(lambda x:t(x)+cot(x),lambda x:sec(x)*csc(x)),(lambda x:s(x)/(1-c(x)),lambda x:(1+c(x))/s(x)),(lambda x:c(x)/(1-s(x)),lambda x:sec(x)+t(x)),
(lambda x:cot(x)*t(x),lambda x:1),(lambda x:c(x)*t(x),s),(lambda x:(1-s(x)**2)/c(x),c),(lambda x:sec(x)/csc(x),t),(lambda x:c(-x)*t(-x),lambda x:-s(x)),(lambda x:csc(x)-csc(x)*c(x)**2,s),
(lambda x:(1+t(x)**2)/t(x)**2,lambda x:csc(x)**2),(lambda x:csc(x)-s(x),lambda x:c(x)*cot(x)),(lambda x:(s(x)+c(x))**2,lambda x:1+2*s(x)*c(x)),(lambda x:s(x)/(1+c(x)),lambda x:(1-c(x))/s(x)),(lambda x:c(x)**2-s(x)**2,lambda x:1-2*s(x)**2),
(lambda x:s(pi/2-x),c),(lambda x:t(pi/2-x),cot)]
assert all(same(f,g) for f,g in I)
# all solutions on [0,2pi): every solution here is a multiple of pi/12, and a fine scan finds no others
def sol(f,ans):
    S=range(24)
    g=[k/12 for k in S if abs(f(k*pi/12))<1e-9]; assert [round(a,6) for a in ans]==[round(a,6) for a in g],(g,ans)
    for i in range(1,20000):
        x=2*pi*i/20000
        if min(abs(x-a*pi) for a in ans+[2])>.01: assert abs(f(x))>1e-6
sol(lambda x:2*s(x)**2+3*c(x)-3,[0,1/3,5/3]); sol(lambda x:c(x)**2-1-s(x),[0,1,1.5]); sol(lambda x:1/c(x)**2-2*t(x),[1/4,5/4]); sol(lambda x:s(x)+1-c(x),[0,1.5])
sol(lambda x:s(x)**2-1+c(x),[0,.5,1.5]); sol(lambda x:2*c(x)**2+s(x)-1,[.5,7/6,11/6]); sol(lambda x:s(x)-c(x),[1/4,5/4])
sol(lambda x:t(x)**2-1/c(x)-1,[1/3,1,5/3]); sol(lambda x:c(x)+1-s(x),[.5,1])
# added examples
import sympy as sp; _x=sp.Symbol('x'); _I=sp.Interval.Ropen(0,2*sp.pi)
assert sp.sin(sp.pi/4)+sp.cos(sp.pi/4)==sp.sqrt(2) and sp.simplify((1+sp.tan(_x)**2)*sp.cos(_x)**2)==1 and sp.solveset(sp.cos(_x)**2-sp.sin(_x)**2-1,_x,_I)=={0,sp.pi}
