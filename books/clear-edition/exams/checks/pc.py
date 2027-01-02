# Shared helpers for the Precalculus answer checks.
from sympy import *
import math
x,y,t,n,k,h,a,b,c=symbols('x y t n k h a b c',real=True);R=Rational;oo=oo
ln=log
def eq(p,q):assert simplify(nsimplify(p)-nsimplify(q))==0,(p,q)
def near(p,q,e=6e-4):assert abs(float(p)-float(q))<=e,(float(p),q)
def roc(f,p,q):f=sympify(f);v=list(f.free_symbols)[0] if f.free_symbols else x;return simplify((f.subs(v,q)-f.subs(v,p))/(q-p))
def L(f,p,d='+-'):return limit(sympify(f),x,p,d)
def end(f,s=1):return limit(sympify(f),x,s*oo)
def S(f,dom=S.Reals,v=x):return solveset(f,v,dom)
def diffs(v):return [q-p for p,q in zip(v,v[1:])]
def rats(v):return [R(q)/R(p) for p,q in zip(v,v[1:])]
def bis(f,p,q):
    assert f(p)*f(q)<=0
    for _ in range(80):
        m=(p+q)/2
        if f(p)*f(m)<=0:q=m
        else:p=m
    return (p+q)/2
def fsol(f,p,q,N=20011):  # all sign-change roots of a numeric function
    P=[p+(q-p)*i/N for i in range(N+1)];o=[]
    for u,v in zip(P,P[1:]):
        try:
            fu,fv=f(u),f(v)
        except (ValueError,ZeroDivisionError,OverflowError):continue
        if fu==0:o.append(u)
        elif fu*fv<0 and abs(fu-fv)<1e3:o.append(bis(f,u,v))
    return o
def close(A,B,e=6e-4):
    A=sorted(map(float,A));B=sorted(map(float,B));assert len(A)==len(B) and all(abs(p-q)<=e for p,q in zip(A,B)),(A,B)
def trig(f,p,q):return fsol(lambda v:float(f(v)),p+1e-9,q-1e-9)
def poly(*c):return Poly(c,x).as_expr()
def fit(pts,N):  # polynomial of degree N through the points
    cs=symbols('q0:%d'%(N+1));f=sum(ci*x**i for i,ci in enumerate(cs));s=solve([f.subs(x,p)-q for p,q in pts],cs,dict=True)[0];return expand(f.subs(s))
