# by hand, folding paper: rectangle 2 lines, triangles 3, 1, 0; letters M A T (1), H (2), S (0); AMBULANCE: A M U A only (B, C, E have a line across, L and N none); AFTZ: A, T; HOUSE: H O U E; N keeps its look after a half turn
# lines of symmetry of regular shapes are counted below from their corners
from _ch13_15 import *
from math import cos,sin
t=T('14-01')
def lines(n):
    P=[(cos(2*pi*i/n+.3),sin(2*pi*i/n+.3)) for i in range(n)]; k=0
    for j in range(2*n):
        a=.3+pi*j/(2*n)*1.0*2/2
        Q=[(x*cos(2*a)+y*sin(2*a),x*sin(2*a)-y*cos(2*a)) for x,y in P]
        k+=all(min(hypot(q[0]-p[0],q[1]-p[1]) for p in P)<1e-9 for q in Q)
    return k
assert [lines(n) for n in (3,4,5,6)]==[3,4,5,6] and '4 lines' in t.t
t.E(1,8,'octagon');t.E(2,'square');t.E(3,6,'hexagon');t.E(4,'still a square');t.E(5,2);t.E(6,'3 equal sides: 3','2 equal sides: 1','no equal sides: 0');t.E(7,'M, A, T','H: 2','S: none');t.E(8,3+2+3+2);t.E(9,2,1);t.E(10,'rectangle','bigger square')
t.W('A, M, U and A')
for i,v in enumerate(['(a) pentagon (b) triangle (c) hexagon',4,'circle',8,lines(4),lines(6),'More','A and T','H, O, U and E','Yes',4,'rectangle',14,2,'N'],1): t.P(i,v)
t.done()
