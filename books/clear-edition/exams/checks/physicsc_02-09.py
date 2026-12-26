# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/02-09.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('10',.5*16/.8)
near('20',sqrt(400))
near('0.942',2*pi*.15)
near('0.59',(2*pi*.15)**2/1.5)
near('27',degrees(atan(.5)),1)
near('3.6',.2*25/.9-2)
near('15.5',.2*7.8**2/.9+2)
near('3.0',sqrt(9))
near('20',sqrt(400))
near('2.2',sqrt(5))
near('0.00073',4*pi**2*60/1800**2)
near('12',36/3)
near('24',24)
near('1.0',25/25)
near('5.0',2*pi*.4/.5)
near('15',sqrt(225))
near('4.0',sqrt(16))
near('900',600+300)
near('300',600-300)
near('2.0',sqrt(4))
near('21',sqrt(450),1)
near('1.7',sqrt(3))
print('02-09 ok')
