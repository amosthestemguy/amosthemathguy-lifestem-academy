from _c12 import *
t=T('12-01');E,P=t.E,t.P
E(1,3*100);E(2,4000//1000);E(3,F(35,10));E(4,F('2.5')*1000);E(5,2*100+35);E(6,1350//1000,1350%1000)
assert 5*1000>12*250;E(7,5000,3000);E(8,5+F(3500,1000));E(9,9-1);E(10,3*F(1000,4));E(11);E(12,30+3*F(10,5));E(13,35-28)
E(14);E(15,4*300);assert '1,200' in t.ex[14][1];E(16)
sq=lambda n:sum((n-k+1)**2 for k in range(1,n+1));E(17,sq(2));E(18,4+4)
f=[2400,1850,950];t.W(sum(f),6000-sum(f))
P(1,9*100);P(2,6);P(3,7*10);P(4,2*1000+350);P(5,2*1000+250);P(6,45-4*10);P(7,7-2);P(8,2000//500);P(9,0+6*5)
P(10,32-27);t.S(11,'(a) mm (b) m (c) km');t.S(12,'(a) perimeter (b) volume (c) surface area');P(13,sq(3));P(14,4*3//2);P(15,3*3);h=128-15+40;P(16,h//100,h%100)
t.end()
# pictures seen: ruler 1 to 9; jug 3 of 4 marks; balance yam down; thermometers 36 and 30; triangle fan has 4 lines from the top, so C(4,2)=6; example 18: 4 pieces, 4 half-rectangles; examples 11, 14, 16 are words
