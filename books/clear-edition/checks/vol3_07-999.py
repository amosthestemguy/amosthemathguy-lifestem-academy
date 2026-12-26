from math import *
p=lambda half,deep:half**2/(4*deep)
assert p(4,2)==2 and p(5,1)==6.25 and p(4,4)==1
h=lambda a,b,x:b*sqrt(1-x*x/a/a)
assert abs(h(6,4,3)-2*sqrt(3))<1e-9 and round(2*sqrt(3),2)==3.46 and abs(h(10,8,6)-6.4)<1e-9
c=sqrt(40**2-25**2);assert c*c-975<1e-9 and round(c,1)==31.2 and round(2*c,1)==62.4
assert 9**2+10**2==181<225==15**2 and round(sqrt(181),1)==13.5 and (6-3)**2+(2+2)**2==25
assert 50*(50/100)**2==12.5 and 2*sqrt(5**2-3**2)==8
a,cc=(16+4)/2,(16-4)/2;assert (a,cc,sqrt(a*a-cc*cc))==(10,6,8) and (200/2)**2==10000 and (300/2)**2-100**2==12500
assert 2*sqrt(144)==24 and 2*sqrt(144*(1+900/1600))==30
