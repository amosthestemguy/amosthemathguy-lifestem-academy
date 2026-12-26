from math import *
assert [500*2**(12/3),400*2**(360/90),80*.5**(6/3),80*.5**(18/6)]==[8000,6400,20,10]
age=lambda p,h=5730:h*log(p)/log(.5)
assert [round(age(.3)),round(age(.62)),round(log(30000/20000)/.025,1),round(log(2)/.045,1)]==[9953,3952,16.2,15.4]
assert [round(log(500/200)/3,3),round(log(.5)/12,4),round(log(8000/5000)/4,3)]==[.305,-.0578,.118]
T=lambda t:20+70*exp(-.05*t); t=log(3/7)/-.05
assert abs(T(t)-50)<1e-9 and round(t,1)==16.9 and round(T(10),1)==62.5
k=log((150-70)/(200-70))/-10; assert round(k,4)==.0486 and abs(70+130*exp(-10*k)-150)<1e-9
P=lambda t:12000/(1+9*exp(-.3*t)); t=log(1/9)/-.3
assert abs(P(0)-1200)<1e-9 and round(P(200))==12000 and abs(P(t)-6000)<1e-6 and round(t,1)==7.3
# practice
assert [100*2**(10/5),50*2**(8/4),160*.5**(15/5),.5**4]==[400,200,20,1/16]
assert [round(log(2)/.04,1),round(age(.2,6),1),round(age(.8)),round(log(3)/.05,1),round(log(.5)/8,4),round(log(900/300)/5,3)]==[17.3,13.9,1845,22.0,-.0866,.220]
T=lambda t:20+60*exp(-.1*t); t=log(20/60)/-.1; assert round(T(4),1)==60.2 and abs(T(t)-40)<1e-9 and round(t,1)==11.0
P=lambda t:800/(1+7*exp(-.2*t)); assert P(0)==100 and round(P(300))==800 and abs(P(log(7)/.2)-400)<1e-6 and round(log(7)/.2,1)==9.7
# added examples
assert .5**5==1/32 and round(log(3)/.03,1)==36.6 and 22+60*exp(0)==82
