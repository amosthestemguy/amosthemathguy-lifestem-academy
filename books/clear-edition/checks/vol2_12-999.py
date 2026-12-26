from fractions import Fraction as F
from itertools import combinations,product
r=[22+3*i for i in range(20)]; assert r[-1]==79 and sum(r)==1010
assert next(t for t in range(50) if 500*2**t>100000)==8
b=lambda h,q:h+2*(h*q/(1-q)); assert b(12,F(3,4))==84 and b(10,F(1,2))==30
p=[42000+1500*i for i in range(9)]; assert p[-1]==54000 and sum(p)==432000 and sum(range(1,25))==300
assert [4+1.5*i for i in range(20)].index(25)==14 and sum(2**i for i in range(15))==32767 and abs(20000*.88**6-9288.08)<.0051
d=[200.]
while len(d)<4:d.append(.6*d[-1]+200)
assert [round(v,6) for v in d]==[200,320,392,435.2] and 50/(1-F(4,5))==250
assert sum(sum(t)==4 for t in product((0,1),repeat=6))==15 and len(list(combinations(range(9),3)))==84
