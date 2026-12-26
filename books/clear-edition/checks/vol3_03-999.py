from math import *
r=radians
assert hypot(10-2,9-3)==10 and ((2+10)/2,(3+9)/2)==(6,6)
assert round(6*cos(2*pi/3),9)==-3 and abs(6*sin(2*pi/3)-3*sqrt(3))<1e-9 and round(3*sqrt(3),2)==5.20
assert abs(4*120*2*pi/10/(2*pi)-48)<1e-9
assert hypot(12,5)==13 and hypot(15,21)>25 and round(hypot(15,21),1)==25.8
t=2*pi/6; assert abs(.5*64*t-32*pi/3)<1e-9 and round(32*pi/3,2)==33.51 and abs(8*t-8*pi/3)<1e-9 and round(8*pi/3,2)==8.38
assert abs(9*2*pi*20/60-6*pi)<1e-9 and round(6*pi,2)==18.85 and abs(.5*144*r(150)-60*pi)<1e-9 and round(60*pi,2)==188.50
assert round(1*10*2*pi,2)==62.83 and abs(22+20*sin(r(30))-32)<1e-9 and round(5000*sin(r(12)),-1)==1040
assert 8/100==2/25 and round(hypot(100,8),2)==100.32 and round(30/tan(r(40)),2)==35.75
