from sympy import *
x,h=symbols('x h');R=Rational;D=lambda f,n=1:diff(f,x,n);at=lambda f,v:f.subs(x,v)
assert limit((x**2-16)/(x-4),x,4)==8 and D(4*x**3-x+6)==12*x**2-1 and D(5/x)==-5/x**2 and at(D(x**2-7*x+2),5)==3 and -1/at(D(2*x**2),1)==-R(1,4) and at(D(x**3-2*x),3)==25
assert solve(D(8*x-2*x**2))==[2] and at(8*x-2*x**2,2)==8 and 9*9==81 and D(2*x**3+4*x)==6*x**2+4 and integrate(2*x+3,(x,1,2))==6 and integrate(x*(2-x),(x,0,2))==R(4,3) and expand(D((2*x+5)**3)-6*(2*x+5)**2)==0
y=x**2+4*x;assert limit(expand((at(y,x+h)-y)/h),h,0)==2*x+4 and at(y,1)==5 and at(D(y),1)==6 and at(6*x-1,1)==5 and 1+6*5==31 and solve(D(y))==[-2] and at(y,-2)==-4
s=x**3-9*x**2+15*x;assert at(D(s),2)==-9 and at(D(s,2),2)==-6 and solve(D(s))==[1,5] and at(s,1)-at(s,5)==32
V=x*(24-2*x)*(9-2*x);assert expand(V)==4*x**3-66*x**2+216*x and solve(D(V))==[2,9] and at(D(V,2),2)<0 and at(V,2)==200
y=x**2-6*x+8;assert D(y)==2*x-6 and at(y,1)==3 and at(y,3)==-1 and solve(y)==[2,4] and integrate(y,(x,2,4))==-R(4,3)
print('ok')
