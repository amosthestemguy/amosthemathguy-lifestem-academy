# Chapter 2. Idea answers re-solved by hand: all word items in 02-01 to 02-04 and 02-99.
from math import isclose as c
def eq(a,b,t=.006):assert c(a,b,rel_tol=t),(a,b)
S=lambda *p:1-sum(x*x for x in p)
eq(45/150,.30);eq(S(.5,.5),.5);eq(S(.9,.1),.18);eq(S(.4,.4,.2),.64);eq(S(.6,.3,.1),.54);eq(S(1/3,1/3,1/3),.667)
eq(1500*60,90000);eq((80-50)/50*100,60);eq((9000-5400)/9000*100,40);X=lambda n:50+6*n;Y=lambda n:110+2*n;assert Y(10)-X(10)==20 and X(20)-Y(20)==20
import math;eq(9*math.exp(-1),3.31);eq(15*4,60);eq(4*800,3200);eq(16*400,6400);assert (2*25)**0+60==61
r=[(26-12)/4,(38-26)/10,(47-38)/25,(49-47)/40];assert max(r)==r[0]
eq((48-12)/48,.75);eq(90*25000-1e6,1.25e6);eq(350/500,.7);eq(240/800,.3)
print('chapter 2 ok')
