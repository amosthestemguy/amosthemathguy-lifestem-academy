from _c14 import *
t=T('01-06');E,P=t.E,t.P;r=lambda n,k:(n+k//2)//k*k
# lines drawn by code; the dot is at the number, the arrow goes to the rounded number
assert r(47,10)==50
E(1,r(83,10));E(2,r(278,10));E(3,r(45,10));E(4,r(462,100));E(5,r(3449,100));E(6,r(27650,1000));E(7,r(245000,100000));E(8,r(4867392,10**6));E(9,59960//100,r(59960,100));E(10,r(38,10)+r(53,10),38+53)
S=[n for n in range(200) if r(n,10)==70];E(11,min(S),max(S));t.W(r(5895,100),r(5895,1000))
for i,(n,k) in enumerate([(68,10),(330,100),(92,10),(231,100),(4251,100),(8499,1000),(36500,1000),(1996,10)],1):P(i,r(n,k))
P(9,r(62,10)+r(29,10));P(10,r(1002,100));S=[n for n in range(40000,50000) if r(n,1000)==45000];P(11,min(S),max(S))
S=[n for n in range(1000) if r(n,10)==350 and r(n,100)==300];assert len(S)==5;P(12,', '.join(map(str,S)));t.done()
