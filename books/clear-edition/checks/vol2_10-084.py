from math import *
c=lambda x,y,d=9:abs(x-y)<=.5*10**-d+1e-9
L=lambda b,x:log(x)/log(b)
assert c(L(6,2)+L(6,18),2) and c(L(3,54)-L(3,2),3) and c(L(5,25**3),6) and c(2*log10(5)+log10(4),2) and c(log(e**7),7)
for x,y,z in((2.3,5.1,.7),(9.,.4,3.3)):
  assert c(L(4,x**3*y/z),3*L(4,x)+L(4,y)-L(4,z)) and c(log10(5*x*x/y),log10(5)+2*log10(x)-log10(y)) and c(L(2,8*x**5),3+5*L(2,x)) and c(log(sqrt(x)/(y*z)),.5*log(x)-log(y)-log(z))
  assert c(2*log10(x)+3*log10(y)-log10(z),log10(x*x*y**3/z)) and c(L(3,x)-L(3,y)-4*L(3,z),L(3,x/(y*z**4)))
  assert c(L(5,x*x/25),2*L(5,x)-2) and c(log(x**4*sqrt(y)/z),4*log(x)+.5*log(y)-log(z)) and c(L(4,x)+5*L(4,y),L(4,x*y**5)) and c(3*log(x)-log(y)-log(z),log(x**3/(y*z)))
  assert c(log(200*exp(.3*x)),log(200)+.3*x)
assert c(log(12)-2*log(2),log(3)) and c(2*.301+.477,1.079) and c(log10(12),1.079,3) and c(L(7,50),2.010,3) and c(L(5,89),2.789,3) and c(log10(21),1.322,3)
assert c(L(2,8)+L(2,4),5) and c(L(12,3)+L(12,48),2) and c(L(2,80)-L(2,5),4) and c(L(3,9**4),8) and c(log10(25)+2*log10(2),2)
assert c(.5*log10(36)+log10(5),log10(30)) and c(.301+2*.477,1.255) and c(log10(18),1.255,3) and c(.477-.301,.176) and c(L(3,20),2.727,3) and c(L(2,.3),-1.737,3)
# added examples
assert c(L(4,2)+L(4,32),3) and c(L(3,9/2.3**2),2-2*L(3,2.3)) and c(.5*log(2.3)+3*log(5.1),log(5.1**3*sqrt(2.3)))
assert c(L(2,32)/L(2,4),2.5) and c(L(2,32)-L(2,4),3)
