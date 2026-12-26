from _c14 import *
from itertools import permutations
t=T('02-03');E,P=t.E,t.P
# all columns are written by code from the numbers; here the sums are checked digit by digit ('4&3' = 43)
def S(n,*a): E(n,'&'.join(str(sum(a))) if sum(a)<1000 else '&'.join(f'{sum(a):,}').replace('&,&',',&'))
assert 47+38==85
S(1,26,17);S(2,58,29);S(3,64,53);S(4,247,136);S(5,347,286);S(6,389,411);S(7,256,78,109);E(8,'4&3&3&5');assert 2475+1860==4335;S(9,368,427);E(9,368+427);E(10,145+138+152)
D=[d for d in range(10) if 407+10*d+205+10*d==732];assert D==[6];E(11,6,732);t.W(485+367,485+367+90)
for i,v in enumerate((28+14,125+116,36+27,58+34,75+68,476+259,308+194,164+87+230,3648+1275,265+175,425+389,128+96+77),1):P(i,v)
D=[d for d in range(10) if 308+10*d+145==503];assert D==[5];P(13,5)
P(14,max(int(''.join(p[:3]))+int(''.join(p[3:])) for p in permutations('123456')));t.done()
