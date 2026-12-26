# every wave: period, extremes, start point measured numerically from the function in the problem
from math import *
def feat(f,p):  # p = claimed smallest period; returns (max,min)
    X=[-3+i*.0137 for i in range(900)]
    assert all(abs(f(x+p)-f(x))<1e-8 for x in X),p
    for k in range(2,9): assert max(abs(f(x+p/k)-f(x)) for x in X)>1e-3
    v=[f(p*i/7200) for i in range(7201)]; return round(max(v),4),round(min(v),4)
def chk(f,amp,p,mid=0,shift=None,g=sin,s=1):
    M,m=feat(f,p); assert abs((M-m)/2-amp)<1e-3 and abs((M+m)/2-mid)<1e-3
    if shift is not None: assert all(abs(f(x)-(s*amp*g(2*pi/p*(x-shift))+mid))<1e-9 for x in (0,.3,1.1,2.7))
# examples 1-4
chk(lambda x:3*sin(2*x),3,pi); chk(lambda x:4*cos(3*x),4,2*pi/3); chk(lambda x:5*sin(x/2),5,4*pi); chk(lambda x:-2*cos(pi*x),2,2)
# 5-8 and practice 9-11: the five points
def pts(f,L): assert all(abs(f(x*pi)-y)<1e-9 for x,y in L)
pts(lambda x:3*sin(x),[(0,0),(.5,3),(1,0),(1.5,-3),(2,0)]); pts(lambda x:sin(2*x),[(0,0),(.25,1),(.5,0),(.75,-1),(1,0)])
pts(lambda x:2*cos(x/2),[(0,2),(1,0),(2,-2),(3,0),(4,2)]); pts(lambda x:-2*cos(x)+1,[(0,-1),(.5,1),(1,3),(1.5,1),(2,-1)])
pts(lambda x:2*sin(x),[(0,0),(.5,2),(1,0),(1.5,-2),(2,0)]); pts(lambda x:3*cos(2*x),[(0,3),(.25,0),(.5,-3),(.75,0),(1,3)])
pts(lambda x:-sin(x)+2,[(0,2),(.5,1),(1,2),(1.5,3),(2,2)])
# 9-12
chk(lambda x:5*sin(2*x-pi/2)+1,5,pi,1,pi/4); chk(lambda x:-2*cos(x-pi/4)+1,2,2*pi,1,pi/4,cos,-1)
chk(lambda x:4*sin(2*x-pi),4,pi,0,pi/2); chk(lambda x:3*cos(pi*x+pi)-4,3,2,-4,-1,cos)
# 13-16: the written equations have the required features
chk(lambda x:4*sin(2*x)-2,4,pi,-2); chk(lambda x:3*cos(x/2)-1,3,4*pi,-1); chk(lambda x:3*sin(2*x)+2,3,pi,2,0)
f=lambda x:7*cos(pi/6*(x-2))+4; chk(f,7,12,4); assert abs(f(2)-11)<1e-9 and abs(f(8)+3)<1e-9
# practice
chk(lambda x:4*sin(x),4,2*pi); chk(lambda x:sin(3*x),1,2*pi/3); chk(lambda x:-6*cos(x/3),6,6*pi); chk(lambda x:.5*sin(pi*x/2),.5,4)
assert feat(lambda x:cos(x)+2,2*pi)==(3,1) and feat(lambda x:-5*sin(x)-1,2*pi)==(4,-6)
chk(lambda x:sin(3*x-pi/2),1,2*pi/3,0,pi/6); chk(lambda x:cos(2*x+pi),1,pi,0,-pi/2,cos)
chk(lambda x:3*sin(4*x-pi)-2,3,pi/2,-2,pi/4); assert feat(lambda x:3*sin(4*x-pi)-2,pi/2)==(1,-5)
chk(lambda x:5*sin(x/2)-2,5,4*pi,-2); g=lambda x:4*cos(pi*x/3)+6; assert feat(g,6)==(10,2) and g(0)==10 and abs(g(3)-2)<1e-9
# 15, 16: graphs are drawn from 4 sin(x/2) and 2 cos 2x - 1, the answers given
# added examples
import math as _m
_f=lambda t:3*_m.cos(_m.pi*t/6)+6; _g=[-4*_m.cos(3*k/1000)+1 for k in range(6284)]
assert [round(_f(t),9) for t in(0,6,12,3)]==[9,3,9,6] and round(max(_g),3)==5 and round(min(_g),3)==-3 and all(abs(_m.sin(4*(t+_m.pi/2))-_m.sin(4*t))<1e-9 for t in(.1,.9,2))
