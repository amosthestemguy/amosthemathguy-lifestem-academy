from math import *
from fractions import Fraction as Q
c=lambda a,b:abs(a-b)<1e-9
S=lambda d:sin(radians(d));C=lambda d:cos(radians(d))
assert c(radians(150),5*pi/6) and c(degrees(2*pi/3),120) and 6*1.5==9 and .5*36*1.5==27
y=lambda x:3*S(2*x);assert max(y(x) for x in range(361))==3 and all(c(y(x),y(x+180)) for x in range(360)) and not c(y(20),y(20+90))
assert c(S(75),(sqrt(6)+sqrt(2))/4);A=asin(3/5);assert c(sin(2*A),24/25) and c(cos(2*A),7/25)
sol=lambda f,hi:[x for x in range(hi+1) if c(f(x),0)]
assert sol(lambda x:C(2*x)-.5,360)==[30,150,210,330] and sol(lambda x:2*C(x)**2+3*S(x)-3,180)==[30,90,150]
assert c(degrees(3*pi/4),135) and c(radians(210),7*pi/6) and Q(40,25)==Q('1.6') and 5*1.6==8
y=lambda x:4*C(3*x);assert max(y(x) for x in range(361))==4 and all(c(y(x),y(x+120)) for x in range(240)) and c(C(75),(sqrt(6)-sqrt(2))/4)
A=acos(5/13);assert c(sin(2*A),120/169) and c(sin(asin(4/5)+acos(12/13)),63/65)
assert sol(lambda x:S(2*x)-sqrt(3)/2,180)==[30,60] and sol(lambda x:C(2*x)-S(x),360)==[30,150,270]
print('ok')
