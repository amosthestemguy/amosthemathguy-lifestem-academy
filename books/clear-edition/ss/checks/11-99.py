from math import *
S=lambda d:sin(radians(d));C=lambda d:cos(radians(d));T=lambda d:tan(radians(d));c=lambda a,b:abs(a-b)<1e-9
assert c(cos(atan(5/12)),12/13) and c(60/T(30),60*sqrt(3)) and c(S(200),-S(20)) and c(T(135),-1) and -130%360==230 and min(5*C(x) for x in range(361))==-5
r=[asin(.4),pi-asin(.4)];assert all(0<x<2*pi and c(sin(x),.4) for x in r) and len(r)==2
assert c(10*S(45)/S(30),10*sqrt(2)) and c(sqrt(9+64-48*C(60)),7) and c(.5*3*8*S(60),6*sqrt(3)) and (72+180)%360==252 and hypot(8,15)==17
assert 58-32==26;BT=40*S(32)/S(26);assert round(BT,1)==48.4 and round(BT*S(58),1)==41.0 and c(BT*S(58)/T(32)-BT*S(58)/T(58),40)
assert [round(2*S(x)+1,1) for x in range(0,181,30)]==[1,2,2.7,3,2.7,2,1] and round(degrees(asin(.75)))==49 and [x for x in range(361) if c(2*S(x)+1,0)]==[210,330]
PR=sqrt(49+81-126*C(110));assert round(PR,1)==13.2 and round(31.5*S(110),1)==29.6 and round(degrees(asin(9*S(110)/PR)),1)==40.0
x=20*S(50)+30*S(140);y=20*C(50)+30*C(140);assert round(hypot(x,y),1)==36.1 and c(hypot(x,y)**2,1300) and round(degrees(atan2(x,y)))==106 and 106+180==286
print('ok')  # B1(a), B2(b) are drawings
