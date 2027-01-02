# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/03-01.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('3.0e5',.5*1500*400)
near('6.3',6.25,1)
near('160',50*4*.8)
near('100',25*4)
near('4.5',sqrt(20))
near('16',20-4)
near('90',60*1.5)
near('3.46',.2*20*cos(pi/6))
near('17.3',.2*20*cos(pi/6)*5)
near('5.7',sqrt(50-20*.2*cos(pi/6)*5))
near('7.1',sqrt(50))
near('180',20*9)
near('116',.5*.145*1600)
near('72.5',116/1.6)
near('100',4*25)
near('6.0',sqrt(36))
near('180',180)
near('60',40*3*.5)
near('1',6-5)
near('200',50*4)
near('5.0',sqrt(25))
near('3000',.005*90000/.15)
near('8.0',72/9)
near('0.20',8/40)
print('03-01 ok')
