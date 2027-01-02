from _c14 import *
t=T('03-05');E,P=t.E,t.P
r=lambda a,b:f'{a//b} remainder {a%b}'
rx=lambda a,b:f'{a//b}\\text{{ remainder }}{a%b}'
# groups drawn by code: 3x4+1, 3x4, 4x5, 3x6, 3x5+2, 6x8+2, 5x3, 3x4+2
assert (13//4,13%4)==(3,1);E(1,12//3);E(2,20//4);E(3,18//6);E(4,20//5);E(5,56//7);E(6,rx(17,5));E(7,rx(47,6));E(8,rx(23,4));E(9,50//8,50%8);E(10,rx(22,4),-(-22//4));E(11,6*8+5)
n=-(-45//6);t.W(45//6,45%6,n,n*6-45)
P(1,'15\\div 5=3','15\\div 3=5');P(2,r(14,4).replace('remainder','').split()[0],'remainder 2');P(3,24//6);P(4,45//9);P(5,72//8);P(6,70//10);P(7,r(23,4));P(8,r(38,7));P(9,r(65,9));P(10,36//4);P(11,60//9,60%9);P(12,-(-40//7));P(13,5*9+4)
S=[n for n in range(21,30) if n%5==2 and n%3==0];assert S==[27];P(14,27);t.done()
