from fractions import Fraction as F
from sympy import symbols,Eq,solve,Rational as Q
x,y=symbols('x y'); at=lambda e,v:e.subs(x,v)
assert [at(-3*x+4,-2),at(x+2,3),at(x/2-3,6)]==[10,5,0]
assert [[at(e,v) for v in V] for e,V in((2*x-1,(-2,0,2)),(x-2,(0,2,4)),(3-x/2,(-2,0,2)),(x-3,(0,2,4)),(4-2*x,(0,1,2)),(x/2+1,(-2,0,2)))]==[[-5,-1,3],[-2,0,2],[4,3,2],[-3,-1,1],[4,2,0],[0,1,2]]
ic=lambda a,b:(solve(Eq(a,b).subs(y,0),x)[0],solve(Eq(a,b).subs(x,0),y)[0])
assert [ic(*e) for e in((3*x+2*y,12),(3*x-4*y,12),(y,3*x-6),(2*x+3*y,6),(x+2*y,8),(5*x+2*y,10),(y,2*x+6),(y,-3*x+7))]==[(4,6),(4,-3),(2,-6),(3,2),(8,4),(2,5),(-3,6),(Q(7,3),7)]
m=lambda p,q:F(q[1]-p[1],q[0]-p[0])
assert [m(*s) for s in(((-2,1),(4,4)),((1,2),(5,10)),((0,5),(3,-1)),((0,-4),(2,2)),((1,1),(4,7)),((-3,5),(1,3)),((0,-2),(3,4)))]==[F(1,2),2,-2,3,2,F(-1,2),2]
assert at(x/2+2,-2)==1 and at(x/2+2,4)==4 and at(2*x-2,0)==-2 and at(2*x-2,3)==4   # drawn lines pass through the marked points
assert at(-4*x+1,1)-at(-4*x+1,0)==-4 and at(-4*x+1,0)==1 and at(x/2+7,1)-7==Q(1,2) and at(x/2+7,0)==7
assert at(2*x+3,5)==13 and at(3*x-4,2)==2 and at(4*x-1,-1)==-5 and at(x/3+2,-6)==0 and at(2*x+1,2)==5 and at(5*x-2,4)==18
# horizontal/vertical: y=c has rise 0 (slope 0), x=c has run 0 (undefined)
