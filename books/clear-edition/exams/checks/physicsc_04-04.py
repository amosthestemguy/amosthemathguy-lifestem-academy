# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/04-04.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('10',10)
near('37',degrees(atan(.75)),1)
near('150000',.5*1000*400+.5*1500*100-.5*2500*100)
near('1.8',5-3.2)
near('-2.4',-2.4)
near('3.0',hypot(1.8,2.4))
near('53',degrees(atan(2.4/1.8)),1)
near('5.0',hypot(4,3))
near('6.5',.5*13)
near('9.0',9)
near('10.8',hypot(6,9))
near('180',240-60)
near('21',12*tan(pi/3),1)
near('2.8',sqrt(8))
near('15',hypot(9,12))
near('53',degrees(atan(12/9)),1)
near('1.0',.2*5)
near('9.1',10*cos(radians(25)))
near('110',160-50)
print('04-04 ok')
