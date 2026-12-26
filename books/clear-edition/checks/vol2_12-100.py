from fractions import Fraction as F
s=lambda f,a,b:sum(f(k) for k in range(a,b+1))
g=lambda a,r,n:sum(a*F(r)**i for i in range(n))
inf=lambda a,r:F(a)/(1-F(r)) if abs(r)<1 else None
assert s(lambda k:2*k+1,1,4)==24 and s(lambda k:k*k,1,4)==30 and s(lambda k:3,1,5)==15 and s(lambda k:k-1,3,6)==14 and [5*k for k in(1,2,3,12)]==[5,10,15,60]
assert len(range(4,145,7))==21 and sum(range(4,145,7))==1554 and range(4,145,7)[-1]==144 and len(range(6,102,5))==20 and sum(range(6,102,5))==1070 and s(lambda k:5*k-1,1,30)==2295
assert g(3,2,8)==765 and g(5,3,6)==1820 and s(lambda k:3*2**(k-1),1,6)==189 and g(2,-3,5)==122
assert inf(1,F(1,2))==2 and inf(18,F(6,18))==27 and F(2,6)==F(6,18) and inf(16,F(-8,16))==F(32,3) and inf(2,3) is None and inf(F(36,100),F(1,100))==F(4,11)
assert s(lambda k:k,1,4)==10 and s(lambda k:2**k,1,3)==14 and s(lambda k:2*k*k-1,1,5)==105 and s(lambda k:10-k,2,5)==26 and [3*k for k in(1,2,15)]==[3,6,45]
assert sum(range(3,100,4))==1275 and range(3,100,4)[-1]==99 and s(lambda k:3*k+2,1,40)==2540 and g(4,2,7)==508 and g(81,F(1,3),5)==121 and g(1,-2,6)==-21
assert inf(24,F(1,2))==48 and inf(18,F(12,18))==54 and F(8,12)==F(12,18) and inf(9,F(-1,3))==F(27,4) and inf(4,F(6,4)) is None and F(9,6)==F(6,4) and inf(F(7,10),F(1,10))==F(7,9) and inf(F(45,100),F(1,100))==F(5,11)
# added examples
assert s(lambda k:3**k,1,4)==120 and sum(range(5,33,3))==185 and len(range(5,33,3))==10 and g(64,F(1,4),4)==85 and 64*(F(1,4)**4-1)==F(-255,4) and inf(4,2) is None
