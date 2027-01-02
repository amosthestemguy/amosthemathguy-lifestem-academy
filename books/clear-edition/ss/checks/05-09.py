from _c567 import *
from itertools import combinations
def V(cons): # cons: list of (p,q,r) meaning p*x+q*y<=r
    o=set()
    for u,v in combinations(cons,2):
        d=u[0]*v[1]-u[1]*v[0]
        if d==0: continue
        pt=(Rational(u[2]*v[1]-u[1]*v[2],d),Rational(u[0]*v[2]-u[2]*v[0],d))
        if all(c_[0]*pt[0]+c_[1]*pt[1]<=c_[2] for c_ in cons): o.add(pt)
    return o
A=[(-1,0,0),(0,-1,0)]
def best(p,q,cons,fn=max): vs=V(cons); z=fn(p*u+q*v for u,v in vs); return z,[w for w in vs if p*w[0]+q*w[1]==z]
E(1,r'x\ge5',r'x+y\le30',r'y\le2x');E(2,r'x+y\le100',r'y\ge20',r'x\ge2y');E(3,r'2x+5y\le100')
E(4,(lambda s:(s[x],s[y]))(solve([2*x+3*y-24,x+y-9],[x,y])))
R=A+[(1,1,6),(1,0,4)];assert V(R)=={(0,0),(4,0),(4,2),(0,6)};E(5,*V(R));z,w=best(3,2,R);E(6,z,*w);z,w=best(1,3,R);E(7,z,*w);z=min((4*u+v,(u,v)) for u,v in [(1,5),(2,2),(6,1)]);E(8,*z)
T9=A+[(2,3,24),(1,1,9)];z,w=best(500,800,T9);assert w==[(0,8)];E(9,z,*V(T9));B=[(-2,-1,-12),(1,1,8),(1,0,5)]+A;z,w=best(40,25,B,min);assert w==[(5,2)] and V(B)=={(4,4),(5,2),(5,3)};E(10,z,*w)
Fm=A+[(1,1,10),(2,1,14)];z,w=best(60,40,Fm);assert w==[(4,6)];E(11,z,*w);Z=A+[(5,3,48),(1,1,12)];z,w=best(5,4,Z);assert w==[(6,6)];E(12,z,z*1000,*w)
z,w=best(5,2,A+[(3,1,15),(1,1,9)]);assert w==[(3,6)];W(z,z*100000,*w)
P(1,r'x\le12');P(2,r'x+y\ge40');P(3,r'y\ge3x');P(4,r'2x+5y\le40');P(5,2*3+5*4);s=solve([x+y-7,x+3*y-15],[x,y]);P(6,(s[x],s[y]));P7=A+[(1,1,5)];P(7,*V(P7))
def B_(i,p,q,cons,fn=max): z,w=best(p,q,cons,fn);assert len(w)==1;P(i,z,*w)
B_(8,1,3,P7);P9=A+[(1,1,8),(1,0,5)];P(9,*V(P9));assert len(V(P9))==4;B_(10,5,4,P9);P(11,*min((u+5*v,(u,v)) for u,v in[(2,6),(3,1),(7,2)]));B_(12,2,3,A+[(1,2,10),(1,1,7)]);B_(13,3,2,A+[(-1,-1,-4),(1,1,6)],min)
P(14,r'2x+3y\le12',r'x+y\le5',max(j for i in range(6) for j in range(6) if 2*i+3*j<=12 and i+j<=5));P(15,best(4,1,A+[(1,1,6),(1,0,3)])[0]);z,w=best(3000,5000,A+[(2,4,40),(1,1,14)]);assert w==[(8,6)];P(16,z,8,6)
done()
