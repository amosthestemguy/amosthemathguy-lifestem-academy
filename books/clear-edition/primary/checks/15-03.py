# pictures: \lineg plots the values in its own list; the drawn graphs use the coordinates in the text (tank 10 L each hour; walk 2 km, 20-50 level; plants A 6,8,10 and B 3,7,12; bus 80 km at 2 h, level to 3 h, 120 km at 4 h)
from _ch13_15 import *
t=T('15-03'); D=[24,28,30,32,28]; B=[5,10,25,25,20]; C=[10,20,15,30,25]
t.E(1,D[2],24);t.E(2,32-28);t.E(3,5,15,0,'March');t.E(4,sum(B));t.E(5,30);t.E(6,80);t.E(7,'stays');t.E(8,2/(20/60));t.E(9,'(a) line graph','(b) bar chart','(c) tally table');t.E(10,4,9)
t.W(12,12+20+8+16)
V=[C[2],'Tuesday to Wednesday, and Thursday to Friday',max(b-a for a,b in zip(C,C[1:])),sum(C),'No change',(8+14)/2,40-30,32,80,40,'(a) bar chart (b) line graph',300+300]
for i,v in enumerate([V[k] for k in (4,5,6,7,0,1,2,3,8,9,10,11)],1): t.P(i,v)
t.done()
