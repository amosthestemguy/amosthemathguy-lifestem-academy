from vol2_ch11_13_helper import *
from itertools import product,permutations
E,P,done=load('13-110')
new=[5, 10, 15, 19]; E0=E  # numbers of the added examples
def E(n,*v):  # n counts the first examples only
    for i in new: n+=(n>=i)
    E0(n,*v)
def A4(i,*v): E0(new[i-1],*v)  # the i-th added example
def pr(S_,f,g=lambda s:True): S_=[s for s in S_ if g(s)]; return Rational(sum(1 for s in S_ if f(s)),len(S_))
def bag(**k): return [c for c,n in k.items() for _ in range(n)]
two=lambda L:permutations(L,2); rep=lambda L:product(L,L); both=lambda c:(lambda t:t==(c,c)); e=lambda n,v:E(n,'='+fmt(v)); D=range(1,7)
C=list(product('A23456789TJQK','HDCS'))
e(1,pr(product('HT','HT'),both('H'))); E(2,'='+dec(.5*.4)); e(3,pr(rep(D),both(6))); W=bag(w=7,b=3); e(4,pr(rep(W),both('w'))); e(5,pr(two(W),both('w'))); e(6,pr(two(C),lambda t:t[0][0]==t[1][0]=='A')); e(7,pr(two(bag(r=5,b=5)),both('r'))); e(8,pr(two(bag(r=5,b=4)),lambda t:t[0]!=t[1]))
E(9,'='+dec(.12/.4)); assert (80+40,30+50,80+30,40+50)==(120,80,110,90) and 120+80==110+90==200; e(10,Rational(80,120)); e(11,Rational(80,110)); E(12,pr(D,lambda v:v==6,lambda v:v%2==0))
e(13,pr(product('HT',repeat=3),lambda t:'H' in t)); E(14,'='+dec(1-.1*.2)); e(15,pr(rep(D),lambda t:6 in t))
P(1,pr(product('HT',repeat=4),lambda t:'T' not in t)); P(2,dec(.7*.6)); P(3,pr(product(D,'HT'),lambda t:t==(5,'H'))); G=bag(r=2,g=8); P(4,pr(rep(G),both('r'))); P(5,pr(two(G),both('r'))); P(6,pr(two(bag(b=6,w=4)),both('b')))
P(7,pr(two(C),lambda t:t[0][1]==t[1][1]=='H')); P(8,pr(two(bag(r=3,b=5)),lambda t:t[0]!=t[1])); P(9,dec(.2/.5)); P(10,pr(D,lambda v:v%2,lambda v:v>2)); P(11,pr(C,lambda c:c[0]=='K',lambda c:c[0] in 'JQK'))
assert 18+12==30 and 10+15==25 and 18+10==28 and 12+15==27; P(12,Rational(18,30)); P(13,Rational(18,28)); P(14,pr(product('HT',repeat=4),lambda t:'T' in t)); P(15,dec(1-.1*.3))
# added examples
A4(1,'='+fmt(pr(product(D,'HT'),lambda t:t[0]%2==0 and t[1]=='T'))); A4(2,'='+fmt(pr(two(bag(r=4,b=6)),both('r')))); A4(3,'='+fmt(pr(C,lambda c:c[1]=='H',lambda c:c[1] in 'HD'))); A4(4,'='+dec(1-.3**3))
done()
