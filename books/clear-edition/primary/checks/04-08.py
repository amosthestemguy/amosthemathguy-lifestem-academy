from _c14 import *
from fractions import Fraction as Q
from decimal import Decimal as D
t=T('04-08');E,P=t.E,t.P
# pictures: squares 4x4, 6x6, 7x7; cubes 3, 4 by code; groups 2x3x3; 3x3 shaded in 4x4
r=lambda n,k=2:next(x for x in range(1,n+1) if x**k==n)
import re;s=t.src if hasattr(t,'src') else open(__file__.replace('checks','topics').replace('.py','.tex')).read()
assert '&'.join(str(n*n) for n in range(1,13)) in s and '&'.join(f'{n**3:,}' for n in range(1,13)) in s
E(1,r(36));E(2,r(144));E(3,r(196),4*r(196));E(4,r(324));m=min(k for k in range(1,99) if any(x*x==72*k for x in range(99)));assert m==2;E(5,72*m,r(72*m));E(6,r(27,3));E(7,r(216,3));E(8,r(125,3));assert Q(3,4)**2==Q(9,16);E(9,'\\frac{9}{16}','\\frac{3}{4}');assert D('0.7')**2==D('0.49');E(10,'0.7');E(11,r(81),r(1000,3));t.W(r(625))
for i,v in enumerate((r(49),r(64,3),r(81),r(225),r(400),r(441),r(8,3),r(343,3)),1):P(i,v)
assert Q(4,9)**2==Q(16,81) and D('0.6')**2==D('0.36');P(9,'\\frac{4}{9}');P(10,'0.6');P(11,r(121));P(12,4*r(900));P(13,min(k for k in range(1,99) if any(x**3==72*k for x in range(99))));P(14,r(64)+r(64,3));t.done()
