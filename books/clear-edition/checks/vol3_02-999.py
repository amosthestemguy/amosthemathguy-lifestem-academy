from math import *
t=log(5000/3000)/(12*log(1+.045/12)); assert round(t,1)==11.4 and abs(3000*(1+.045/12)**(12*t)-5000)<1e-6
k=log(7500/4800)/8; assert round(k,5)==.05579 and round(4800*exp(20*k),-1)==14650
assert round(10*log10(1e-4/1e-12),9)==80
assert round(24000*.85**5)==10649 and round(600*1.03**8)==760 and round(1500*1.01**40,2)==2233.30 and round(log(2)/.05,1)==13.9
A,B=round(1000*1.005**120,2),round(1000*1.061**10,2); assert round(A-B,2)==11.59
assert round(200*.5**(10/4),1)==35.4 and round(5730*log(.45)/log(.5))==6601 and round(-log10(1e-4),9)==4
t=log(40/70)/-.04; assert round(t,1)==14.0 and abs(20+70*exp(-.04*t)-60)<1e-9
P=lambda t:2000/(1+19*exp(-.5*t)); t=log(19)/.5; assert P(0)==100 and abs(P(t)-1000)<1e-9 and round(t,1)==5.9
