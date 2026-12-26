from sympy import *
x=symbols('x',real=True); R=Rational
def s(logs,rhs,b):  # sum of sign*log_b(arg)=rhs; solve arguments, keep those with every arg > 0
  P=prod([a**k for k,a in logs]); cand=solve(Eq(P,S(b)**rhs),x)
  return [c for c in cand if all(a.subs(x,c)>0 for k,a in logs)]
T=[([(1,x-5)],3,2,13),([(1,x-1)],2,3,10),([(1,3*x+1)],2,10,33),([(1,2*x),(-1,x+7)],0,5,7),([(1,3*x-4),(-1,x+10)],0,2,7),([(1,x),(1,x-2)],3,2,4),([(1,x-1),(1,x-4)],1,10,6),([(1,x+6),(-1,x)],2,3,R(3,4)),([(1,x+5),(1,x+2)],2,2,-1),
([(1,x)],6,2,64),([(1,x)],-1,5,R(1,5)),([(1,x)],R(1,2),4,2),([(1,x+1)],4,3,80),([(1,2*x)],3,10,500),([(1,x-3)],0,2,4),([(2,x)],4,5,25),([(1,4*x),(-1,x+9)],0,7,3),([(1,x),(1,x-3)],1,10,5),([(1,x),(1,x+5)],2,6,4),([(1,x+3),(-1,x)],2,2,1),([(1,x+15),(-1,x)],2,4,1),([(1,x+4),(1,x+6)],1,3,-3)]
for l,r,b,a in T: assert s(l,r,b)==[a],(l,s(l,r,b))
assert s([(1,x-2),(-1,3*x-4)],0,10)==[] and s([(1,x-5),(-1,2*x-7)],0,10)==[]
c=lambda v,a,d:abs(float(v)-a)<=.5*10**-d+1e-12
assert c(E**4,54.598,3) and c(E**R(5,2)-1,11.18,2) and c(E**R(5,2),12.18,2) and c(E**2,7.389,3) and c((log(1000)-3)/.2,19.54,2)
# added examples
assert s([(2,x)],4,3)==[9] and s([(1,x+9),(-1,x)],1,10)==[1] and s([(1,x),(1,x+2)],3,2)==[2]
assert set(solve(x**2-3*x-10))=={5,-2} and all(3*v+10>0 for v in(5,-2))
