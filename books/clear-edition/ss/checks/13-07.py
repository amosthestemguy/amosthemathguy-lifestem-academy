from sympy import *
x,k,c=symbols('x k c')
for f,F in[(2*x,x**2),(x**4,x**5/5),(6*x**2,2*x**3),(5+0*x,5*x),(4*x**3-6*x+7,x**4-3*x**2+7*x),((x+2)*(x-3),x**3/3-x**2/2-6*x),(8/x**2,-8/x),((x**3+4*x**2)/x,x**3/3+2*x**2),(x/2,x**2/4),
(x**3,x**4/4),(8*x,4*x**2),(-3+0*x,-3*x),(10*x**4,2*x**5),(3*x**2+2*x,x**3+x**2),(x**2-5*x+1,x**3/3-5*x**2/2+x),((x-1)*(x+1),x**3/3-x),((x+3)**2,x**3/3+3*x**2+9*x),(6/x**3,-3/x**2),((2*x**4-6*x**2)/x**2,2*x**3/3-6*x),(3*x**2-2,x**3-2*x)]:assert simplify(diff(F,x)-f)==0,(f,F)
def cur(d,a,b):F=integrate(d,x);return expand(F-F.subs(x,a)+b)
assert cur(2*x+3,1,6)==x**2+3*x+2 and cur(3*x**2-4*x,2,5).subs(x,3)==14 and cur(6*x**2+4*x,0,0).subs(x,2)==24 and cur(2*x-6,3,-4)==x**2-6*x+5 and cur(x/2,0,0).subs(x,10)==25
assert cur(4*x,1,3)==2*x**2+1 and cur(6*x-5,2,0)==3*x**2-5*x-2 and cur(3*x**2+1,0,4).subs(x,2)==14 and cur(8*x+3,0,0).subs(x,3)==45 and cur(6*x,0,5).subs(x,2)==17 and solve(2*k-8)==[4] and cur(4*x-8,2,1)==2*x**2-8*x+9
print('ok')
