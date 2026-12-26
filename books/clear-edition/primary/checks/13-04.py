# pictures: \trap draws bottom, top, height, slide in true scale; slanting side in example 4: hypot(3,4)=5 on both sides (17=3+11+3)
from _ch13_15 import *
t=T('13-04'); z=lambda a,b,h:(a+b)*h/2
assert z(6,4,3)==15 and hypot(3,4)==5 and 3+11+3==17
t.E(1,z(6,10,4));t.E(2,z(5,9,3));t.E(3,z(7,4,6));t.E(4,z(11,17,4));t.E(5,z(7.5,12.5,6));t.E(6,10*4/2+6*4/2);t.E(7,45*2/15);t.E(8,70*2/7-8);t.E(9,40*2/16);t.E(10,z(25,35,20)*5000)
assert z(9,6,6)==45 and z(12,8,7)==70; t.W(z(90,50,60))
for i,v in enumerate([z(7,5,4),z(12,8,5),z(3,9,6),z(10,14,10),z(9,6,5),z(2.5,5.5,4),z(6,20,12),64/16,54*2/6-7,90*2/9,z(80,40,50),z(120,80,50),z(45,75,40)*5,96*2/8/3],1): t.P(i,v)
t.P(14,16); t.done()
# practice 7: feet 5 and 9, 6+5+9=20, hypot(5,12)=13, hypot(9,12)=15
