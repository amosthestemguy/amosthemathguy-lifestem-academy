from sympy import *
x,k=symbols('x k')
def T(f):
    p=Poly(expand(f),x); d,c=p.degree(),p.LC(); return d,c,('U' if c*(-1)**d>0 else 'D')+('U' if c>0 else 'D')
# degree, leading coefficient, left end + right end. Examples:
for f,w in [(5-3*x**2+7*x**4-x,(4,7)),(2*x-x**3+2,(3,-1)),((x-1)**2*(2*x+3)*(x**2+4),(5,2)),((2*x-1)**2*(x+3)*(x-4)**3,(6,4)),(-3*x**5+2*x**2-1,(5,-3,'UD')),(x**4-9*x**3+1,(4,1,'UU')),(-x**6+4*x,(6,-1,'DD')),(4*x**3-7*x**2-2,(3,4,'DU')),
# practice:
 (5*x**4-x,(4,)),(8+x-6*x**3,(3,-6)),((3*x+1)*(x-2)**4,(5,3)),(-2*x*(x+5)**2*(3*x-1),(4,-6)),(x**2-6,(2,1,'UU')),(-x**3+8*x,(3,-1,'UD')),(-x**4+x,(4,-1,'DD')),(7*x**5-x**4+3,(5,7,'DU')),(-2*x**3+5*x-1,(3,-2,'UD'))]: assert T(f)[:len(w)]==w,f
s=lambda f,a,b:solve(f.subs(x,a)-b,k)[0]
assert [s(k*x**3,2,24),s(k*x**2,-3,18),s(k*sqrt(x),16,20),s(k*x**4,2,-48),s(k*cbrt(x),27,12)]==[3,2,5,-3,4] and 5-1==4
# By definition: 3x^4 both; sqrt x power; 2^x neither; x^3-x polynomial; -2x^5 both; 4/x^2=4x^-2 power; x^2+5x polynomial; 3^x+1 neither.
polyq=lambda f:f.is_polynomial(x)
assert [polyq(f) for f in (3*x**4,sqrt(x),2**x,x**3-x,-2*x**5,4/x**2,x**2+5*x,3**x+1)]==[1,0,0,1,1,0,1,0]
# added examples
assert T(6*x+5-2*x**3)[:2]==(3,-2) and s(k/x**2,3,2)==18 and not polyq(5/x**3)
