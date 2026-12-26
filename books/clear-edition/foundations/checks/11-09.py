# pictures, names and proofs (checked by eye): ex 1, 2, 5; practice 7 to 10, 14
from _g11 import *
t=T('topics/11-09'); t.ex(1);t.ex(2); assert abs(hypot(4.286,4.199)-6)<.01 and abs(hypot(7-4.286,4.199)-5)<.01; t.ex(3,180-50-60); assert 3+4<8; t.ex(4); t.ex(5); assert abs(2*1.2*sin(radians(25))-1.014)<.001
t.ex(6,isqrt(5**2-4**2)); t.ex(7,3); t.ex(8,3*3+4*4,4*4+2*2); t.ex(9,F(314,100)*16/4); t.world(4); assert 5**2-3**2==4**2
A,B,C=sss(5,6,8); assert C==max(A,B,C)                 # biggest angle is between the 5 and 6 sides
assert abs(sss(6,8,10)[2]-90)<1e-9 and 2+5<9; bc=sqrt(36+36-2*36*cos(radians(60)))
t.ans([[5,6],90,[7,9] and 'No',bc,hypot(5,12),180-40-75,'equal','radius 4','perpendicular bisector','5 cm',isqrt(13**2-12**2),[36,64,100] and 'Yes',F(22,7)*49,'perpendicular bisector']); assert 36+64==100
