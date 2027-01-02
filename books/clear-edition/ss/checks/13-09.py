from sympy import *
x=symbols('x',positive=True);R=Rational;D=lambda f:diff(f,x)
for f,d in[((3*x+1)**5,15*(3*x+1)**4),((x**2-4)**3,6*x*(x**2-4)**2),(sqrt(4*x+9),2/sqrt(4*x+9)),(x**2*(x+5)**3,5*x*(x+5)**2*(x+2)),((2*x-1)*(x**2+3),6*x**2-2*x+6),(x/(x+2),2/(x+2)**2),((x**2+1)/(2*x-3),(2*x**2-6*x-2)/(2*x-3)**2),(sin(x),cos(x)),(cos(x),-sin(x)),(sin(3*x)+4*cos(x),3*cos(3*x)-4*sin(x)),(x*cos(x),cos(x)-x*sin(x)),(3*sin(2*x)+cos(x),6*cos(2*x)-sin(x)),((2*x+1)*sin(x),(2*x+1)*cos(x)+2*sin(x)),
((x+4)**6,6*(x+4)**5),((5*x-2)**3,15*(5*x-2)**2),((x**2+1)**4,8*x*(x**2+1)**3),(sqrt(2*x+1),1/sqrt(2*x+1)),(1/(3*x+2),-3/(3*x+2)**2),(x*(x+1)**4,(x+1)**3*(5*x+1)),((x**2+2)*(3*x-1),9*x**2-2*x+6),((x+1)/(x-1),-2/(x-1)**2),(x**2/(x+3),(x**2+6*x)/(x+3)**2),(5*sin(x)-2*cos(x),5*cos(x)+2*sin(x)),(cos(4*x),-4*sin(4*x)),(x**2*sin(x),x**2*cos(x)+2*x*sin(x)),(4*sin(x),4*cos(x)),(-cos(5*x)/5,sin(5*x)),(sin(x)**2,2*sin(x)*cos(x)),(sin(x)/x,(x*cos(x)-sin(x))/x**2)]:assert simplify(D(f)-d)==0,(f,d)
assert D(sqrt(4*x+9)).subs(x,4)==R(2,5) and integrate(sin(x),(x,0,pi))==2 and D((2*x+1)*sin(x)).subs(x,0)==1 and integrate(cos(x),(x,0,pi/2))==1 and D((2*x-3)**4).subs(x,2)==8
h=D(3+2*sin(pi*x/6)).subs(x,0);assert h==pi/3 and round(float(h),2)==1.05
print('ok')
