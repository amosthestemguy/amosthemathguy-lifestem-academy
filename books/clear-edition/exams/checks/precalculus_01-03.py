# Answers of exams/precalculus/01-03.tex, computed from the problems. Idea answers (words, pictures, reading) were solved again by hand.
from pc import *
F=dict(zip(range(-1,5),[4,2,0,3,1,-1]));G=dict(zip(range(-1,5),[3,1,4,0,-1,2]));inv=lambda d,v:[p for p in d if d[p]==v]
assert F[2]==3 and inv(F,2)==[0] and F[1]+G[1]==4 and F[4]*G[4]==-2 and F[G[2]]==2 and G[F[2]]==-1 and inv(F,3)==[2] and inv(G,0)==[2] and inv(F,0)==[1] and [p for p in F if F[p]>G[p]]==[-1,0,2,3]
def zeros(P):
    o=set()
    for (p,q),(r,s) in zip(P,P[1:]):
        if q*s<=0 and q!=s:o.add(R(p)+R(-q)*(r-p)/(s-q))
    return sorted(o)
assert zeros([(-3,2),(-2,3),(0,-3),(1,0),(2,1),(4,0),(5,-2)])==[-1,1,4];assert solve(4-x**2-(2-x))==[-1,2]
f=x**4-3*x**2;eq(f.subs(x,-x),f);f=x**3+2*x;eq(f.subs(x,-x),-f);eq(5-2,3)
P=dict(enumerate([3,0,4,1,2]));Q=dict(enumerate([2,4,1,0,-3]));assert (P[2],Q[4])==(4,-3) and inv(P,1)==[3] and P[4]-Q[4]==5 and P[2]*Q[2]==4 and P[Q[0]]==4 and Q[P[0]]==0 and inv(P,2)==[4] and inv(Q,0)==[3] and [p for p in P if Q[p]>P[p]]==[1]
f=x**5-x;eq(f.subs(x,-x),-f);assert zeros([(-3,-2),(-1,2),(1,-2),(3,2),(4,1)])==[-2,0,2]
odd=lambda f:simplify(f.subs(x,-x)+f)==0;assert [odd(f) for f in(x**3-4*x,x**3-4,x**2-4*x,Abs(x))]==[1,0,0,0]
