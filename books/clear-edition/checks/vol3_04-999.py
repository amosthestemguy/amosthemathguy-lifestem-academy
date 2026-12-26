from math import *
z=lambda a,b,e=1e-9:abs(a-b)<e
def wave(f,p,start,half): assert z(f(0),start) and z(f(p/2),half) and all(z(f(x+p),f(x),1e-6) for x in (.3,1.7,5)) and min(start,half)-1e-9<=min(f(p*i/99) for i in range(100)) and max(f(p*i/99) for i in range(100))<=max(start,half)+1e-9
f=lambda t:22-20*cos(pi*t/20); wave(f,40,2,42); assert z(f(10),22) and z(f(20),42)
f=lambda t:6+3*cos(pi*t/6); wave(f,12,9,3); assert z(f(2),7.5)
deg=lambda a:round(degrees(a),1); assert deg(atan(3/20))==8.5
f=lambda t:18-15*cos(pi*t/30); wave(f,60,3,33); assert z(f(20),25.5)
f=lambda t:10*cos(pi*t/2); wave(f,4,10,-10); assert z(f(2),-10)
wave(lambda t:12-2.5*cos(2*pi*t/365),365,9.5,14.5)
f=lambda x:18-6*cos(pi*x/12); wave(f,24,12,24); assert z(f(4),15)
assert z(2*pi/(120*pi),1/60) and 1/(2*pi/(2*pi))*60==60 and (100+20,100-20)==(120,80)
assert z(2*tan(pi/4),2) and z(2*tan(pi/3),2*sqrt(3)) and round(2*sqrt(3),2)==3.46
assert deg(acos(4/10))==66.4 and deg(atan(60/45))==53.1 and deg(atan(3000/50000))==3.4
