from sympy import *
import math
S,C,T=[(lambda f:lambda a:f(a*pi/180))(f) for f in(sin,cos,tan)]
r3=sqrt(3);h=Rational(1,2)
assert [S(120),C(150),T(210),C(315),S(315),S(240)]==[r3/2,-r3/2,r3/3,sqrt(2)/2,-sqrt(2)/2,-r3/2]
assert (S(180),C(180),T(180))==(0,-1,0)
R=lambda x,n=4:round(float(x),n)
assert R(S(200))==-.342 and R(S(160))==.342 and R(S(20))==.342
def so(f,n=1):  # every solution from 0 to 360 by scanning for sign changes / touching
    out=[];N=360000;F=lambda t:f(math.radians(t));p=F(0)
    for i in range(1,N+1):
        t=i/1000;q=F(t)
        if abs(p)>1 or abs(q)>1e3:p=q;continue
        if p*q<0 and abs(p-q)<1:
            out.append(round(t-.0005,n))
        elif q==0:out.append(round(t,n))
        p=q
    return sorted(set(out))
s,c,t=math.sin,math.cos,math.tan
eq=lambda f,L:so(f)==L or (_ for _ in ()).throw(AssertionError((so(f),L)))
eq(lambda x:s(x)-3**.5/2,[60,120]);eq(lambda x:c(x)+.5,[120,240]);eq(lambda x:t(x)-1,[45,225]);eq(lambda x:2*c(x)+3**.5,[150,210]);eq(lambda x:4*s(x)**2-1,[30,150,210,330]);eq(lambda x:5*s(x)+3,[216.9,323.1])
assert 65+60*S(210)==35
# practice
assert [S(135),C(120),T(135),S(210),C(300),T(240),S(270),C(270)]==[sqrt(2)/2,-h,-1,-h,h,r3,-1,0]
assert [R(C(k)) for k in(40,220,320)]==[.766,-.766,.766] and S(200)<0<T(200)
assert -sqrt(1-Rational(5,13)**2)==-Rational(12,13)
eq(lambda x:c(x)-.5,[60,300]);eq(lambda x:t(x)+1,[135,315]);eq(lambda x:2*s(x)+1,[210,330]);eq(lambda x:s(x)-.7,[44.4,135.6]);eq(lambda x:2*c(x)**2-1,[45,135,225,315]);eq(lambda x:4*c(x)+1,[104.5,255.5])
assert -sqrt(17**2-64)/8==-Rational(15,8) and S(150)+C(240)-T(315)==1
print('ok')
