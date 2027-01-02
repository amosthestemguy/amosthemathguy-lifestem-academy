# pictures: \para and \tri draw base, height and slide in true scale; slanting sides: hypot(3,4)=5, hypot(8,6)=10, hypot(12,5)=13; example 6 top corner is over 8, outside the base 0 to 5
from _ch13_15 import *
t=T('13-03'); tr=lambda b,h:b*h/2
assert hypot(3,4)==5 and hypot(8,6)==10 and hypot(12,5)==13
for i,v in enumerate([6*4,9*4,7.5*6,tr(10,6),tr(8,6),tr(5,6),tr(9,5),72/9,2*36/9,tr(40,25)*200],1): t.E(i,v)
t.W(tr(3,6))
for i,v in enumerate([40,tr(8,5),tr(12,5),84,tr(14,3),tr(15,8),tr(7,5),60,96/12,54*2/9,tr(40,30),64/2,70,60/12],1): t.P(i,v)
t.P(14,2*60/12); t.done()
