from sympy import *
x,k,a,b=symbols('x k a b');R=Rational
def sp(e):return {(s,e.subs(x,s)):('min' if diff(e,x,2).subs(x,s)>0 else 'max' if diff(e,x,2).subs(x,s)<0 else '?') for s in solve(diff(e,x),x)}
def rng(e,l,h):v=[e.subs(x,s) for s in [l,h]+[s for s in solve(diff(e,x)) if l<=s<=h]];return max(v),min(v)
T=[(x**2-4*x+1,{(2,-3):'min'}),(6*x-x**2,{(3,9):'max'}),(x**3-3*x+1,{(1,-1):'min',(-1,3):'max'}),(2*x**3-9*x**2+12*x,{(1,5):'max',(2,4):'min'}),(x**3,{(0,0):'?'}),(5+8*x-2*x**2,{(2,13):'max'}),(x**2-6*x+7,{(3,-2):'min'}),(-2*x**2+8*x+1,{(2,9):'max'}),(x**3-6*x**2+9*x-2,{(1,2):'max',(3,-2):'min'}),(4*x/5-x**2/50,{(20,8):'max'}),
(x**2-6*x+2,{(3,-7):'min'}),(x**2+2*x,{(-1,-1):'min'}),(8*x-x**2,{(4,16):'max'}),(3-12*x-3*x**2,{(-2,15):'max'}),(2*x**2-10*x+3,{(R(5,2),R(-19,2)):'min'}),(x**3-12*x+4,{(2,-12):'min',(-2,20):'max'}),(x**3-3*x**2,{(0,0):'max',(2,-4):'min'}),(2*x**3-3*x**2-12*x,{(2,-20):'min',(-1,7):'max'}),(x+4/x,{(2,4):'min',(-2,-4):'max'}),(x**2-10*x+30,{(5,5):'min'}),(7+4*x-x**2,{(2,11):'max'}),(-3*x**2+6*x,{(1,3):'max'}),(x**3-9*x**2+24*x-10,{(2,10):'max',(4,6):'min'}),(x**2-4*x+9,{(2,5):'min'})]
assert sp((x-3)*(x+5))=={(-1,-16):'min'} and solve(2*x**3-16,x)[0]==2 and diff(x**2+16/x,x).subs(x,2)==0 and diff(x**2+16/x,x,2).subs(x,2)==6 and (x**2+16/x).subs(x,2)==12
for e,w in T:assert sp(e)==w,(e,sp(e))
assert rng(x**3-12*x,0,5)==(65,-16) and rng(x**2-2*x,0,4)==(8,-1)
D=lambda e,v:diff(e,x).subs(x,v)
assert solve(D(x**2-k*x+7,3))==[6] and solve([D(a*x**2+b*x+1,2),4*a+2*b+1-9])=={a:-2,b:8} and D(x**3-6*x**2+9*x-2,2)<0<D(x**3-6*x**2+9*x-2,4) and (R(4,5)*40-R(1600,50))==0
assert solve(D(x**2+k*x-1,-4))==[8] and solve(D(x**3-a*x,3))==[27]
print('ok')
