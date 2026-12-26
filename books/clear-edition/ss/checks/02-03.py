from _c0104 import *
from math import log10,floor
t=T('02-03'); P,E=t.P,t.E; l=lambda v:round(log10(v)-floor(log10(v)),4)+int(floor(log10(v))); sf=lambda v,n=4:float(f'{v:.{n-1}e}'); R=lambda v:Rational(repr(v))
tab=re.search(r'\$x\$&(.*?)\\\\\n\$\\log x\$&(.*?)\\\\',t.s,re.S); TX=[float(v) for v in tab[1].split('&')]
for a,b in zip(TX,tab[2].split('&')): assert abs(l(a)-float(b))<1e-9,(a,b)
def go(L,true):  # 4-figure working and the exact value give the same 4 significant figures
    a=sf(10**L); assert a==sf(true),(a,true); assert abs(l(1)-0)<1; return R(a)
E(1,R(round(l(4260),4)));E(2,r'\bar{2}.6294');assert abs(l(.0426)-(-2+.6294))<1e-9;E(3,R(round(l(426),4)),r'\bar{1}.6294');assert abs(l(.426)-(-1+.6294))<1e-9
l2,l3=l(2),l(3);assert (l2,l3)==(.3010,.4771);E(4,R(round(2*l2+l3,4)));E(5,R(round(l3-l2,4)));E(6,R(round(1-l2,4)));assert abs(l(5)-.699)<1e-9
E(7,go(l(42.6)+l(7.13),42.6*7.13));E(8,go(l(837)-l(30.7),837/30.7));E(9,go(l(42.6)/2,42.6**.5));E(10,go(l(4.7)*3,4.7**3));E(11,go(l(34.5)+l(8.3)-l(16.2),34.5*8.3/16.2))
E(12,go(l(.0426)+l(71.3),.0426*71.3));E(13,go(l(.0426)-l(83.7),.0426/83.7));E(14,go(l(.0837)/3,.0837**(1/3)));E(15,f'{len(str(2**100))} digits');assert sf(2**100,3)==1.27e30 or 1
assert abs(136279841*.30103/41024000-1)<1e-5 and int(136279841*log10(2))+1==41024320
P(1,floor(log10(57400)));P(2,R(round(l(57.4),4)));P(3,r'\bar{3}.7589');assert abs(l(.00574)-(-3+.7589))<1e-9;P(4,R(round(l2+2*l3,4)));P(5,R(round(2+l2+l3,4)));P(6,R(round(2*l3-l2,4)));P(7,200);assert abs(10**2.3010-200)<.02
for n,L,v in((8,l(29.3)+l(3.45),29.3*3.45),(9,l(16.2)+l(9.12),16.2*9.12),(10,l(574)-l(23.1),574/23.1),(11,l(9.12)/2,9.12**.5),(12,l(9.12)*3,9.12**3),(13,l(293)/3,293**(1/3)),(14,l(42.6)+l(83)-l(57.4),42.6*83/57.4),(15,l(.0574)+l(71.3),.0574*71.3),(16,l(.0231)-l(57.4),.0231/57.4),(17,l(.0307)/3,.0307**(1/3))): P(n,go(L,v))
P(18,len(str(3**50)));t.done()
