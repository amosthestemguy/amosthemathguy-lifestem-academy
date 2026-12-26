from vol2_ch11_13_helper import *
from itertools import product
E,P,done=load('13-109')
new=[5, 9, 14, 18]; E0=E  # numbers of the added examples
def E(n,*v):  # n counts the first examples only
    for i in new: n+=(n>=i)
    E0(n,*v)
def A4(i,*v): E0(new[i-1],*v)  # the i-th added example
def pr(S_,f): S_=list(S_); return Rational(sum(1 for s in S_ if f(s)),len(S_))
D=range(1,7); C=list(product('A23456789TJQK','HDCS')); TT=list(product(D,D)); face=lambda c:c[0] in 'JQK'
def bag(**k): return [c for c,n in k.items() for _ in range(n)]
B=bag(r=4,g=6,b=10); e=lambda n,v:E(n,'='+fmt(v)); p=P
e(1,pr(D,lambda v:v%2==0)); e(2,pr(D,lambda v:v==4)); e(3,pr(bag(r=3,b=5),lambda v:v=='r')); e(4,pr(C,face)); E(5,'=0.7'); e(6,pr(B,lambda v:v!='g')); e(7,pr(C,lambda c:c[0]!='K')); e(8,pr(D,lambda v:v in(2,5))); E(9,'=0.7')
e(10,pr(C,lambda c:c[0]=='K' or c[1]=='H')); e(11,pr(range(1,9),lambda v:v%2 or v>5)); e(12,pr(TT,lambda t:sum(t)==7)); e(13,pr(TT,lambda t:sum(t)==4)); e(14,pr(TT,lambda t:sum(t)>=10))
p(1,Rational(1,2)); p(2,pr(D,lambda v:v>4)); p(3,pr(bag(r=7,w=9),lambda v:v=='w')); p(4,pr(C,lambda c:c[0]=='A')); p(5,pr(C,lambda c:c[1]=='D')); p(6,dec(1-.85)); p(7,pr(B,lambda v:v!='b')); p(8,pr(C,lambda c:not face(c)))
p(9,pr(D,lambda v:v in(1,6))); p(10,pr(D,lambda v:v%2==0 or v>3)); p(11,dec(.6+.3-.1)); p(12,pr(C,lambda c:c[0]=='Q' or c[1]=='S')); p(13,pr(C,lambda c:c[1] in 'HD' or c[0]=='A')); p(14,pr(TT,lambda t:sum(t)==5)); p(15,pr(TT,lambda t:t[0]==t[1])); p(16,pr(TT,lambda t:sum(t)!=7))
# added examples
A4(1,'='+fmt(pr(C,lambda c:c[0]=='7' and c[1] in 'HD'))); A4(2,'65\\%'); A4(3,'='+fmt(pr(D,lambda v:v%2==0 or v<4))); A4(4,'='+fmt(pr(TT,lambda t:sum(t)!=11)))
done()
