from _c14 import *
t=T('04-01');E,P=t.E,t.P
F=lambda n:[d for d in range(1,n+1) if n%d==0]
L=lambda x:', '.join(map(str,x));M=lambda x:',\\ '.join(map(str,x))
# rectangles 1x12,2x6,3x4; 1x18,2x9,3x6; 1x16,2x8,4x4; 1x7; 23 in fives; grid 1-40 multiples of 4; practice 2x5,1x10, jumps of 6
assert F(12)==[1,2,3,4,6,12];E(1,M(F(18)));E(2,M(F(16)));E(3,M(F(36)));E(4,M(F(7)));assert 117%9==0;E(5,117//9,'yes');E(6,23//5,23%5,'no');E(7,M(7*k for k in range(1,6)));E(8,44);E(9,M(n for n in range(41,70) if n%9==0));E(10,24//6,'multiple');S=[n for n in range(1,50) if n%4==n%7==0];assert S==[28];E(11,28)
assert F(30)==[1,2,3,5,6,10,15,30];t.W(*[d for d in F(30) if 4<d<12])
P(1,'2\\times 5','1\\times 10');P(2,L(6*k for k in range(1,5)));P(3,L(F(20)));P(4,L(F(45)));P(5,L(F(11)));P(6,L(F(60)));P(7,L(8*k for k in range(1,6)));P(8,L(n for n in range(50,100) if n%12==0));assert 96%8==0==84%6 and 100%7;P(9,'yes');P(10,'yes');P(11,'no')
S=[n for n in range(51,70) if n%3==n%20==0];assert S==[60];P(12,60);assert [r for r in F(24) if 2<r<8]==[3,4,6];P(13,3,4,6);S=[n for n in range(21,30) if len(F(n))==3];assert S==[25];P(14,25);t.done()
