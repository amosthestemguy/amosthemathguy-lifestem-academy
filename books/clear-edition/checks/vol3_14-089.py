from math import *
from fractions import Fraction as F
t=lambda d:tan(radians(d)); A=lambda o,a:round(degrees(atan2(o,a)),1); L=lambda c,a:isqrt(c*c-a*a)
assert L(25,7)==24 and F(8,L(17,8))==F(8,15) and isclose(t(45),1) and isclose(t(60),sqrt(3)) and isclose(t(30),sqrt(3)/3)
assert [round(15*t(34),1),round(15*t(32),2),round(20/t(52),1)]==[10.1,9.37,15.6]
assert [A(9,12),A(8,5),A(1,12)]==[36.9,58.0,4.8]
assert [round(50*t(38),1),round(15/t(27),1),A(12,9)]==[39.1,29.4,53.1]
# practice
assert 20**2+21**2==29**2 and F(8,L(10,8))==F(4,3) and isclose(2*t(45),2)
assert [round(12*t(40),2),round(9*t(30),2),round(8*t(63),1),round(25/t(55),1),round(6/t(20),1)]==[10.07,5.2,15.7,17.5,16.5]
assert [A(1,1),A(5,3),A(2,24),round(30*t(52),1),round(40/t(18),1)]==[45,59.0,4.8,38.4,123.1]
# Added examples (numbers above are from before they were added):
assert A(7,11)==32.5 and round(20*t(35),1)==14.0 and round(20*t(35)+1.5,1)==15.5
