from sympy import symbols,solve,sqrt,simplify,Matrix
x=symbols('x'); y=symbols('y')
d=lambda A,B,C,p:simplify(abs(A*p[0]+B*p[1]+C)/sqrt(A*A+B*B))
s=lambda e,v:solve(e-v,x)[0]
assert s(2*x,180)==90 and 90-34==56 and s(5*x+5,90)==17 and (3*17-1,2*17+6)==(50,40) and s(4*x+10,90)==20
r=solve([y-x-1,y+x-3],[x,y]); assert (r[x],r[y])==(1,2) and sqrt(9+9)==3*sqrt(2)==d(1,1,-3,(4,5))
assert d(1,-1,0,(6,2))==2*sqrt(2) and d(3,4,-20,(0,0))==4 and simplify(d(2,-1,-4,(0,1))-sqrt(5))==0
assert 90-27==63 and s(3*x+15,90)==25 and s(6*x-12,90)==17 and s(5*x+5,90)==17 and abs(3+1)==4
assert d(1,-1,0,(5,1))==2*sqrt(2) and d(6,8,-30,(0,0))==3 and d(5,-12,-13,(2,3))==3 and d(1,-1,-1,(1,6))==3*sqrt(2) and simplify(d(3,-1,-3,(0,7))-sqrt(10))==0
# By hand: proofs Ex 10-12, Pr 1, 6, 13, 14.
# added examples
from math import isclose as _i
assert abs(-3-4)==7 and abs(3-8-10)/5==3 and _i(abs(2+4-10)/2**.5,2*2**.5) and round(8**.5,2)==2.83
