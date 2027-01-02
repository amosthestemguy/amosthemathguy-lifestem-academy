from sympy import *
x,a=symbols('x a'); i=I; R=Rational
def P(c0,cn): return {R(p,q) for p in divisors(c0) for q in divisors(cn)}
S=lambda f:{simplify(s):m for s,m in roots(Poly(expand(f),x)).items()}; K=lambda *z:{s:1 for s in z}
assert P(6,2)=={1,2,3,6,R(1,2),R(3,2)} and P(4,1)=={1,2,4} and P(5,3)=={1,5,R(1,3),R(5,3)} and P(3,2)=={1,3,R(1,2),R(3,2)}
for f,z in [(x**3-4*x**2+x+6,K(-1,2,3)),(2*x**3-3*x**2-11*x+6,K(3,R(1,2),-2)),(x**3-3*x**2+4*x-2,K(1,1+i,1-i)),(x**4-5*x**2+4,K(1,-1,2,-2)),(x**4-16,K(2,-2,2*i,-2*i)),(x**3-7*x**2+16*x-10,K(3+i,3-i,1)),(x**3-5*x**2+4*x-20,K(2*i,-2*i,5)),(x**3-4*x**2+6*x-4,K(1-i,1+i,2)),
# practice
 (x**2-x-6,K(3,-2)),(x**3-x**2-4*x+4,K(1,2,-2)),(2*x**3+x**2-13*x+6,K(2,R(1,2),-3)),(x**3-7*x-6,K(-1,-2,3)),(x**3-x**2+x-1,K(1,i,-i)),(x**4-10*x**2+9,K(1,-1,3,-3)),(x**4-81,K(3,-3,3*i,-3*i)),(x**3-x**2-7*x+15,K(2-i,2+i,-3))]: assert S(f)==z,f
def B(zs,y0): # monic product from the zeros, scaled so that f(0)=y0
    m=expand(prod([x-z for z in zs])); return expand(m*(y0/m.subs(x,0)) if y0 else m)
assert B([2,i,-i],-4)==expand(2*(x-2)*(x**2+1))==2*x**3-4*x**2+2*x-4 and B([1,3*i,-3*i],0)==expand((x-1)*(x**2+9)) and B([-1,-1,2*i,-2*i],8)==expand(2*(x+1)**2*(x**2+4))
assert B([4,2*i,-2*i],0)==expand((x-4)*(x**2+4)) and B([-1,1+i,1-i],6)==expand(3*(x+1)*(x**2-2*x+2))
assert sum(S((x-5)**3*(x**2+1)).values())==5 and conjugate(2+i)==2-i  # practice 3: f(3)=0 gives x-3
# added examples
import sympy as sp; X=sp.Symbol('x'); g=2*X**3-X+6
assert 6%5 and g.subs(X,5)!=0 and set(sp.solve(X**4+5*X**2-36))=={2,-2,3*sp.I,-3*sp.I} and sp.expand((X-3+2*sp.I)*(X-3-2*sp.I))==X**2-6*X+13
