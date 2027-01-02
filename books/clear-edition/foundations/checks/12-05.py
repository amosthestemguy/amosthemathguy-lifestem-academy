from _c12 import *
t=T('12-05');E,P=t.E,t.P;tri=lambda b,h:F(b)*F(h)/2;tz=lambda a,b,h:(F(a)+F(b))*F(h)/2
E(1,9*5);E(2,F(117,13));E(3,tri(10,6));assert 6**2+8**2==10**2;E(4,tri(8,6));E(5,tri(7,4));E(6,F(2*36,9));E(7,tz(6,10,4));E(8,F(2*45,6+9));E(9,F(2*70,7)-8);E(10,F(10*24,2))
E(11,tri(50,120));E(12,F(600*450,30*30));t.W(tri(3,8),tri('2.5',6),tri(3,8)+tri('2.5',6))
P(1,F('7.5')*6);P(2,tri(18,5));P(3,tz(7,11,5));assert 25+144==169;P(4,tri(5,12));P(5,12*5);P(6,tz(4,7,6));P(7,F(96,12));P(8,F(108,9));P(9,F(108,6)-7);P(10,F(8*15,2))
P(11,tz(120,80,50));P(12,F(500*400,2500));P(13,tri(40,25)*200);x=(F(2*104,8)-6)/2;assert tz(x,x+6,8)==104;P(14,x)
t.end()
# pictures seen: a parallelogram cut by its height and by a diagonal; heights drawn at right angles, outside the triangle in example 5
