# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/13-02.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('0.60',.6)
near('0.30',.3)
near('-3.0',-3)
near('6.0',6)
near('2.0',200*.1*4e-4*80*pi)
near('2.0',2)
near('11',11)
near('0.50',.5)
near('120',120)
near('12',12)
near('0.57',pi*9e-4*.2*1000)
print('13-02 ok')
