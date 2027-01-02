# every journey is worked again with east and north coordinates
from math import *
P=lambda b,d:(d*sin(radians(b)),d*cos(radians(b)))
def go(*L):  # legs (bearing,distance) -> distance and bearing of the finish
    x=sum(P(*l)[0] for l in L);y=sum(P(*l)[1] for l in L);return hypot(x,y),degrees(atan2(x,y))%360
def bt(p,q):x,y=P(*q)[0]-P(*p)[0],P(*q)[1]-P(*p)[1];return hypot(x,y),degrees(atan2(x,y))%360  # q from p, both from one point
def n(v,*w):
    for a,b,t in zip(v,w[::2],w[1::2]):assert abs(a-b)<=t/2+1e-9,(v,w)
back=lambda b:(b+180)%360
assert [back(b) for b in(70,310,120,250,8)]==[250,130,300,70,188]
inn=lambda a,b:180-min(abs(a-b),360-abs(a-b))
assert (inn(40,100),inn(130,70),inn(60,150),inn(65,125),inn(35,110))==(120,120,90,120,105)
n(go((60,12),(150,5)),13,0,82.6,.1);v=go((40,10),(100,6));n(v,14,0,61.8,.1);n((back(v[1]),),241.8,.1);n(go((130,80),(70,50)),113.6,.1,107.6,.1)
n(bt((20,7),(80,8)),7.55,.01);n(bt((330,5),(30,8)),7,0);n((10*sin(radians(40))/sin(radians(105)),),6.65,.01);n(go((65,30),(125,45)),65.4,.1,102,1)
v=go((110,9),(230,7));n(v,8.19,.01,157.8,.1);n((back(v[1]),),338,1)
n(go((90,8),(180,6)),10,0,126.9,.1);n(go((30,10),(120,7)),12.2,.1);n(bt((40,15),(100,20)),18.0,.1);n(bt((70,12),(160,9)),15,0);n(bt((50,8),(170,5)),11.4,.1)
n(go((60,200),(160,150)),228,1,100.3,.1);n(bt((340,6),(40,10)),8.72,.01);n(go((80,5),(200,8)),7,0,161.8,.1);n((8*sin(radians(60))/sin(radians(70)),),7.37,.01)
n(bt((45,30),(135,40)),50,0,171.9,.1);n(go((300,20),(240,15)),30.4,.1,274.7,.1)
print('ok')
