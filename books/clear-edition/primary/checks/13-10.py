# pictures: \bnet draws the net from the three edges (5,4,3) and (4,3,2); cube net squares: row (0..9,3) with one above and one below the second; tin net 44 by 10 with circles of radius 7; farm 4 by 2.5 squares of 100 m
from _ch13_15 import *
t=T('13-10'); S=lambda a,b,c:2*(a*b+b*c+a*c); p=F(22,7); C=lambda r,h:2*p*r*r+2*p*r*h
assert S(5,4,3)==94==2*(20+15+12)
t.E(1,S(6,4,2));t.E(2,54);t.E(3,600);t.E(4,25+80);t.E(5,C(7,10),2*p*7);t.E(6,10000,35000);t.E(7,400*250/10000);t.E(8,F(3000,10000)*4000000);t.E(9,'Perimeter','Area','Surface area','Volume');t.E(10,S(2,1,1),2)
t.W(S(30,20,10))
for i,v in enumerate([S(4,3,2),S(5,3,2),150,24,20000,4.5,20000,120*75/10000,'(a) volume (b) perimeter (c) area',24+2*(18+12),C(7,5),sqrt(96/6),500*300/10000*20,2*(15+12)],1): t.P(i,v)
t.done()
