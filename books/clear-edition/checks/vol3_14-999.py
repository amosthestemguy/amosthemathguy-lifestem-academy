from math import *
t=lambda d:tan(radians(d)); s=lambda d:sin(radians(d))
assert round(sqrt(169-25)-sqrt(169-49),2)==1.05
assert (round(50*t(56),2),round(50*t(42),2),round(50*t(56)-50*t(42),1))==(74.13,45.02,29.1)
assert 12**2+16**2==400<21**2 and 12+16>21
assert sqrt(25**2-7**2)==24 and round(90*sqrt(2),1)==127.3 and hypot(48,36)==60 and 60+80-hypot(60,80)==40 and sqrt(20*45)==30
h=sqrt(900-225); assert isclose(h,15*sqrt(3)) and isclose(15*h,225*sqrt(3))
assert [round(18*t(50),1),round(200*s(48)+4,1),round(20*s(75),1),round(60/t(20)-60/t(35),1)]==[21.5,152.6,19.3,79.2]
