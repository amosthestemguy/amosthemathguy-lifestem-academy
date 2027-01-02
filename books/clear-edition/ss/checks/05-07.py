from _c567 import *
# Pictures: each tangent is checked with the derivative; both printed points must be on it.
def T_(e,x0,p,q):
    m=diff(e,x).subs(x,x0); L=e.subs(x,x0)+m*(x-x0); assert all(L.subs(x,u)==v for u,v in (p,q)) and lin(p,q)==m; return m
E(1,T_(x**2,2,(1,0),(3,8)));E(2,T_(x**2-4*x+3,3,(2,-2),(4,2)));E(3,T_(x**2,-1,(-2,3),(0,-1)));assert diff(x**2-4*x+3).subs(x,2)==0;E(4,0)
e=6*x-x**2;E(5,T_(e,2,(0,4),(4,12)),','.join(str(e.subs(x,i)) for i in range(7)));assert [Rational(12,i) for i in range(1,7)]==[12,6,4,3,Rational(12,5),2];E(6,T_(12/x,2,(0,12),(4,0)),'12,6,4,3,2.4,2')
E(7,T_(x**2,3,(2,3),(4,15)),line(6,9-18));E(8,T_(x**2,3,(2,3),(5,21)));E(9,Rational(9-1,2));E(10,lin((0,90),(10,50)));E(11,'maximum');e=2+3*x-x**2;E(12,T_(e,1,(-1,2),(3,6)),','.join(str(e.subs(x,i)) for i in range(-1,5)))
v=lin((4,26),(8,74));W(v,43200,43.2);assert v*3600==43200
P(1,T_(x**2,1,(0,-1),(3,5)));P(2,lin((0,1),(4,9)));P(3,lin((1,5),(3,-1)));P(4,T_(2*x**2,1,(0,-2),(2,6)));P(5,T_(x**2,-2,(-3,8),(0,-4)));P(6,lin((-2,3),(6,7)));P(7,0);P(8,diff(x**2-6*x+5).subs(x,3));P(9,'small')
P(10,diff(x**2-2*x).subs(x,2));P(11,diff(8*x-x**2).subs(x,3));P(12,diff(8/x).subs(x,2));P(13,T_(x**2,4,(3,8),(5,24)),line(8,16-32));P(14,lin((2,10),(6,30)));P(15,Rational(32-2,3));P(16,-lin((4,600),(14,100)));P(17,*solve(x**2-x-6),diff(x**2-x-6).subs(x,2))
done()
