# picture: number line 40 to 50, 47 nearer to 50
from _ch00_01 import *
t=F(1,10);h=F(1,100)
assert [rnd(47,10),rnd(83,10),rnd(462,100),rnd(3449,100),rnd(27650,1000),rnd(4867392,10**6),rnd(59960,100)]==[50,80,500,3400,28000,5000000,60000]
assert [rnd(2.346,t),rnd(14.678,h),rnd(12.96,t)]==[F('2.3'),F('14.68'),13] and 48*21==1008 and 31*29==899
def back(v,p): r=[n for n in range(v-p,v+p+1) if rnd(n,p)==v]; return min(r),max(r)
assert back(70,10)==(65,74) and back(45000,1000)==(44500,45499) and rnd(6650,1000)==7000 and rnd(48,10)*rnd(19,10)==1000
pr('topics/01-09',[rnd(64,10),rnd(35,10),rnd(231,100),rnd(850,100),rnd(996,10),rnd(8499,1000),rnd(245000,10**5),rnd(7520000,10**6),rnd(3.72,t),rnd('7.0349',h),rnd('9.996',h),rnd(498,100)+rnd(307,100)+rnd(196,100),rnd(39,10)*rnd(52,10),rnd(19,10)*rnd(395,100),[rnd(828,10),rnd(828,100)],max(n for n in range(200,500) if rnd(n,10)==350 and rnd(n,100)==300)])
