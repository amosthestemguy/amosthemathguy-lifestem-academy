from fractions import Fraction as F
from sympy import symbols,solve,Rational as R
k=symbols('k')
def m(a,b): return None if a[0]==b[0] else F(b[1]-a[1],b[0]-a[0])
assert [m((-3,4),(5,-2)),m((0,0),(2,6)),m((1,4),(5,4)),m((3,-2),(3,5))]==[F(-3,4),3,0,None]
def rel(a,b,c,d):
    p,q=m(a,b),m(c,d)
    if p==q: return 'par'
    if None in(p,q): return 'perp' if 0 in(p,q) else 'no'
    return 'perp' if p*q==-1 else 'no'
assert [rel((1,2),(4,8),(-2,5),(2,3)),rel((-2,1),(2,9),(0,-3),(3,3)),rel((0,1),(4,3),(0,4),(3,1)),rel((1,3),(5,3),(2,-1),(2,6))]==['perp','par','no','perp']
assert solve((9-k)/4-R(3,2),k)==[3] and solve(8/(6-k)-2,k)==[2] and solve((8-k)/3-R(5,3),k)==[3] and R(-2,3)*R(3,2)==-1==R(-3,5)*R(5,3)
def sides(P): return [m(P[i],P[(i+1)%len(P)]) for i in range(len(P))]
assert sides([(1,1),(4,2),(3,5),(0,4)])==[F(1,3),-3,F(1,3),-3] and sides([(-2,-1),(2,1),(0,5)])[:2]==[F(1,2),-2] and sides([(0,0),(5,0),(4,3),(1,3)])==[0,-3,0,3]
assert [m((1,2),(5,10)),m((-4,3),(2,-1)),m((-1,6),(7,6)),m((4,1),(4,9))]==[2,F(-2,3),0,None] and F(4,5)*F(-5,4)==-1==-4*F(1,4)
assert [rel((0,2),(3,8),(1,-1),(4,5)),rel((-2,1),(2,9),(0,5),(4,3)),rel((0,0),(4,3),(1,5),(4,9))]==['par','perp','no']
assert solve((7-k)/4-R(3,4),k)==[4] and solve(6/(8-k)-3,k)==[6] and solve((5-k)/6-R(1,2),k)==[2]
assert sides([(0,0),(4,1),(5,4),(1,3)])==[F(1,4),3,F(1,4),3] and sides([(0,1),(4,3),(3,5)])[:2]==[F(1,2),-2]
# added examples
from fractions import Fraction as _F
assert _F(7-1,5-2)==2 and _F(5-2,7-1)==_F(1,2) and _F(2,24)==_F(1,12) and _F(2-10,7-3)==-2
