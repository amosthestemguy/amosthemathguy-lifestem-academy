from fractions import Fraction as F
import math
R=lambda x:math.floor(x+F(1,2))
# pictures: cpa 4 parts of 3; line 3..4 with 3 2/5 at 2/5; bars cut to scale (land 2:1.5:1.5 = 4:3:3; tank 1.8 : 4 x .9 = 100 : 4 x 50)
r=12-F(1,4)*12;assert r==9 and F(2,3)*r==6 and r-6==3
assert R(3+F(2,5))==3 and R(5+F(7,8))-R(2+F(1,3))==4 and 5+F(7,8)-2-F(1,3)==3+F(13,24) and F(3,4)*40==30
assert 60*F(5,4)==75 and 60*F(3,4)==45 and 2400*F(4,3)==3200
r=12000*F(3,4);assert r==9000 and F(2,3)*r==6000 and r/3==3000
assert F(3,5)*F(1,2)==F(3,10) and 1500/F(1,4)==6000 and 50/(F(2,3)*F(1,4))==300 and 45*F(4,5)==36 and 36*F(1,4)==9
assert 40*F(3,4)==30 and 16/F(2,5)==40 and R(7+F(3,5))==8 and R(2+F(1,4))==2 and R(4+F(5,6))+R(3+F(1,8))==8 and F(2,3)*60==40
assert 20*F(6,5)==24 and 72*F(7,12)==42 and 1500*F(7,5)==2100 and 60*F(2,3)*F(1,2)==20 and 45/F(1,3)==135 and F(3,4)*F(1,3)==F(1,4) and 45000/F(5,6)==54000 and 54/(F(3,4)*F(3,5))==120
