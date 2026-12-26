from math import log,isclose as i
from sympy import symbols,solve,Rational as R
L=lambda b,x:log(x)/log(b); x=symbols('x',real=True)
eq=lambda a,b:all(i(p,q,abs_tol=1e-9) for p,q in zip(a,b))
assert eq([L(2,t) for t in(.25,.5,1,2,4,8)],[-2,-1,0,1,2,3]) and eq([L(.5,t) for t in(.5,1,2,4,8)],[1,0,-1,-2,-3]) and eq([2**t for t in(-1,0,1,2)],[.5,1,2,4])
for arg,edge in((x-4,4),(x+3,-3),(5-x,5),(x-4,4),(x+7,-7),(8-2*x,4)): assert solve(arg)==[edge]
assert (5-x).subs(x,4)>0 and (8-2*x).subs(x,3)>0
one=lambda a:solve(a-1)[0]
assert one(x+2)==-1 and round(log(2),3)==.693 and one(2*x-6)==R(7,2) and one(x-5)==6 and one(3*x+4)==-1
assert 2**3==8 and 3**2==9 and i(L(3,9),2) and i(L(4,64),3) and i(L(2,8),3) and 2**10==1024 and 2**5==32
assert eq([L(3,t) for t in(1/3,1,3,9)],[-1,0,1,2])
# added examples
assert 3**4==81 and i(L(3,81),4) and solve(x+6)==[-6] and i(L(3,9),2) and eq([L(2,t-1) for t in(1.5,2,3,5,9)],[-1,0,1,2,3])
