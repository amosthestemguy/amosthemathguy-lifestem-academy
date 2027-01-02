from math import *
z=lambda a,b:abs(a-b)<1e-8
R=lambda v,a:v*v*sin(2*radians(a))/9.8
def only(f,v,lo,hi,ans):  # ans = all the times when f=v
    assert all(z(f(a),v) for a in ans)
    n=30000; S=[lo+(hi-lo)*(i+.37)/n for i in range(n)]
    assert sum((f(a)-v)*(f(b)-v)<0 for a,b in zip(S,S[1:]))==len(ans)
assert round(R(20,30),1)==35.3 and max(range(1,90),key=lambda a:R(20,a))==45
only(lambda t:22-20*cos(pi*t/4),32,0,8,[8/3,16/3]); assert (round(8/3,1),round(16/3,1))==(2.7,5.3)
for t in (.0011,.27,.0313): assert z(sin(880*pi*t)+sin(896*pi*t),2*sin(888*pi*t)*cos(8*pi*t))
assert (440+448)/2==444 and 448-440==8
assert z(R(28,15),40) and z(R(28,30),40*sqrt(3)) and z(R(28,60),40*sqrt(3))
only(lambda t:6+3*cos(pi*t/6),7.5,0,12,[2,10]); only(lambda t:10*cos(pi*t/2),0,0,4,[1,3]); only(lambda t:170*sin(120*pi*t),85,0,1/240,[1/720])
only(lambda t:18-15*cos(pi*t/30),25.5,0,60,[20,40]); only(lambda t:12-2.4*cos(2*pi*t/360),13.2,0,360,[120,240])
assert round(degrees(asin(sin(radians(30))/1.5)),1)==19.5 and z(50*sin(2*asin(3/5)),48)
for t in (0,.7,2): assert z(6*sin(t+pi/3),3*sin(t)+3*sqrt(3)*cos(t))
