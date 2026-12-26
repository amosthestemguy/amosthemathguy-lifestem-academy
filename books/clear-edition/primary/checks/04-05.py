from _c14 import *
from math import gcd,lcm
from fractions import Fraction as Q
t=T('04-05');E,P=t.E,t.P
L=lambda *a:'\\text{LCM}='+str(lcm(*a))
# pictures: 3 bars of 4 = 2 bars of 6 = 12; grid 1-30 multiples of 6 and 8; Venn primes 12/18, 20/30, 12/15; jumps 3 and 4 to 12
assert [n for n in range(1,31) if n%6==n%8==0]==[24] and 2*2*3*3==36 and 2*2*5*3==60 and 2*2*3*5==60 and lcm(12,15)==60
for i,a in enumerate(((4,6),(6,8),(5,7),(3,12),(12,18),(20,30),(6,8,12)),1):E(i,L(*a))
assert Q(1,4)+Q(1,6)==Q(5,12);E(8,'frac{5}{12}');n=min(n for n in range(7,200) if n%4==n%5==n%6==1);assert n==61;E(9,n,L(4,5,6));E(10,12*18,gcd(12,18)*lcm(12,18));t.W(lcm(15,20),'10:00')
P(1,lcm(3,4));P(2,lcm(12,15))
for i,a in enumerate(((2,5),(6,9),(4,16),(10,12),(24,36),(3,4,5),(10,15,20)),3):P(i,lcm(*a))
assert Q(1,6)+Q(3,8)==Q(13,24);P(10,'\\frac{13}{24}');S=[n for n in range(1,61) if gcd(n,12)==4 and lcm(n,12)==60];assert S==[20];P(11,20);P(12,min(n for n in range(9,200) if n%6==n%8==3));t.done()
