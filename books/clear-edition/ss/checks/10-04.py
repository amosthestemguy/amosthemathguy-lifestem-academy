from fractions import Fraction as F
from math import *
p=F(22,7);co=lambda r,h:F(r)**2*h/3;fr=lambda R,r,h:F(h)/3*(F(R)**2+F(R)*F(r)+F(r)**2)  # in units of pi
def sub(R,r,h):x=F(r)*h/(F(R)-F(r));return co(R,x+h)-co(r,x)      # whole cone minus small cone
assert co(6,12)-co(3,6)==126==fr(6,3,6) and sub(9,3,8)==312==fr(9,3,8) and F(3*8,6)==4 and p*fr(14,7,12)==4312 and p*fr(21,14,30)==29260 and 21**2+21*14+14**2==931
assert round(84*3/31,2)==8.13 and hypot(8,6)==10 and 16*10==160 and 160+121+25==306 and 480-60==420 and 144*10/3-36*5/3==420 and 6/3*(100+40+16)==312
assert (1-F(1,8))/F(1,8)==7 and 540-540*F(5,15)**3==520
b=3.142*float(fr(15,10,24));assert round(b,-1)==11940 and ceil(200/(b/1000))==17 and round(200/11.94,2)==16.75
assert F(6,3)*(16+8+4)==56  # the papyrus
# the picture of the pyramid frustum: top edge 3.28 = 0.4 of the bottom edge 8.2, as 4 is of 10
assert round(3.28/8.2,9)==.4
# practice
assert co(6,9)-co(2,3)==104 and fr(10,5,6)==350 and fr(8,2,9)==252 and p*fr(7,F(7,2),6)==539 and F(4*9,6)==6 and hypot(12,5)==13 and 13*13==169 and 169+81+16==266
assert F(5,3)*(64+16+4)==140 and 81*12/3-9*4/3==312 and 240*7/8==210 and F(5,20)**3==F(1,64) and fr(4,2,9)==84 and fr(6,3,4)==84 and hypot(4,3)==5
assert p*fr(F(21,2),7,24)==5852 and hypot(16,12)==20 and p*28*20==1760 and 810*(1-F(8,27))==570
