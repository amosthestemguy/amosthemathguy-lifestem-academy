# nets of 6 squares are really folded below; solids named by hand from their pictures; cylinder net rectangle 3.77 = 2 x pi x .6
from _ch13_15 import *
t=T('14-02')
def cube(net):
    # roll a cube over the net and see that each face is used once
    seen={}; todo=[(min(net),(0,1,2,3,4,5))]  # bottom, top, north, south, east, west
    while todo:
        c,(b,u,n,s,e,w)=todo.pop()
        if c in seen: continue
        seen[c]=b; x,y=c
        for d,o in (((x+1,y),(e,w,n,s,u,b)),((x-1,y),(w,e,n,s,b,u)),((x,y+1),(n,s,u,b,e,w)),((x,y-1),(s,n,b,u,e,w))):
            if d in net: todo.append((d,o))
    return len(seen)==6 and len(set(seen.values()))==6
P=lambda n:(n+2,2*n,3*n); Y=lambda n:(n+1,n+1,2*n)
assert all(f+v-e==2 for f,v,e in map(P,range(3,9))) and all(f+v-e==2 for f,v,e in map(Y,range(3,9))) and P(4)==(6,8,12) and isclose(2*pi*.6,3.77,abs_tol=.001)
t.E(1,'cylinder','sphere','cube','cuboid');t.E(2,'still a cylinder','rolls');t.E(3,*P(3));t.E(4,*Y(4));t.E(5,7+10-2);t.E(6,'square pyramid');t.E(7,'cylinder')
assert cube({(0,1),(1,1),(2,1),(3,1),(1,0),(2,2)}); t.E(8,'yes'); assert not cube({(x,0) for x in range(6)}); t.E(9,'no');t.E(10,'yes','no')
t.W(Y(4)[0],Y(4)[2])
assert cube({(0,0),(1,0),(2,0),(3,0),(1,1),(1,-1)}) and not cube({(x,y) for x in range(3) for y in range(2)})
for i,v in enumerate(['cone, square pyramid, sphere, cylinder',6,8,'sphere and cylinder',1,'Yes','No','2 triangles and 3 rectangles',9,18,2+12-8,8,6,7],1): t.P(i,v)
assert 5+6-2==9 and 8+12-2==18; t.P(12,*P(6));t.P(13,*Y(5)); t.done()
