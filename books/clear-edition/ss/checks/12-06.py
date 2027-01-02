from itertools import permutations as pm
from math import factorial as F
def circ(n,ok=lambda p:True,flip=False):  # person 0 fixed in the first seat; ok looks at the seating
    s=0
    for p in pm(range(1,n)):
        if flip and p[0]>p[-1]:continue
        s+=bool(ok((0,)+p))
    return s
def nb(a,b):
    def f(p):n=len(p);d=abs(p.index(a)-p.index(b));return d in(1,n-1)
    return f
def block(k):
    def f(p):n=len(p);i=[p.index(j) for j in range(k)];return any({(s+t)%n for t in range(k)}==set(i) for s in range(n))
    return f
alt=lambda p:all((p[i]%2)!=(p[i-1]%2) for i in range(len(p)))
ap=lambda p:not nb(0,1)(p)
assert circ(3)==2 and circ(5)==24 and circ(7)==720 and F(6)==720 and circ(4,flip=True)==3 and circ(6,flip=True)==60
assert circ(6,nb(0,1))==48 and circ(6,ap)==72 and circ(7,block(3))==144 and circ(8,alt)==144 and circ(8,nb(0,1))==1440 and circ(7,ap)==480
assert circ(4)==6 and circ(6)==120 and circ(8)==5040 and circ(5,flip=True)==12 and circ(7,flip=True)==360 and F(5)==120 and circ(5,nb(0,1))==12==circ(5,ap)
assert circ(7,nb(0,1))==240 and circ(8,block(3))==720 and circ(6,alt)==12 and F(4)*F(5)==2880 and circ(6,lambda p:all(nb(a,a+1)(p) for a in(0,2,4)))==16 and F(6-1)==120
assert circ(9)==40320 and circ(9,nb(0,1))==10080 and circ(9,ap)==30240
from math import comb
assert comb(8,5)*circ(5)==1344
print('ok')  # Problem 17 is an explanation
