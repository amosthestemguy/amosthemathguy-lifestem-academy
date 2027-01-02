from sympy import *
x,y=symbols('x y',real=True); d=lambda p,q:sqrt((q[0]-p[0])**2+(q[1]-p[1])**2); m=lambda p,q:(Rational(p[0]+q[0],2),Rational(p[1]+q[1],2)); e=lambda M,A:(2*M[0]-A[0],2*M[1]-A[1])
assert [d(*z) for z in [((1,2),(4,6)),((0,0),(6,8)),((1,-4),(-3,2)),((-3,4),(2,-1)),((-4,1),(-4,7))]]==[5,10,2*sqrt(13),5*sqrt(2),6]
assert m((1,1),(5,9))==(3,5) and m((-5,3),(1,-7))==(-2,-2) and e((7,1),(3,-4))==(11,6)
s=lambda p,q,r:set(solve((q[0]-p[0])**2+(q[1]-p[1])**2-r*r,x))
assert s((3,x),(-1,2),5)=={5,-1} and s((x,2),(1,-2),5)=={4,-2} and s((x,0),(2,5),13)=={14,-10}
tri=lambda a,b,c:sorted([simplify(d(a,b)),simplify(d(b,c)),simplify(d(c,a))],key=float)
assert tri((0,0),(6,0),(3,3*sqrt(3)))==[6]*3 and tri((1,2),(4,6),(8,3))==[5,5,5*sqrt(2)] and tri((0,0),(4,0),(2,5))==[4,sqrt(29),sqrt(29)]
circ=lambda h,k,r2:expand((x-h)**2+(y-k)**2-r2)
assert circ(2,-1,9)==expand((x-2)**2+(y+1)**2-9) and d((0,0),(3,4))==5 and circ(3,-2,25)==x**2+y**2-6*x+4*y-12
# practice
assert [d(*z) for z in [((2,3),(5,7)),((0,0),(1,1)),((0,-5),(12,0)),((-2,5),(4,1)),((-1,-3),(2,6))]]==[5,sqrt(2),13,2*sqrt(13),3*sqrt(10)]
assert m((-3,4),(3,-4))==(0,0) and m((-3,8),(5,-2))==(1,3) and e((2,5),(-1,3))==(5,7)
assert s((1,x),(7,3),10)=={11,-5} and s((x,4),(2,1),5)=={6,-2}
assert tri((0,0),(4,0),(2,2*sqrt(3)))==[4]*3 and tri((0,0),(8,0),(0,6))==[6,8,10] and tri((-3,0),(3,0),(0,4))==[5,5,6]
assert circ(-4,5,36)==expand((x+4)**2+(y-5)**2-36) and d((1,1),(4,5))**2==25 and circ(-1,4,16)==x**2+y**2+2*x-8*y+1
# added examples
import sympy as sp; Q=sp.Point
assert Q(0,0).distance(Q(9,12))==15 and Q(5,1).distance(Q(2,-3))==5 and Q(-2,1).midpoint(Q(6,7))==Q(2,4) and Q(2,4).distance(Q(6,7))==5==Q(2,4).distance(Q(-2,1))
