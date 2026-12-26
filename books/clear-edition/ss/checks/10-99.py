from math import *
P=22/7;e=lambda a,b,d=6:round(a,d)==b;G=2*P*6400;S=lambda d:sin(radians(d))
assert e(150/360*2*P*21,55) and e(140/360*18,7) and e(P*10.5/3+21,32) and e(P*28**2/4-28**2/2,224) and 5**3==125 and e(P*49*2,308) and 4*27==108 and e(5/3*(36+18+9),105)
assert 9+2*3*5+18==57 and 32+13==45 and 1200/60-8==12 and e(60*50*cos(radians(60)),1500)
r=10.5;s=P*r*r/3;t=.5*r*r*S(120);assert e(s,115.5) and e(t,47.7,1) and e(s-t,67.8,1) and e(2*P*r/3+2*r*S(60),40.2,1)
assert hypot(28,21)==35 and e(P*35*35,3850) and e(P*28/3*(784+196+49)/1000,30.2,1)
v=25*12/3+2/3*125;assert e(v,round(550/3,6)) and 5*13+50==115 and e(v/25,7.3,1)
d=72/360*G/2;m=60/360*G;assert e(6400*cos(radians(60)),3200) and e(d,4023,0) and e(m,6705,0) and e((d+m)/900,11.9,1)
