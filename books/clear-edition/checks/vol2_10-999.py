from math import *
c=lambda x,y,d=2:abs(x-y)<=.5*10**-d+1e-9
assert 40*2**6==2560 and 40*2**8==10240 and c(log(1/6)/log(.87),12.87) and format(10**8.5,'.2e')=='3.16e+08'
assert c(28000*.86**6,11327.88) and c(log(12000/9500)/log(1.025),9.46) and c(.1*2**12,409.6) and c(round(10000*1.005**48,2)-round(10000*exp(.236),2),43.15)
assert c(log(2.5)/log(1.08/1.03),19.33) and c(log10(50),1.7,1) and c(10*log10(2),3.01) and c(40+12*log(1),40) and c(exp(40/12)-1,27.03) and c(log(110/50)/.06,13.14) and c(5730*log(.65)/log(.5),3561,0)
