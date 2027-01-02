# pictures: circles labelled with radius or diameter; the unrolled string in the first box is 9.42 long for d = 3 (3.14 x 3); the wheel moves 3.14 diameters
from _ch13_15 import *
t=T('13-06'); p=F(22,7); q=F(314,100)
assert q*3==F(942,100) and abs(3.64-.5-3.14)<1e-9
t.E(1,14);t.E(2,15);t.E(3,'center','radius','diameter');t.E(4,p*14);t.E(5,q*10);t.E(6,p*21);t.E(7,q*10);t.E(8,p*14/2+14);t.E(9,p*70,p*70/100);t.E(10,1100/(p*70/100));t.E(11,132/p/2)
t.W(q*120)
for i,v in enumerate([18,8,15,'Circumference',p*28,q*20,p*7,p*98,p*28/2+28,q*2,88/p/2,p*35*10/100,660/(p*70/100)],1): t.P(i,v)
assert F(223,71)<pi<p; t.done()
