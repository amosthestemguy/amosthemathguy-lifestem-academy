from _c14 import *
t=T('03-07');E,P=t.E,t.P
# bars: every unit in a picture is drawn the same length by code
assert 4+3*4==16;E(1,4*5);E(2,6+5*6);E(3,27//3);u=40//5;E(4,u,4*u);assert u+4*u==40;E(5,'3,000','6,000');assert 3000+6000==9000 and 6000==2*3000
u=24//2;E(6,u,3*u);assert 3*u-u==24;u=600//4;E(7,u,5*u);assert 5*u-u==600;E(8,500-300-50);E(9,4*6-5);E(10,len([(s,p) for s in 'rgy' for p in 'ub']));t.W(14//2,14+14//2)
P(1,4*7);P(2,30//5);P(3,18//3);P(4,18);P(5,750//5);P(6,48//6);P(7,15-6+4);P(8,2000-3*400);P(9,4*5);u=56//7;P(10,u,6*u);assert 7*u==56;u=90//3;P(11,4*u);assert 3*u==90;u=70//7;P(12,4*u);assert u+2*u+4*u==70;t.done()
