from fractions import Fraction as F
from math import *
p=F(22,7);arc=lambda t,r,p=p:F(t)/360*2*p*F(r);sec=lambda t,r,p=p:F(t)/360*p*F(r)**2
assert arc(90,7)==11 and arc(120,21)==44 and arc(300,F(21,2))==55 and sec(45,14)==77 and sec(150,6,1)==15 and round(15*3.142,1)==47.1 and .5*5*12==30
assert arc(45,14)==11 and sec(120,21)==462 and arc(60,21)==22 and arc(90,14)+28==50 and arc(60,21)+42==64
assert F(216,360)*10==6 and 100-36==64 and F(288,360)*15==12 and 225-144==81 and round(F(1,3)*p*144*9)==1358 and F(7,21)*360==120 and sec(120,21)==p*7*21==462
assert round(3.142*225/8,1)==88.4 and round(2*3.142*15/8,1)==11.8
# practice
assert [arc(90,21),arc(135,14),sec(90,7),sec(40,21),sec(80,9,1),sec(270,14)]==[33,33,F(77,2),154,18,462] and round(float(arc(72,10,F(3142,1000))),1)==12.6 and .5*18*11==99
assert arc(60,21)==22 and sec(45,14)==77 and arc(270,7)==33 and arc(60,21)+42==64 and arc(180,F(7,2))+7==18 and arc(45,14)+28==39
assert F(120,360)*12==4 and F(1008,3600)*25==7 and 625-49==24**2 and F(216,360)*5==3 and F(1,3)*9*4==12 and sec(60,12,1)==24
