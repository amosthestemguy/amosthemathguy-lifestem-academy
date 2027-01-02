from fractions import Fraction as Q
from itertools import product,permutations as pm
def pr(S,ok):S=list(S);return Q(sum(map(ok,S)),len(S))
die=range(1,7);two=lambda bag,ok:pr(pm(enumerate(bag),2),lambda t:ok(t[0][1]+t[1][1]))
bag=lambda **k:''.join(c*n for c,n in k.items())
assert pr(bag(r=4,b=5,g=3),lambda c:c=='r')==Q(1,3) and pr(product(die,die),lambda t:sum(t)==8)==Q(5,36)
assert pr(die,lambda x:x==1 or x>4)==Q(1,2) and pr(range(1,21),lambda x:x%2==0 or x%5==0)==Q(3,5) and Q('.6')+Q('.5')-Q('.8')==Q('.3')
assert pr(product('HT',die),lambda t:t[0]=='H' and t[1]<3)==Q(1,6) and pr(product(bag(r=4,b=6),repeat=2),lambda t:t==('b','b'))==Q(9,25)
def ind(ps,ok):
    s=Q(0)
    for w in product((0,1),repeat=len(ps)):
        p=Q(1)
        for a,q in zip(w,ps):p*=q if a else 1-q
        s+=p*ok(w)
    return s
b=(Q(3,5),Q(2,3));assert ind(b,all)==Q(2,5) and ind(b,lambda w:sum(w)==1)==Q(7,15) and ind(b,any)==Q(13,15)
assert pr(product('HT',repeat=3),lambda t:'H' in t)==Q(7,8)
B=bag(r=5,b=3);assert two(B,lambda s:s=='rr')==Q(5,14) and two(B,lambda s:len(set(s))==2)==Q(15,28) and two(bag(f=3,g=7),lambda s:'f' in s)==Q(8,15)
same=lambda s:s[0]==s[1];assert two(bag(r=4,g=3,b=2),same)==Q(5,18) and ind((Q('.95'),)*2,any)==Q('.9975')
# practice
assert pr(die,lambda x:x in(1,6))==Q(1,3) and pr('ABEOKUTA',lambda c:c=='A')==Q(1,4) and 1-Q('.35')==Q('.65') and pr(product(die,die),lambda t:sum(t)==9)==Q(1,9)
c=(Q('.3'),Q('.5'));assert sum(c)==Q('.8') and ind(c,all)==Q('.15') and ind(c,any)==Q('.65') and pr(range(1,31),lambda x:x%3==0 or x%5==0)==Q(7,15)
assert pr(product('HT','HT'),lambda t:t==('H','H'))==Q(1,4) and pr(product('HT',die),lambda t:t[0]=='T' and t[1]>4)==Q(1,6) and Q(4,10)**2==Q(4,25) and two(bag(r=4,b=6),lambda s:s=='rr')==Q(2,15)
assert ind((Q('.8'),Q('.7')),lambda w:sum(w)==1)==Q('.38') and ind((Q(2,3),Q(3,4)),any)==Q(11,12) and ind((Q(1,2),)*4,any)==Q(15,16) and two(bag(r=3,g=2,b=5),same)==Q(14,45) and two(bag(b=6,g=4),lambda s:len(set(s))==2)==Q(8,15)
x=(Q(1,2),Q(2,3),Q(1,4));assert ind(x,all)==Q(1,12) and ind(x,lambda w:sum(w)==0)==Q(1,8) and ind(x,lambda w:w==(1,0,0))==Q(1,8) and Q(1,2)+Q(1,3)-Q(1,4)==Q(7,12)
print('ok')
