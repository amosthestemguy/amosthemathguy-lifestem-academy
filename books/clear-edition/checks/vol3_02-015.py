from math import *
import random
random.seed(1); lg=lambda v,b=10:log(v)/log(b); eq=lambda a,b:abs(a-b)<1e-9
assert eq(lg(2)+lg(5),1) and eq(lg(16,2)-lg(4,2),2) and eq(lg(25**3,5),6) and eq(lg(4,6)+lg(9,6),2)
assert eq(lg(4)+lg(25),2) and eq(lg(54,3)-lg(2,3),3) and eq(lg(8**5,2),15) and eq(lg(9,12)+lg(16,12),2)
assert eq(lg(5)+3*lg(2),lg(40)) and eq(log(40)-log(5),log(8))
for _ in range(20):
    x,y,z,a,b=[random.uniform(.2,9) for _ in range(5)]
    T=[(lg(8*x**3/y,2),3+3*lg(x,2)-lg(y,2)),(log(a/b),log(a)-log(b)),(lg(9*x*x,3),2+2*lg(x,3)),(lg(8*x**3/sqrt(y),2),3+3*lg(x,2)-lg(y,2)/2),
    (log(x*x*sqrt(y)/z**3),2*log(x)+log(y)/2-3*log(z)),(lg((x*x*y)**(1/3),5),2/3*lg(x,5)+lg(y,5)/3),
    (2*lg(x)+lg(3)-lg(y),lg(3*x*x/y)),(2*log(x)+3*log(y)-log(z),log(x*x*y**3/z)),(lg(x)/2+3*lg(y)-2*lg(z),lg(y**3*sqrt(x)/z**2)),(lg(x)+lg(3),lg(3*x)),
    # practice 5-13
    (lg(x**4),4*lg(x)),(log(5*x),log(5)+log(x)),(lg(x**5/16,2),5*lg(x,2)-4),(lg(100*sqrt(x)/y**2),2+lg(x)/2-2*lg(y)),(log((x**3*y)**.25),.75*log(x)+.25*log(y)),
    (5*lg(x),lg(x**5)),(log(6)+2*log(x),log(6*x*x)),(lg(x,3)-4*lg(y,3),lg(x/y**4,3)),(3*log(x)+log(y)/2-2*log(z),log(x**3*sqrt(y)/z**2))]
    for l,r in T: assert eq(l,r)
assert [round(lg(*p),3) for p in[(40,5),(100,7),(10,2),(20,3),(50,6),(9,4)]]==[2.292,2.367,3.322,2.727,2.183,1.585]
# added examples
assert eq(lg(4,2)+lg(8,2),5) and eq(lg(32,2),5) and eq(lg(100/7),2-lg(7)) and eq(lg(7,2)+3,lg(56,2))
