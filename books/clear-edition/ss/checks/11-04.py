from math import *
r=radians;s=lambda a:sin(r(a));c=lambda a:cos(r(a));R=round
assert [R(s(a),2) for a in(0,30,60,90,120,150,180,210,270,360)]==[0,.5,.87,1,.87,.5,0,-.5,-1,0]
assert [R(c(a),2) for a in(0,60,90,120,180,270,300,360)]==[1,.5,0,-.5,-1,0,.5,1]
G=range(0,361)
assert max(G,key=s)==90 and min(G,key=s)==270
def cr(f,lo=0,hi=360):
    o=[];n=36000
    for i in range(n):
        a,b=lo+(hi-lo)*i/n,lo+(hi-lo)*(i+1)/n
        if f(a)*f(b)<=0:o.append(R((a+b)/2))
    return sorted(set(o))
assert cr(lambda x:s(x)-.5)==[30,150] and cr(lambda x:c(x)+.4)==[114,246] and cr(lambda x:s(x)-c(x))==[45,225]
def ap(f):  # amplitude and period (whole degrees)
    v=[f(x/2) for x in range(0,8640)];A=R((max(v)-min(v))/2,3)
    P=next(p for p in range(2,4000) if all(abs(v[i]-v[i+p])<1e-9 for i in range(0,4000,7)));return A,P/2
assert ap(lambda x:2*s(x))==(2,360) and ap(lambda x:s(2*x))==(1,180) and ap(lambda x:4*c(3*x))==(4,120) and ap(lambda x:s(x/2))==(1,720)
mm=lambda f:(R(max(map(f,G)),6),R(min(map(f,G)),6))
assert mm(lambda x:3*c(x)+2)==(5,-1)
y=lambda x:2*s(x)+c(x);assert [R(y(a),2) for a in range(0,181,30)]==[1,1.87,2.23,2,1.23,.13,-1] and cr(y,0,180)==[153]
d=lambda t:3+1.5*s(30*t);assert R(max(d(i/10) for i in range(120)),6)==4.5 and R(min(d(i/10) for i in range(120)),6)==1.5 and max(range(12),key=d)==3 and ap(lambda x:s(x))[1]/30==12
# practice
assert mm(c)[0]==1 and cr(c)==[90,270] and s(270)==-1 and ap(s)[1]==360 and ap(lambda x:3*c(x))[0]==3 and ap(lambda x:c(2*x))[1]==180 and ap(lambda x:5*s(4*x))==(5,90) and ap(lambda x:c(x/3))[1]==1080
assert cr(lambda x:c(x)-.5)==[60,300] and cr(lambda x:s(x)+.5)==[210,330] and mm(lambda x:2*s(x)+1)==(3,-1) and mm(lambda x:5-2*c(x))==(7,3)
assert [x for x in G if s(x)>.5+1e-12]==list(range(31,150)) and sum(abs(s(3*x)-1)<1e-12 for x in G)==3 and ap(lambda x:3*s(2*x))==(3,180)
f=lambda x:3*s(x)-c(x);assert [R(f(a),2) for a in(0,60,90,180)]==[-1,2.1,3,1] and cr(f,0,90)==[18] and mm(lambda x:4*c(x)-3)[1]==-7
print('ok')
