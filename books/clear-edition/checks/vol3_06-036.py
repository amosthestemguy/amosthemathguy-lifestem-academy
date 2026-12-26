from sympy import *
t=symbols('t',real=True)
at=lambda x,y,v:(sympify(x).subs(t,v),sympify(y).subs(t,v))
assert at(t+1,2*t,2)==(3,4) and at(t**2-1,4-t,-3)==(8,7) and at(2*cos(t),2*sin(t),0)==(2,0) and at(2*cos(t),2*sin(t),pi/2)==(0,2) and at(t-4,3*t+1,2)==(-2,7) and at(5*cos(t),5*sin(t),pi)==(-5,0)
def on(x,y,F): assert simplify(F(x,y))==0,(x,y)
on(t+1,3*t,lambda x,y:3*x-3-y);on(2*t,t**2,lambda x,y:x**2/4-y);on(2*t-1,t**2+3,lambda x,y:(x+1)**2/4+3-y);on(t**2,t**2-3,lambda x,y:x-3-y)
p=symbols('p',nonnegative=True);on(sqrt(p),p-4,lambda x,y:x**2-4-y);on(sqrt(p),2*p+1,lambda x,y:2*x**2+1-y)
E=lambda h,k,a,b:lambda x,y:(x-h)**2/a+(y-k)**2/b-1
on(3*cos(t),2*sin(t),E(0,0,9,4));on(3*cos(t),3*sin(t),E(0,0,9,9));on(4*cos(t),3*sin(t),E(0,0,16,9));on(2+5*cos(t),-1+5*sin(t),E(2,-1,25,25));on(sec(t),tan(t),lambda x,y:x**2-y**2-1)
on(t,3*t,lambda x,y:3*x-y);on(t+1,t,lambda x,y:x-1-y);on(t-2,5*t,lambda x,y:5*x+10-y);on(3*t,t**2,lambda x,y:x**2/9-y);on(t+4,t**2-1,lambda x,y:(x-4)**2-1-y);on(t**2,t**2+5,lambda x,y:x+5-y);on(exp(t),exp(2*t),lambda x,y:x**2-y)
on(6*cos(t),6*sin(t),lambda x,y:x**2+y**2-36);on(5*cos(t),2*sin(t),E(0,0,25,4));on(1+3*cos(t),4+3*sin(t),E(1,4,9,9));on(2*sec(t),3*tan(t),lambda x,y:x**2/4-y**2/9-1)
rg=lambda f,D=S.Reals:calculus.util.function_range(f,t,D)
assert rg(1+3*cos(t))==Interval(-2,4) and rg(5*cos(t))==Interval(-5,5) and rg(t**2)==Interval(0,oo) and rg(exp(t))==Interval.open(0,oo) and rg(6*cos(t))==Interval(-6,6)   # 2 sec t: |x|>=2
# added examples
assert (2*3+1,3**2)==(7,9) and 20*4-5*16==0 and 10*4==40 and ((-2)**2+1,3*-2)==(5,-6)
