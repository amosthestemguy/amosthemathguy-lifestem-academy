# pictures: every angle marked is drawn at its own size (quadrilateral 110,70,80,100; parallelogram 65; kite 100 and 60; regular shapes by \regp); practice 8: 75, 90, 80, x with the right side at height worked out so the top left is 80
from _ch13_15 import *
from math import sin,cos,tan,radians as r
t=T('14-08'); S=lambda n:(n-2)*180
assert isclose(2.4*sin(r(75))-(3-2.4*cos(r(75)))*tan(r(25)),float(re.search(r'\(3,([\d.]+)\)--\(75',t.t).group(1)),abs_tol=1e-3)
t.E(1,'rhombus');t.E(2,'trapezoid');t.E(3,360-260);t.E(4,65,180-65);t.E(5,(360-160)/2);t.E(6,S(5));t.E(7,S(6)/6);t.E(8,S(8),S(8)/8);t.E(9,360/5,180-360/5);t.E(10,360/40)
t.W(360/(S(6)/6))
for i,v in enumerate(['(a) parallelogram (b) trapezoid (c) kite',90,110,132,70,'True','False',360-75-90-80,S(6),S(10),S(5)/5,360/30,360/(180-140),4*36],1): t.P(i,v)
t.done()
