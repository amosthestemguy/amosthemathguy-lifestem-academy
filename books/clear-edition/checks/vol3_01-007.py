from sympy import *
x=symbols('x'); R=Rational
def A(n,d):
    n,d=expand(n),expand(d); f=cancel(n/d); N,D=fraction(together(f)); bad=set(solve(d,x)); va={b for b in bad if D.subs(x,b)==0} if D.has(x) else set()
    holes={b:f.subs(x,b) for b in bad-va if b.is_real}; va={v for v in va if v.is_real}
    dn,dd=degree(n,x),degree(d,x); end=limit(f,x,oo) if dn<=dd else (div(n,d,x)[0] if dn==dd+1 else None)
    xi={r for r in solve(N,x) if r.is_real}; y0=f.subs(x,0) if 0 not in bad else None
    return holes,va,end,xi,y0
def C(n,d,h=0,v=0,e=0,xi=0,y=0,_=object()):
    r=A(n,d)
    for got,want in zip(r,(h,v,e,xi,y)):
        if want is not None: assert got==want,(n,d,got,want)
N=None; 
C(x**2-4,x**2-x-2,{2:R(4,3)},{-1},N,N,N); C(x**2-x-6,x**2-9,{3:R(5,6)},{-3},N,N,N); C((x-1)*(x+2),x-1,{1:3},set(),N,N,N); C(x+1,x**2-9,{},{3,-3},N,N,N)
C(S(2),x**2,N,N,0,N,N); C(3*x,x+1,N,N,3,N,N); C(4*x**3+1,2*x**3-x,N,N,2,N,N); C(2*x**2+3*x-1,x-1,N,N,2*x+5,N,N)
C(2*x-1,x+3,{},{-3},2,{R(1,2)},-R(1,3)); C(S(1),x-2,{},{2},0,set(),-R(1,2)); C(x**2+1,x-1,{},{1},x+1,set(),-1); C(x**2-1,x**2-x-6,{},{3,-2},1,{1,-1},R(1,6))
# practice 1-13
C(S(5),x+4,{},{-4},N,N,N); C(x**2-1,x**2-x-2,{-1:R(2,3)},{2},N,N,N); C(x-5,x**2-25,{5:R(1,10)},{-5},N,N,N); C(x+7,x**2-3*x,{},{0,3},N,N,N)
C(x-4,x**2+1,N,N,0,N,N); C(3*x**2-2,x**2+4,N,N,3,N,N); C(5-6*x,2*x+1,N,N,-3,N,N); C(x**2+3*x+2,x-1,N,N,x+4,N,N); C(3*x**2-x+4,x+2,N,N,3*x-7,N,N)
C(x-4,x+1,N,N,N,{4},-4); C(x**2-9,x+2,N,N,N,{3,-3},-R(9,2)); C(x+2,x-1,{},{1},1,{-2},-2); C(S(4),x**2-4,{},{2,-2},0,set(),-1)
C(3*x**2,x**2-4,N,{2,-2},3,N,N); C(2*x*(x-1),(x-1)*(x+4),{1:R(2,5)},{-4},2,N,N)
# added examples
C(x-2,x**2-4,h={2:R(1,4)},v={-2},y=R(1,2),xi=set()); assert degree(x**4)-degree(x**2+1)==2
C(2*x**2,(x+1)*(x-4),v={-1,4},e=2,h=None,xi=None,y=None)
