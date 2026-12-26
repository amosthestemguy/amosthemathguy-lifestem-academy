# Name/classify by hand from the pictures: Ex 1-6, Pr 1-6. L-hexagon angle check: 5*90+270=720.
from sympy import *
x,n=symbols('x n'); D=lambda k:k*(k-3)//2
assert 5*90+270==(6-2)*180 and 2*(70+110)==360
def reg(p,q,k):
    v=solve(p-q,x)[0]; s=p.subs(x,v); assert s==q.subs(x,v)>0; return v,s,k*s
assert 6*6==36 and 72/8==9 and reg(3*x-4,2*x+7,5)==(11,29,145) and reg(2*x+5,4*x-7,1)[:2]==(6,17)
assert [D(k) for k in (5,10,8,6,12,3)]==[5,35,20,9,54,0]
N=lambda d:[r for r in solve(n*(n-3)/2-d,n) if r>0]
assert N(9)==[6] and N(35)==[10]
assert 10*7==70 and Rational('9.6')/6==Rational('1.6') and reg(5*x-2,3*x+8,3)==(5,23,69) and reg(4*x+1,6*x-9,6)==(5,21,126)
# added examples
from itertools import combinations as _C
_D=lambda n:[p for p in _C(range(n),2) if (p[1]-p[0])%n not in(1,n-1)]
assert 8*12.5==100 and len(_D(7))==14 and sum(0 in p for p in _D(15))==12
