from math import *
P=22/7;Q=3.142;S=lambda d:sin(radians(d));arc=lambda t,r,p=P:t/360*2*p*r;sec=lambda t,r,p=P:t/360*p*r*r;tri=lambda t,r:.5*r*r*S(t);seg=lambda t,r,p=P:sec(t,r,p)-tri(t,r);ch=lambda t,r:2*r*S(t/2)
e=lambda a,b,d=6:round(a,d)==b
assert e(arc(140,9)+18,40) and e(arc(135,14)+28,61) and e(tri(30,10),25) and e(tri(120,8),27.7,1) and e(seg(90,14),56) and e(sec(60,12,Q),75.41,2) and e(tri(60,12),62.35,2) and e(seg(60,12,Q),13.1,1)
assert e(tri(120,21),190.96,2) or e(220.5*.8660,190.95,2)
assert e(seg(120,21),271.0,1) and e(P*196-seg(90,14),560) and e(sec(60,7),25.67,2) and e(tri(60,7),21.22,2) and e(154-seg(60,7),149.6,1) and e(arc(60,21)+ch(60,21),43) and e(arc(90,14)+ch(90,14),41.8,1)
t=2*degrees(asin(.8));assert e(t,106.26,2) and e(sec(t,10,Q),92.74,2) and e(seg(t,10,Q),44.7,1) and e(4*seg(90,7),56)
assert e(sec(120,30,Q),942.6) and e(tri(120,30),389.7,1) and e(seg(120,30,Q),552.9,1)
# practice
assert e(arc(120,21)+42,86) and e(arc(90,7)+14,25) and [round(tri(a,r),6) for a,r in((30,6),(90,8),(150,10))]==[9,32,25] and e(seg(90,7),14) and e(seg(90,21),126)
assert e(seg(30,12,Q),1.7,1) and e(seg(60,14),17.8,1) and e(154-14,140) and e(1386-seg(120,21),1115.0,1) and e(arc(60,42)+ch(60,42),86) and e(arc(90,7)+ch(90,7),20.9,1) and e(seg(90,28),224)
assert e(ch(60,6),6) and e(seg(60,6,Q),3.3,1);t=2*degrees(acos(5/13));assert e(seg(t,13,Q),139,0)
