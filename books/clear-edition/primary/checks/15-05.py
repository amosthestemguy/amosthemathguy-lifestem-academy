# pictures: towers have the number of blocks written under them; level line at the mean; bar 7+9+4+12 drawn to scale; heights 130 and 140 to scale
from _ch13_15 import *
t=T('15-05'); m=lambda *a:F(sum(F(str(x)) for x in a),len(a))
assert m(2,6,4)==4
t.E(1,m(3,5,4,8));t.E(2,m(6,0,4,7,3));t.E(3,m(2.5,3,4.1));t.E(4,54);t.E(5,40);t.E(6,32-20);t.E(7,180-55-72);t.E(8,F(520+140,5));t.E(9,F(40,4));t.E(10,F(0*2+3+8+3,10))
t.W(m(14,9,22,17,8))
for i,v in enumerate([m(1,7,4),25,m(5,0,7,8),m(12,15,11,14,18),1.5,42,21-13,40-27,90,F(27+13,4),F(66-16,5),F(6+20+15,10),10,F(320+555,25)],1): t.P(i,v)
t.done()
