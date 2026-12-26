# pictures: grids 2,3,4; row of 3; triangle with 1, 2 and 3 lines from the top; rectangle with both diagonals (counted below); tangram pieces drawn on a 4 by 4 square, areas checked below; stairs 3,2,1; block 3 by 2 by 2; practice 9 a 2 by 2 grid
from _ch13_15 import *
from itertools import combinations
t=T('14-11'); sq=lambda n:sum(k*k for k in range(1,n+1)); row=lambda n:n*(n+1)//2
def ar(p): return abs(sum(p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p))))/2
T7=[[(0,0),(2,2),(0,4)],[(0,4),(2,2),(4,4)],[(4,4),(3,3),(4,2)],[(2,2),(3,1),(4,2),(3,3)],[(2,0),(4,0),(4,2)],[(0,0),(2,0),(3,1),(1,1)],[(1,1),(3,1),(2,2)]]
assert [ar(p) for p in T7]==[4,4,1,2,2,2,1] and sum(map(ar,T7))==16
# triangles in a rectangle with both diagonals
pts=dict(A=(0,0),B=(4,0),C=(4,2),D=(0,2),O=(2,1)); lines=[set('AB'),set('BC'),set('CD'),set('DA'),set('AOC'),set('BOD')]
n=sum(all(any({a,b}<=L for L in lines) for a,b in combinations(x,2)) and not any(set(x)<=L for L in lines) for x in combinations(pts,3)); assert n==8
assert sq(2)==5
t.E(1,sq(3));t.E(2,sq(4));t.E(3,row(3));t.E(4,row(2));t.E(5,row(3));t.E(6,n);t.E(7,7,F(1,4));t.E(8,'square','bigger triangle','parallelogram');t.E(9,6)
seen=sum(1 for x in range(3) for y in range(2) for z in range(2) if y==0 or z==1 or x==2); assert seen==10; t.E(10,12,12-seen)
t.W(64,16)
for i,v in enumerate([5,14,row(2),row(4),row(4),2,n,7,row(2)**2,10,24,36,sq(5),1],1): t.P(i,v)
t.done()
