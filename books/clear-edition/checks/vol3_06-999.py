from math import *
S=lambda d:sin(radians(d));K=lambda d:cos(radians(d))
def eq(x,y,d): assert abs(x-y)<=.5001*10**-d,(x,y)
sas=lambda a,b,t:sqrt(a*a+b*b-2*a*b*K(t))
eq(100*S(42)/S(180-65-42),70.0,1);eq(sas(5,8,80-20),7,9);eq(hypot(40,300),302.7,1);eq(degrees(atan(40/300)),7.6,1);assert 40**2+300**2==91600
y=lambda t:-5*t*t+15*t;assert y(3)==0 and y(1)>0 and 20*3==60
eq(sas(8,11,72),11.43,2);eq(10*S(62)/S(180-50-62),9.52,2);eq(30*42*S(75)/2,608.5,1)
s=(17+25+28)/2;eq(sqrt(s*(s-17)*(s-25)*(s-28)),210,9);eq(sas(36,50,70),50.6,1);eq(12*S(40),7.7,1);eq(12*K(40),9.2,1)
eq(250*S(60),216.5,1);eq(250*K(60),125,9);eq(hypot(8,3),8.54,2);eq(degrees(atan(3/8)),20.6,1);assert hypot(30,40)==50;eq(degrees(atan(4/3)),53.1,1)
assert 40*2.5-16*2.5**2==0 and 20*2.5==50 and 25-20*cos(0)==5 and max(25-20*cos(t/100) for t in range(629))-45<1e-9 and 25-20*cos(pi)==45
eq(1+cos(pi/2),(1+1)/2,9);eq(1+cos(3*pi/2),1,9)
