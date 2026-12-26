from math import *
S=lambda d:sin(radians(d));As=lambda v:degrees(asin(v))
def eq(x,y,d): assert abs(x-y)<=.5001*10**-d,(x,y)
def aas(A,B,side,v,want):            # two angles + one side -> C and the three sides
    C=180-A-B;an=dict(a=A,b=B,c=C);k=v/S(an[side]);assert C==want[0]
    for q,w in zip('abc',want[1:]): eq(k*S(an[q]),w,2)
aas(40,60,'a',10,(80,10,13.47,15.32));aas(52,61,'a',14,(67,14,15.54,16.35));aas(50,70,'c',20,(60,17.69,21.70,20));aas(40,110,'b',18,(30,12.31,18,9.58))
aas(48,70,'a',12,(62,12,15.17,14.26));aas(45,60,'c',10,(75,7.32,8.97,10));aas(55,100,'b',20,(25,16.64,20,8.58));eq(12*S(70)/S(50),14.72,2)
assert 180-40-75==65;eq(10*S(45)/S(30),10*sqrt(2),9)
def ssa(a,b,A):                      # every triangle, as (B,C,c) to tenths
    s=round(b*S(A)/a,12)
    if s>1+1e-12:return []
    B=As(min(s,1));return [(round(x,1),round(180-A-x,1),round(a*S(180-A-x)/S(A),1)) for x in sorted({round(B,6),round(180-B,6)}) if A+x<180-1e-6]
assert ssa(8,10,35)==[(45.8,99.2,13.8),(134.2,10.8,2.6)] and [t[0] for t in ssa(15,10,50)]==[30.7] and ssa(5,12,35)==[] and [t[0] for t in ssa(5,10,30)]==[90]
eq(10*S(35)/8,.7170,4);eq(10*S(50)/15,.5107,4);eq(12*S(35)/5,1.377,3)
assert [t[0] for t in ssa(9,12,35)]==[49.9,130.1] and ssa(6,14,40)==[] and [t[0] for t in ssa(12,7,65)]==[31.9] and [t[0] for t in ssa(4,8,30)]==[90]
assert ssa(8,10,40)==[(53.5,86.5,12.4),(126.5,13.5,2.9)]
ar=lambda p,q,t:p*q*S(t)/2
eq(ar(7,9,52),24.82,2);eq(ar(11,14,48),57.22,2);eq(ar(18,25,110),211.4,1);eq(ar(9,14,40),40.50,2);eq(ar(10,6,150),15,9);eq(ar(8,5,60),10*sqrt(3),9)
# added examples
import math as _m
_s=lambda d:_m.sin(_m.radians(d)); _b=9*_s(45)/7
assert round(100*_s(50)/_s(60),2)==88.46 and round(_b,4)==.9091 and round(_m.degrees(_m.asin(_b)),1)==65.4 and all(abs(60*_s(c)-30)<1e-9 for c in(30,150))
