from math import *
I=lambda n:(n-2)*180/n
assert 9*(14+22)/2==162 and (14+22)/2==18
assert round(hypot(36,80),1)==87.7 and round(sqrt(2*(36**2+80**2)-88.5**2),1)==86.9  # parallelogram law: the two diagonals fit
assert I(6)==120 and 360/120==3
# practice
assert I(8)==135 and 360%108 and hypot(18,24)==30 and 18*30/2==270 and 340/2-95==75
assert 12*16/2==96 and 4*hypot(6,8)==40 and 180-60==120
h=sqrt(25**2-15**2); assert h==20 and h*(30+60)/2==900 and 360/(180-144)*4==40 and (1+8-6,2+7-3)==(3,6)
