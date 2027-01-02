from _c14 import *
from math import gcd
t=T('04-04');E,P=t.E,t.P
F=lambda n:{d for d in range(1,n+1) if n%d==0};G=lambda *a:'\\text{GCF}='+str(gcd(*a))
# Venn pictures: 12/18, 20/30 and 16/24 factors; 24/36, 60/84, 30/105 primes; strips 12=6+6, 18=6+6+6; 9 of 12 small boxes = 3 of 4 big
assert F(12)&F(18)=={1,2,3,6} and F(12)-F(18)=={4,12} and F(18)-F(12)=={9,18}
assert F(20)&F(30)=={1,2,5,10} and F(20)-F(30)=={4,20} and F(30)-F(20)=={3,6,15,30}
assert F(16)&F(24)=={1,2,4,8} and F(16)-F(24)=={16} and F(24)-F(16)=={3,6,12,24}
assert 2*12==24 and 12*3==36 and 5*12==60 and 12*7==84 and 2*15==30 and 15*7==105
for i,a in enumerate(((12,18),(20,30),(8,15),(7,21),(24,36),(60,84),(18,30,42)),1):E(i,G(*a))
assert gcd(36,48)==12;E(8,'\\frac{3}{4}');n=max(k for k in range(3,75) if 50%k==2==74%k);assert n==24;E(9,G(48,72));assert gcd(28,42)==14;E(10,28//14,42//14)
g=gcd(48,64);t.W(g,48//g+64//g)
P(1,gcd(16,24));P(2,gcd(30,105))
for i,a in enumerate(((10,15),(9,27),(14,25),(32,40),(45,60),(72,90),(24,40,56)),3):P(i,gcd(*a))
assert 18*4==24*3;P(10,'\\frac{3}{4}');P(11,max(k for k in range(4,67) if 45%k==3==66%k));S=[(a,30-a) for a in range(1,16) if gcd(a,30-a)==6 and a!=6];assert S==[(12,18)];P(12,'12 and 18');t.done()
