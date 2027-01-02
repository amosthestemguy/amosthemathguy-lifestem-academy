from math import factorial as F,comb as C,perm as P
from itertools import permutations as pm,combinations as cb,product
w=lambda s:len(set(pm(s)))
assert len(list(product('123','12')))==6 and F(5)==120 and F(8)//F(6)==56 and w('LAGOS')==120
assert len(list(pm(range(10),2)))==90 and len(list(pm('12345',3)))==60 and sum(int(''.join(a))%2==0 for a in pm('12345',3))==24 and w('KADUNA')==360 and w('BANANA')==60
assert [''.join(a) for a in cb('ABCDE',2)]=='AB,AC,AD,AE,BC,BD,BE,CD,CE,DE'.split(',') and len(list(cb(range(8),3)))==56 and C(10,8)==45 and [n for n in range(2,50) if C(n,2)==28]==[8]
def grp(m,f,k,ok):return sum(ok(sum(i>=m for i in c)) for c in cb(range(m+f),k))  # women (second group) counted
assert grp(6,4,5,lambda w:w==2)==120 and grp(5,3,4,lambda w:w>=1)==65 and grp(7,5,5,lambda w:w==3)==210 and grp(7,5,5,lambda w:w>=3)==246 and P(20,2)==380 and C(20,2)==190
assert F(6)==720 and P(10,2)==90 and (P(6,2),C(6,2))==(30,15) and 4*5==20 and w('MANGO')==120 and P(5,3)==60 and C(9,4)==126 and C(12,10)==66 and w('LETTER')==180 and w('CALABAR')==840
n=[int(''.join(a)) for a in pm('23578',4)];assert len(n)==120 and sum(x%2 for x in n)==72
assert grp(6,4,5,lambda w:w==2)==120 and C(10,2)==45 and [n for n in range(2,50) if P(n,2)==42]==[7] and grp(5,4,4,lambda w:w>=1)==121 and w('SCHOOL')==360 and C(8,5)==56 and sum(0 in c for c in cb(range(8),5))==35
print('ok')
