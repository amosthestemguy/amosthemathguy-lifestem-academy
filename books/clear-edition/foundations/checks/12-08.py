from _c12 import *
from itertools import product
t=T('12-08');E,P=t.E,t.P
prism=lambda n:(n+2,2*n,3*n);pyr=lambda n:(n+1,n+1,2*n)
for n in range(3,9): assert all(f+v-e==2 for f,v,e in(prism(n),pyr(n)))
E(1,*prism(4));E(2,*prism(3));E(3,*pyr(4));E(4,3);E(5,7+10-2);E(6,2+12-6)
for i in range(7,12): E(i)
def folds(cells): # roll a cube over the net; it folds when the 6 squares meet 6 different faces
    cells=set(cells);s=min(cells);seen={s:(0,1,2,3,4,5)};q=[s] # down, up, north, south, east, west
    while q:
        x,y=q.pop();d,u,n,so,e,w=seen[x,y]
        for c,o in(((x+1,y),(e,w,n,so,u,d)),((x-1,y),(w,e,n,so,d,u)),((x,y+1),(n,so,u,d,e,w)),((x,y-1),(so,n,d,u,e,w))):
            if c in cells and c not in seen: seen[c]=o;q.append(c)
    assert len(seen)==6;return len({o[0] for o in seen.values()})==6
row=[(i,0) for i in range(4)]
assert folds(row+[(1,1),(1,-1)]) and 'Yes' in t.ex[11][1];E(12);assert not folds([(i,0) for i in range(6)]) and r'\text{No}' in t.ex[12][1];E(13)
assert (12*5+20*6)//2==90;t.W(2+90-32)
P(1,prism(4)[2]);t.S(2,'(a) sphere (b) triangular prism (c) cylinder');P(3,2);t.S(4,'Cube');P(5,*prism(6));P(6,*pyr(5));P(7,8+12-2);P(8,2+12-8);P(9,2+30-20);P(10,6,6,11,6+6-11,2)
t.S(11,'Square pyramid');assert folds(row+[(0,1),(3,-1)]);t.S(12,'Yes');assert not folds([(i,0) for i in range(5)]+[(2,1)]);t.S(13,'No');P(14,6+1)
t.end()
# pictures seen: eight solids and the nets of examples 7 to 11 (names only); the net squares above are the ones drawn
