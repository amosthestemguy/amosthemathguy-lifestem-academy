from _c14 import *
t=T('02-05');E,P=t.E,t.P
# every bar is drawn to scale from its number by code; dashed bars are the missing parts below
E(1,24+18);E(2,50-32);E(3,95-(30+25));E(4,45-28);E(5,36+14);E(6,520-465);E(7,'7,150');assert 8400-1250==7150;E(8,35-12,35+35-12);E(9,80-25-38)
sd=lambda s,d:((s-d)//2,(s+d)//2)
a,b=sd(60,10);assert a+b==60 and b-a==10;E(10,a,b);t.W(640-275,640-275-275)
P(1,37+45);P(2,75-48);P(3,64-39);P(4,26+17);P(5,60-43);P(6,18-9);P(7,124+38);P(8,32-27);P(9,450+450-120);P(10,200-75-60);P(11,*sd(50,8));P(12,sd(96,14)[1]);assert sum(sd(96,14))==96;t.done()
