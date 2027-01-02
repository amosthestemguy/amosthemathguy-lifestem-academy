from vol2_ch11_13_helper import *
from collections import Counter
E,P,done=load('13-102')
new=[8, 9, 13, 17]; E0=E  # numbers of the added examples
def E(n,*v):  # n counts the first examples only
    for i in new: n+=(n>=i)
    E0(n,*v)
def A4(i,*v): E0(new[i-1],*v)  # the i-th added example
def T(n,L): c=Counter(L); return [c[v] for v in dict.fromkeys(sorted(L) if not isinstance(L[0],str) else L)]
E(1,'+'.join(map(str,T(1,[2,3,3,5,3,2,4,3])))+'=8'); S2=[7,8,9,7,10,8,7,6,9,8,7,10]; E(2,'+'.join(map(str,T(2,S2)))+'=%d'%len(S2))
E(3,'+'.join(map(str,T(3,'red blue green red red blue red green blue red'.split())))+'=10')
E(4,Rational(5,20),'25\\%'); E(5,Rational(S2.count(7),12),rnd(Rational(400,12))+'\\%'); E(6,*['=0.%d0'%(10*Rational(f,20)) for f in (4,6,10)]); E(7,'=0.10')
c=0
for f in (3,5,7,5): c+=f; E(8,c)
E(9,'=%d'%sum(v<=8 for v in S2)); C=[4,9,17,20]; E(10,*['=%d'%(C[i]-C[i-1]) for i in (1,2,3)])
def cl(L,*B): return [sum(a<=v<=b for v in L) for a,b in B]
assert cl([3,14,8,22,17,25,11,9,19,28,6,15],(0,9),(10,19),(20,29))==[4,5,3]; E(11,'0--9'); E(12,'45\\%'); E(13,'x=%s'%solve(6+3*x+7-40,x)[0])
P(1,[4,1,4,6,4,2,4].count(4)); c=Counter([1,2,2,3,1,2,5,2,3,1]); P(2,';'.join('%d:%d'%(v,c[v]) for v in sorted(c))); P(3,9+14+7); P(4,'%s\\%%'%Rational(800,40)); P(5,dec(S(9)/25))
P(6,*['%d\\%%'%(100*Rational(f,50)) for f in (5,15,30)]); P(7,1); P(8,dec(1-0.4-0.15-0.2)); P(9,'6,14,15,20'); P(10,'2,5,6,3')
P(11,','.join(map(str,cl([12,7,21,18,4,15,29,10],(0,9),(10,19),(20,29))))); P(12,Rational(35,100)*60); P(13,'x=%s'%solve(5+4*x+11-48,x)[0]); P(14,dec(S(11)/50))
# added examples
A4(1,'=%s'%(Rational(15,100)*80)); A4(2,Rational(3,8),'37.5\\%'); A4(3,'=%d'%(30-15)); r=cl([23,31,45,28,36,39,41,27,30,22,48],(20,29),(30,39),(40,49)); A4(4,'+'.join(map(str,r))+'=11'); assert r==[4,4,3]
done()
