# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/07-01.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('20',20)
near('0.31',2*pi/20)
near('3.2',20/(2*pi))
near('1.4',.8*sqrt(3))
near('0.63',.2*pi)
near('5060',2*pi*sqrt(RE**3/(G*ME)))
near('84',2*pi*sqrt(RE**3/(G*ME))/60,1)
near('50',4*pi**2/.79)
near('67',600*2.1**2/(4*pi**2),1)
near('55',600*2.1**2/(4*pi**2)-12,1)
near('1.3',2*pi*.2)
near('20',20)
near('3.0',3)
near('0.33',1/3)
near('158',16*pi**2)
near('6.0',6)
near('1.0',2*pi/6)
near('1.3',2*pi*.2)
near('2.4',2.4)
near('-1.0',-1)
near('10',10)
near('1.4',sqrt(80)/(2*pi))
near('4.0',4)
print('07-01 ok')
