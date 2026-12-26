# pictures: squares 1 to 25, cubes 1, 8, 27
from _ch00_01 import *
t=clean(load('topics/01-14'))
for p in(2,3): assert [int(x) for x in re.search(r'\$n\^%d\$&([\d&]+)'%p,t)[1].split('&')]==[k**p for k in range(1,13)]
assert 13**2==169 and 5**3==125 and fac(324)=={2:2,3:4} and fac(1764)=={2:2,3:2,7:2} and 4*isqrt(196)==56 and 6**3==216
assert F(3,2)**2==F(9,4) and F('0.7')**2==F('0.49') and 6*3**2==54
need=lambda n,f:next(k for k in range(1,999) if f(n*k)); cube=lambda n:round(n**(1/3))**3==n
assert need(180,sq)==5 and need(72,cube)==3
rt=lambda n,k:next(i for i in range(999) if i**k==n)
pr('topics/01-14',[81,15**2,27,rt(121,2),rt(576,2),rt(27,3),rt(512,3),rt(343,3),F(2,3)**2,F(rt(25,2),rt(49,2)),F(rt(25,2),rt(4,2)),F(rt(144,2),10),rt(9+16,2),need(252,sq),rt(125,3),4*rt(2025,2)*8])
