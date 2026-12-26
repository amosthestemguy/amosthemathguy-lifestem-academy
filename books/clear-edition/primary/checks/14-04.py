# by hand from pictures: books E M S, ball above, bag below, friend's right on your left; star column 3 row 2 = C2, tree column 1 row 3 = A3; ball D1, house B3
from _ch13_15 import *
t=T('14-04'); D='N NE E SE S SW W NW'.split(); full=dict(N='North',NE='North-East',E='East',SE='South-East',S='South',SW='South-West',W='West',NW='North-West')
turn=lambda a,d:full[D[(D.index(a)+d//45)%8]]; clk=lambda h,q:(h+3*q-1)%12+1
assert turn('N',90)=='East'
t.E(1,'Maths is between');t.E(2,'above','below');t.E(3,'left');t.E(4,clk(12,1));t.E(5,clk(12,-1));t.E(6,turn('N',180));t.E(7,turn('NE',135));t.E(8,turn('E',270));t.E(9,5);t.E(10,'C2','A3')
t.W(turn('N',135))
x=y=0;dx,dy=0,1
for _ in range(4): x+=2*dx;y+=2*dy;dx,dy=-dy,dx
assert (x,y)==(0,0)
for i,v in enumerate(['above','Ada','Ngozi',clk(12,2),clk(3,1),turn('N',90),turn('S',-90),turn('W',180),45*D.index('SW'),'right','ball D1; house B3',4+2+1,2*(3+2),8,turn('SW',135)],1): t.P(i,v)
t.done()
