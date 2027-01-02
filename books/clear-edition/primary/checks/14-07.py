# pictures: triangles are built from their sides or angles with the sine rule; labels show the same numbers
from _ch13_15 import *
from math import atan,degrees
t=T('14-07')
D=lambda p,q:hypot(p[0]-q[0],p[1]-q[1])
a,b,c=(8,0),(12,0),(9.375,1.452); assert isclose(D(a,b),4) and isclose(D(b,c),3,abs_tol=1e-3) and isclose(D(a,c),2,abs_tol=1e-3)
assert isclose(hypot(1,3.873),4,abs_tol=1e-3) and isclose(degrees(atan(2)),63.43,abs_tol=.01) and isclose(degrees(atan(1.8/2.57)),35,abs_tol=.05)
assert isclose(degrees(atan(1.905/1.1)),60,abs_tol=.05) and isclose(degrees(atan(1.905/1.9)),180-134.9,abs_tol=.1)
kind=lambda *s:{1:'equilateral',2:'isosceles',3:'scalene'}[len(set(s))]
t.E(1,kind(3,3,3),kind(4,4,2),kind(2,3,4));t.E(2,'isosceles');t.E(3,'right-angled','acute-angled','obtuse-angled');t.E(4,180-110);t.E(5,180-125);t.E(6,180-140);t.E(7,(180-50)/2);t.E(8,60);t.E(9,45+65,180-(180-45-65));t.E(10,30,60,90,'right-angled');t.E(11,'no')
t.W(180-64)
for i,v in enumerate([65,70,40,kind(5,5,8),kind(6,7,9),kind(60,60,60),'obtuse-angled',70,50,45,50+70,180/6,(180-30)/3+20,180-72-36],1): t.P(i,v)
t.P(14,kind(72,36,72)); t.done()
