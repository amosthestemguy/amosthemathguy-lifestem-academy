# Chapter 4. Idea answers re-solved by hand: all word items in 04-01 to 04-06 and 04-99.
from math import isclose as c
import re
def eq(a,b,t=.006):assert c(a,b,rel_tol=t),(a,b)
eq(4*50/100,2);eq(300/6,50);eq(200/5,40);eq(7*1000/100,70)
eq((9-1)*25,200);eq(30/40*100,75);eq((38-7)/38*100,82)
# USDA soil texture rules (Soil Survey Manual), sand silt clay in percent
def tex(sa,si,cl):
    assert sa+si+cl==100
    if si+1.5*cl<15:return 'sand'
    if si+2*cl<30:return 'loamy sand'
    if (7<=cl<20 and sa>52) or (cl<7 and si<50):return 'sandy loam'
    if 7<=cl<27 and 28<=si<50 and sa<=52:return 'loam'
    if (si>=50 and 12<=cl<27) or (50<=si<80 and cl<12):return 'silt loam'
    if si>=80 and cl<12:return 'silt'
    if 20<=cl<35 and si<28 and sa>45:return 'sandy clay loam'
    if 27<=cl<40 and 20<sa<=45:return 'clay loam'
    if 27<=cl<40 and sa<=20:return 'silty clay loam'
    if cl>=35 and sa>45:return 'sandy clay'
    if cl>=40 and si>=40:return 'silty clay'
    if cl>=40:return 'clay'
for q,a in {(40,40,20):'loam',(60,10,30):'sandy clay loam',(20,65,15):'silt loam',(65,25,10):'sandy loam',(20,30,50):'clay',(90,5,5):'sand',(20,70,10):'silt loam',(33,33,34):'clay loam',(70,20,10):'sandy loam',(10,45,45):'silty clay',(10,10,80):'clay',(85,10,5):'loamy sand',(5,85,10):'silt'}.items():assert tex(*q)==a,(q,a,tex(*q))
eq(100/250*100,40);eq(150-96,54);eq(50*.10,5)
eq(800*.75,600);eq(20-13,7);eq(1000*.6,600);eq(900*.8-900*.3,450)
eq((150-60)/150*100,60);eq(6.3/8.4*100,75)
eq(2e6*.01,20000);eq(80000*.75,60000);eq(.3*40000,12000);eq(50*4*3600/1000,720);eq(1e7*.03*.4,120000)
eq(8e6*.025,200000);eq(200000*.3,60000);eq(24*.25,6);eq((1.9-7.4)/7.4*100,-74,.01)
print('chapter 4 ok')
