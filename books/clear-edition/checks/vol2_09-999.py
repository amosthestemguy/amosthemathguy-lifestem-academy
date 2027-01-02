from sympy import *
import math
x=symbols('x');p=symbols('p',positive=True)
r=sorted(float(s) for s in solve(-16*x**2+48*x+5)); assert [round(t,2) for t in r]==[-0.10,3.10]
R=expand((8+x)*(60-5*x)); m=solve(diff(R))[0]; assert (8+m,60-5*m,R.subs(x,m))==(10,50,500)
assert round(9.8/math.pi**2,2)==.99 and abs(2*math.pi*math.sqrt(9.8/math.pi**2/9.8)-2)<1e-12
assert solve(2*sqrt(5*p)-60,p)==[180]
assert [n for n in range(200) if sqrt(n)+6==n]==[9]
assert sqrt(50)==5*sqrt(2) and round(50**.5,1)==7.1
assert [n for n in range(-100,100,2) if n*(n+2)==168]==[-14,12]
assert {(w,60-2*w) for w in solve(x*(60-2*x)-400)}=={(10,40),(20,20)}
assert solve(1/p+1/(p+12)-Rational(1,8),p)==[12]
assert {30+s for s in solve((30+x)*(50-x)-1584)}=={36,44}
assert solve(36/(15-p)+36/(15+p)-5,p)==[3]
assert solve(2000*(1+p)**2-2420,p)==[Rational(1,10)]
h=-16*x**2+80*x; assert h.subs(x,Rational(5,2))==100 and set(solve(h))=={0,5}
