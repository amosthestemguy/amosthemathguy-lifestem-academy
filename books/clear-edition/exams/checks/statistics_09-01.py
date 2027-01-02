# Checks exams/statistics/09-01.tex: every number is computed again from the data in the problem, then compared with the printed text.
# Letters of the right choices, in order: DACBDBAC. Idea questions (no number) were solved again by hand.
from _apstat import *
topic('exams/statistics/09-01.tex')
X=[1,2,2,3,4,4,5,6,6,7,8];Y=[52,55,60,61,66,63,72,70,78,79,85];a,b,r=linreg(X,Y)
# picture or table drawn from the data: scat(X,Y,(0,9,3),(50,90,10),'Study (h)','Score',w=4.2,h=2.6)
X2=[1,2,3,4,5,6,7,8,9];Y2=[4,9,13,15,16,15,13,9,4]
# picture or table drawn from the data: scat(X2,Y2,(0,10,2),(0,20,5),'Age (tens of years)','Growth (cm)',w=4.2,h=2.4)
import random
def cloud(rho,seed,n=22):
    random.seed(seed);x=[random.gauss(0,1) for _ in range(n)];y=[rho*u+sqrt(1-rho*rho)*random.gauss(0,1) for u in x]
    x=[round(5+1.8*u/max(map(abs,x))*2,1) for u in x];q=max(map(abs,y));y=[round(5+4*v/q,1) for v in y];return x,y
def pick(t,rho):
    for sd_ in range(4000):
        x,y=cloud(rho,sd_)
        if abs(linreg(x,y)[2]-t)<.004:return x,y
c1,c2,c3=pick(.95,.95),pick(-.6,-.6),pick(0,0)
g=lambda c:scat(c[0],c[1],(0,10,5),(0,10,5),'','',w=2.5,h=2.0)
# picture or table drawn from the data: g(c1)
# picture or table drawn from the data: g(c2)
# picture or table drawn from the data: g(c3)
chk(r,'3','0.973')
r2=linreg(X2,Y2)[2]
chk(abs(r2),'0','0')
WX=[0,500,1000,1500,2000,2500,3000];WY=[29,26,23,19,17,13,10];wr=linreg(WX,WY)[2]
chk(lst(WY),'','29, 26, 23, 19, 17, 13, 10')
chk(wr,'3','-0.999')
q=linreg([1,2,3,4,5],[3,5,4,8,9])[2];q2=linreg([10,20,30,40],[8,6,5,1])[2]
chk(q,'3','0.916')
chk(q2,'3','-0.965')
hx=[2,3,3,4,5,6,6,7,8,9];hy=[34,30,31,28,27,22,24,20,17,14];hr=linreg(hx,hy)[2]
# picture or table drawn from the data: scat(hx,hy,(0,10,2),(10,40,10),'Age','Price',w=3.8,h=2.2)
chk(hr,'2','-0.99')
print('ok')
