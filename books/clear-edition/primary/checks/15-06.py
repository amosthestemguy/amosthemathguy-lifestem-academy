# pictures: cards show the ordered numbers; dots and bars drawn at their values; mean line at 10
from _ch13_15 import *
from statistics import median,multimode
t=T('15-06'); R=lambda a:max(a)-min(a)
t.E(1,median([7,3,9,5,4]));t.E(2,median([8,2,6,5,12,9]));t.E(3,multimode([4,5,3,5,6,5,4])[0]);assert multimode([2,3,3,5,7,7,8])==[3,7];t.E(4,'3 and 7','no mode')
t.E(5,R([31,27,24,33,29]));t.E(6,23);p=[0]*3+[1]*5+[2]*4+[3]*2+[4];assert len(p)==15 and multimode(p)==[1] and median(p)==1;t.E(7,1,R(p));t.E(8,20-11)
m=[2,3,3,4,38];t.E(9,38,sum(m)/5,median(m));t.E(10,sum(m[:4])/4,median(m[:4]))
w=[15,14,19,14,16,13,35];t.W(median(w),multimode(w)[0],35)
q=[7]*2+[8]*6+[9]*4+[10]*3
for i,v in enumerate([median([9,2,7,4,5]),median([3,5,8,10,14,20]),6,33,4,1.3,18,'1 and 3',80,median([21,23,22,80,24]),multimode(q)[0],10,18-8,24-13],1): t.P(i,v)
t.P(5,8);t.P(11,R(q));t.P(14,11-3);assert isclose(median([1.5,.9,2.1,1.1]),1.3);t.done()
