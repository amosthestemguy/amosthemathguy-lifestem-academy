from sympy import *
x=symbols('x',positive=True);R=Rational;D=lambda f:diff(f,x);z=symbols('z',real=True)
for f,d in[(exp(3*x)+log(2*x+5),3*exp(3*x)+2/(2*x+5)),(x**2*exp(x),x*exp(x)*(x+2)),((2*x-3)**5/10,(2*x-3)**4),((x**2+1)**4/4,2*x*(x**2+1)**3),((1-x**2)**4,-8*x*(1-x**2)**3),(exp(-2*x),-2*exp(-2*x)),(log(3*x+1),3/(3*x+1)),(x*log(x),1+log(x)),((3*x-2)**6/18,(3*x-2)**5),((x**3-1)**5/5,3*x**2*(x**3-1)**4)]:assert simplify(D(f)-d)==0,f
assert set(solve(diff(z**2*exp(z),z),z))=={0,-2}
V=lambda y,a,b:pi*integrate(y**2,(x,a,b))
assert V(x**2,0,2)==32*pi/5 and V(x/2,0,6)==18*pi and V(x**2+1,0,1)==28*pi/15 and V(2*x/3,0,6)==32*pi
i=integrate(exp(2*x),(x,0,1));assert simplify(i-(E**2-1)/2)==0 and round(float(i),2)==3.19 and round(float(log(2)),4)==.6931 and round(float(log(2)/.2),1)==3.5
v=3*x**2-4*x;assert D(v).subs(x,2)==8 and integrate(v,(x,0,3))==9 and (25*x-5*x**2).subs(x,R(5,2))==R(125,4)
assert round(float(log(4)),2)==1.39 and round(float(log(3)),2)==1.10 and round(float(log(2)/.03))==23 and 15-20==-5
s=2*x**3-3*x**2+4;assert D(s).subs(x,2)==12 and D(D(s)).subs(x,2)==18
print('ok')
