from fractions import Fraction as F
from math import lcm
# pictures: cpa 135 deg=3/8, 90 deg=2/8; 1.2/5.4=2/9, 3/5.4=5/9; 3.5/5=7/10 with 3 parts crossed; bars 1.95:1.3:1.95=3:2:3; sixths .8 of 4.8; 1.35:1.62:2.43 = 5:6:9; practice 2.1:1.4 of 4.9 = 3/7, 2/7
assert F(135,360)==F(3,8) and F(90,360)==F(2,8) and abs(1.35/5.4-1/4)<1e-9 and abs(1.62/5.4-3/10)<1e-9
assert F(3,8)+F(2,8)==F(5,8) and F(2,9)+F(5,9)==F(7,9) and F(7,10)-F(3,10)==F(2,5) and 1-F(5,8)==F(3,8)
assert F(1,2)+F(1,3)==F(5,6) and F(2,3)+F(1,6)==F(5,6) and F(5,6)-F(3,8)==F(11,24) and F(2,3)-F(1,4)==F(5,12) and F(3,4)+F(2,5)==1+F(3,20)
assert [lcm(2,3),lcm(3,6),lcm(6,8),lcm(3,4),lcm(4,5),lcm(4,10),lcm(6,8,4),lcm(4,6)]==[6,6,24,12,20,20,24,12]
assert 1-F(1,4)-F(3,10)==F(9,20) and F(5,6)+F(3,8)-F(1,4)==F(23,24) and F(1,2)+F(2,5)==F(9,10) and F(2,5)<F(1,2)
assert F(3,7)+F(2,7)==F(5,7) and F(1,2)+F(1,4)==F(3,4) and F(1,5)+F(3,5)==F(4,5) and F(6,7)-F(2,7)==F(4,7) and F(5,12)+F(1,12)==F(1,2) and F(1,3)+F(1,6)==F(1,2)
assert F(7,8)-F(1,2)==F(3,8) and F(3,5)+F(1,4)==F(17,20) and F(5,6)-F(1,4)==F(7,12) and F(2,3)+F(3,4)==1+F(5,12) and F(1,2)+F(1,3)+F(1,4)==1+F(1,12)
assert F(2,3)-F(3,7)==F(5,21) and F(3,4)-F(2,5)==F(7,20) and 1-F(1,3)-F(1,4)-F(1,6)==F(1,4)
