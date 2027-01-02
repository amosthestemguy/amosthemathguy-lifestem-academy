from math import *
Cd=lambda d:cos(radians(d));Ac=lambda v:degrees(acos(v))
def eq(x,y,d): assert abs(x-y)<=.5001*10**-d,(x,y)
sas=lambda a,b,C:sqrt(a*a+b*b-2*a*b*Cd(C)); ang=lambda a,b,c:Ac((a*a+b*b-c*c)/(2*a*b))   # angle across from c
def heron(a,b,c): s=(a+b+c)/2;return sqrt(s*(s-a)*(s-b)*(s-c))
eq(sas(5,8,60),7,9);eq(sas(6,10,45)**2,51.15,2);eq(sas(6,10,45),7.15,2);eq(sas(6,9,110)**2,153.94,2);eq(sas(6,9,110),12.41,2)
c=sas(7,10,80);eq(c*c,124.69,2);eq(c,11.17,2);eq(ang(10,c,7),38.1,1);eq(ang(7,c,10),61.9,1);eq(degrees(asin(7*sin(radians(80))/11.17)),38.1,1)
eq(ang(7,9,12),96.4,1);assert 49+81-144==-14 and 2*7*9==126;eq(ang(5,6,4),41.4,1);eq(ang(3,5,7),120,9)
eq(heron(13,14,15),84,9);eq(heron(5,6,7),6*sqrt(6),9);eq(6*sqrt(6),14.70,2);eq(heron(7,9,12),14*sqrt(5),9);eq(14*sqrt(5),31.30,2)
eq(sas(3,4,90),5,9);eq(sas(5,3,120),7,9);eq(sas(8,11,72),11.43,2);eq(sas(7,12,40),8.02,2)
c=sas(9,12,50);eq(c,9.3,1);eq(ang(12,c,9),48.0,1);eq(ang(9,c,12),82.0,1)
eq(Cd(ang(5,6,7)),.2,9);eq(ang(5,6,7),78.5,1);eq(ang(7,8,13),120,9);eq(ang(9,10,17),126.9,1);eq(ang(7,8,6),46.6,1);eq(ang(5,12,13),90,9)
eq(heron(3,4,5),6,9);eq(heron(9,10,17),36,9);eq(heron(10,13,13),60,9);eq(heron(8,8,8),16*sqrt(3),9)
# added examples
import math as _m
assert round(9+25-30*_m.cos(_m.pi/3),9)==19 and round(19**.5,2)==4.36 and (4+9-36,2*2*3)==(-23,12) and 80*40*30*10==960000 and round(960000**.5,1)==979.8
