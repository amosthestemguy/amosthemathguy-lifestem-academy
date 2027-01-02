from math import *
r=radians; s=lambda d:sin(r(d)); c=lambda d:cos(r(d)); L=lambda h,a:isqrt(h*h-a*a)
assert L(5,3)==4 and 12**2+5**2==13**2
assert isclose(s(30),.5) and isclose(c(30),sqrt(3)/2) and isclose(s(45),sqrt(2)/2) and isclose(c(45),sqrt(2)/2)
assert [round(18*s(40),1),round(30*c(27),1),round(12/c(65),1),round(24/s(52),1),round(20*s(40),2),round(20*c(40),2)]==[11.6,26.7,28.4,30.5,12.86,15.32]
assert [round(degrees(asin(8/17)),1),round(degrees(acos(5/9)),1),round(degrees(asin(.5)))]==[28.1,56.3,30]
assert isclose(s(35),c(55)) and isclose(s(70),c(20)) and isclose(s(2*30),c(30))
# practice
assert 6/10==3/5 and 8*8+15*15==17*17 and 7*7+24*24==25*25 and isclose(c(60),.5)
assert [round(v,1) for v in (16*s(25),22*c(48),9/s(33),4/c(71))]==[6.8,14.7,16.5,12.3]
assert (round(6*s(12),2),round(6*c(12),2))==(1.25,5.87) and round(150*s(55),2)==122.87
assert [round(degrees(asin(7/12)),1),round(degrees(acos(11/15)),1)]==[35.7,42.8] and isclose(c(63),s(27)) and isclose(s(42),c(48))
# Added examples (numbers above are from before they were added):
assert L(41,9)==40 and round(10*s(75),1)==9.7 and round(10*c(75),1)==2.6
