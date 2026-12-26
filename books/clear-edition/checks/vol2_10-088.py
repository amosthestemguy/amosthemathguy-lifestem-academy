from math import *
c=lambda x,y,d=2:abs(x-y)<=.5*10**-d+1e-9
A=lambda P,r,n,t:P*(1+r/n)**(n*t); K=lambda P,r,t:P*exp(r*t)
T=lambda q,r,n:log(q)/(n*log(1+r/n))
assert c(A(3500,.042,4,7),4689.05) and c(A(1000,.05,1,2),1102.5) and c(A(6000,.06,12,5),8093.10) and c(K(8000,.038,12),12622)
assert c(log(2)/.05,13.86) and c(T(5/3,.06,12),8.54) and c(log(8/5)/7*100,6.71)
assert 64*.5**3==8 and c(5730*log(.3)/log(.5),9953,0) and c(12*log(.5)/log(.4),9.08)
p=lambda h:-log10(h)
assert c(p(1e-3),3) and c(p(2.9e-4),3.54) and format(10**-8.3,'.2e')=='5.01e-09' and c(10**-3/10**-6,1000)
assert c(A(2500,.04,4,3),2817.06) and c(A(900,.06,12,10),1637.46) and c(K(4000,.05,8),5967.30) and c(T(2,.065,12),10.69) and c(T(2000/1200,.055,12),9.31) and c(log(2)/.04,17.33) and c(100*log(1.5)/6,6.76)
assert .5**4==1/16 and 120*.5**3==15 and c(5730*log(.22)/log(.5),12517,0) and c(10*log(.5)/log(.4),7.56) and c(p(1e-9),9) and c(p(4e-5),4.40) and format(10**-5.6,'.2e')=='2.51e-06' and c(10**4.3/1000,20,0)
# added examples
assert c(A(2000,.06,12,3),2393.36) and c(log(3)/.08,13.73) and c(8*log(.1)/log(.5),26.58) and c(10**4.6,39811,0)
