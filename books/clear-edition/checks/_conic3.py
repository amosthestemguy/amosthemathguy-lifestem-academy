from sympy import *
x,y=symbols('x y');R=Rational
def conic(e):
    "type, centre, a^2, b^2, c^2, direction ('x' or 'y') from any equation with no xy term"
    p=Poly(expand(e),x,y);q=lambda m:p.coeff_monomial(m)
    A,C,D,E,F=q(x**2),q(y**2),q(x),q(y),q(1);h,k=-D/(2*A),-E/(2*C);N=A*h*h+C*k*k-F
    X,Y=N/A,N/C                            # (x-h)^2/X+(y-k)^2/Y=1
    if X>0 and Y>0: a2,b2=max(X,Y),min(X,Y);return 'E',(h,k),a2,b2,a2-b2,'x' if X>Y else 'y'
    if X*Y<0: a2,b2=max(X,Y),-min(X,Y);return 'H',(h,k),a2,b2,a2+b2,'x' if X>0 else 'y'
def para(e):
    "vertex, p, direction"
    p=Poly(expand(e),x,y);q=lambda m:p.coeff_monomial(m)
    if q(x**2)!=0: A,D,E,F=q(x**2),q(x),q(y),q(1);h=-D/(2*A);return (h,(A*h*h-F)/E),-E/(4*A),'y'
    A,D,E,F=q(y**2),q(y),q(x),q(1);k=-D/(2*A);return ((A*k*k-F)/E,k),-E/(4*A),'x'
def same(e,f): r=simplify(expand(e)/expand(f));assert r.is_number and r!=0,(e,f)
