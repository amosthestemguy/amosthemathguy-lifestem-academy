from sympy import *
x,y=symbols('x y');P=Point;S=lambda e,f:solve(Eq(e,f),x)[0]
def pb(p,q):
    L=Segment(P(p),P(q)).perpendicular_bisector();L=Line(*L.points);return solve(L.equation(x,y),y)[0] if L.slope!=oo else ('x',L.p1.x)
def cc(*p):
    T=Triangle(*map(P,p));O=T.circumcenter;assert len({simplify(O.distance(P(q))) for q in p})==1;return O,simplify(T.circumradius)
R=Rational
assert S(3*x,12)==4
v=S(4*x-5,2*x+9);assert (v,4*v-5,2*v+9)==(7,23,23)
v=S(5*x-3,3*x+11);assert (v,5*v-3,3*v+11)==(7,32,32)
assert expand(pb((-2,3),(4,7))-(-R(3,2)*x+R(13,2)))==0
assert expand(pb((-1,2),(5,6))-(-R(3,2)*x+7))==0
assert expand(pb((0,1),(8,5))-(-2*x+11))==0 and pb((2,1),(2,9))==5
assert cc((0,0),(8,0),(0,6))==(P(4,3),5) and cc((0,0),(6,0),(0,8))==(P(3,4),5) and cc((0,0),(8,0),(2,6))==(P(4,2),2*sqrt(5))
# practice (1, 4, 10, 14 read from the theorem)
assert S(6*x-4,4*x+4)==4
v=S(3*x+8,5*x-2);assert (v,3*v+8)==(5,23)
assert expand(pb((0,0),(4,4))-(4-x))==0 and expand(pb((1,1),(7,3))-(14-3*x))==0 and pb((3,4),(9,4))==('x',6) and expand(pb((-3,1),(1,-7))-(x/2-R(5,2)))==0
assert cc((0,0),(12,0),(0,16))==(P(6,8),10) and cc((-3,1),(5,1),(5,7))==(P(1,4),5) and cc((0,0),(6,0),(2,4))==(P(3,1),sqrt(10))
assert not Triangle(P(0,0),P(4,0),P(R(6,5),1)).encloses_point(P(2,-R(118,100)))
# Added examples (numbers above are from before they were added):
assert R(2,5)*R(-5,2)==-1 and pb((1,2),(7,2))==('x',4) and P(4,4).distance(P(1,2))==sqrt(13)==P(4,4).distance(P(7,2)) and cc((1,1),(7,1),(1,9))==(P(4,5),5)
