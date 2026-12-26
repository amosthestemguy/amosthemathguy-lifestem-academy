# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/02-04.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('2.0',g/5)
near('24',2*12)
near('2.0',10/5)
near('8.0',4*2)
near('0.63',5/8,1)
near('28',30-3*.625,1)
near('6.0',3*2)
near('9.6',.5*19.2)
near('2.0',20/9.8)
near('3800',11000-7200)
near('2.0',20/10)
near('48',4*12)
near('3.0',30/10)
near('21',7*3)
near('4.0',2*2)
near('12',6*2)
near('1.25',.5*g/4)
near('120',240/2)
near('2.0',4*.5)
near('50',50)
near('36',3*12)
print('02-04 ok')
