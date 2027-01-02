from sympy import *
R=Rational; r=lambda d:R(d)*pi/180; g=lambda t:t*180/pi
assert [r(150),r(90),r(-300),g(7*pi/4),g(pi/6)]==[5*pi/6,pi/2,-5*pi/3,315,30] and round(float(g(3)),1)==171.9
assert (-100+360,-100-360,30+360,30-360)==(260,-460,390,-330) and 19*pi/4-4*pi==3*pi/4
def ref(d):
    d%=360; q=d//90+1; return q,[d,180-d,d-180,360-d][q-1]
assert [ref(210),ref(135),ref(g(5*pi/3)),ref(g(11*pi/6))]==[(3,30),(2,45),(4,60),(4,30)]
assert 8*r(135)==6*pi and round(float(6*pi),2)==18.85 and 5*2==10 and 9*r(120)==6*pi and R(81,2)*r(120)==27*pi and R(15,6)==R(5,2)
assert R(3,10)*5*2*pi==3*pi and round(float(3*pi),2)==9.42 and 2*pi/60==pi/30 and 13*200*2*pi==5200*pi and round(float(5200*pi))==16336
# practice
assert [r(270),r(225),r(-60),g(2*pi/3),g(7*pi/6)]==[3*pi/2,5*pi/4,-pi/3,120,210] and round(float(g(2)),1)==114.6
assert (75+360,75-360)==(435,-285) and 17*pi/3-4*pi==5*pi/3 and [ref(240),ref(150),ref(315)]==[(3,60),(2,30),(4,45)]
assert 12*r(60)==4*pi and round(float(4*pi),2)==12.57 and R(36,2)*pi/3==6*pi and R(28,8)==R(7,2) and 90*2*pi/60==3*pi and R(1,2)*4*2*pi==4*pi
# added examples
from fractions import Fraction as _F
assert _F(40,180)==_F(2,9) and _F(5,9)*180==100 and 900%360==180
