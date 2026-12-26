# pictures draw every angle from its own number: 110/70; 40,75,65; 100,120,140; 90,80,75,115; cross at 50 and 70; parallel lines crossed at 60 (second line 1.6 sin 60 = 1.386 higher)
from _ch13_15 import *
from math import sin,radians
t=T('14-06'); assert isclose(1.6*sin(radians(60)),1.386,abs_tol=1e-3)
t.E(1,180-110);t.E(2,180-40-75);t.E(3,90-35);t.E(4,180-125);t.E(5,360-220);t.E(6,360-90-80-75);t.E(7,50,180-50);t.E(8,60);t.E(9,30,60,90);t.E(10,360-210)
t.W(35,145)
for i,v in enumerate([180-65,180-148,180-110,90-28,180-90,360-240,360/4,110,90,360/5,180/3,(360-220)/2,120/3,(180-60)/2+20],1): t.P(i,v)
t.P(8,70);t.P(14,100);t.done()
