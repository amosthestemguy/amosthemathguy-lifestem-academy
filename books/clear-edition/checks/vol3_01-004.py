from sympy import *
x,a=symbols('x a'); Z=lambda f:roots(Poly(expand(f),x)); e=lambda f,c:f.subs(x,c)
LC=lambda f:(Poly(expand(f),x).degree(),Poly(expand(f),x).LC())
# examples (zero: multiplicity; odd crosses, even touches)
assert Z(x**2*(x-3)**3*(x+2))=={0:2,3:3,-2:1} and Z((x+3)**2*(x-1)**3)=={-3:2,1:3} and Z(x**3-6*x**2+9*x)=={0:1,3:2}
f=x**3-x**2-6*x; assert Z(f)=={-2:1,0:1,3:1} and [e(f,c) for c in(0,-1,2)]==[0,4,-8]
f=(x+1)*(x-2)**2; assert Z(f)=={-1:1,2:2} and e(f,0)==4 and LC(f)==(3,1)
f=-(x+2)*(x-1)**2; assert Z(f)=={-2:1,1:2} and e(f,0)==-2 and LC(f)==(3,-1)
f=x**4-4*x**2; assert Z(f)=={-2:1,0:2,2:1} and e(f,0)==0
assert Z(2*x*(x+3)*(x-2))=={-3:1,0:1,2:1} and Z(x**2*(x+2)*(x-3))=={-2:1,3:1,0:2} and solve(e(a*(x+1)*(x-2)**2,0)-8,a)==[2]
f=x**3-4*x+1; assert (e(f,1),e(f,2))==(-2,1)
f=x**3-2*x-5; assert (e(f,2),e(f,3))==(-1,16)
f=x**5+2*x-1; assert (e(f,0),e(f,1))==(-1,2)
# practice
assert Z(x*(x-4))=={0:1,4:1} and Z((x-2)**3*(x+1))[2]==3 and Z((x-5)**2*(x+4))=={5:2,-4:1} and Z(x**3*(x-4)**2*(x+1))=={0:3,4:2,-1:1} and Z(x**4-2*x**3+x**2)=={0:2,1:2}
assert e((x-3)*(x+1)**2,0)==-3
f=(x-1)*(x+2)*(x-3); assert e(f,0)==6 and LC(f)==(3,1)
f=-x*(x-3)**2; assert Z(f)=={0:1,3:2} and LC(f)==(3,-1)
f=x**4-5*x**2+4; assert Z(f)=={1:1,-1:1,2:1,-2:1} and e(f,0)==4
assert Z((x+4)*(x-1)*(x-5))=={-4:1,1:1,5:1} and Z(-3*x*(x+2)**2)=={0:1,-2:2} and solve(e(a*(x+2)*(x-1)*(x-3),0)-12,a)==[2]
f=x**3+3*x-2; assert (e(f,0),e(f,1))==(-2,2)
f=x**3-x-4; assert (e(f,1),e(f,2))==(-4,2)
# 15: graph drawn from (x+2)(x-1)^2, y-intercept 2. 16: graph passes through (1,2):
assert e((x+2)*(x-1)**2,0)==2 and solve(e(a*x*(x+1)*(x-2),1)-2,a)==[-1]
# added examples
assert Z(x**4-9*x**2)=={0:2,3:1,-3:1} and Z((x+5)*(x-2))=={-5:1,2:1} and solve(e(a*(x+1)**2*(x-2),0)+4,a)==[2]
