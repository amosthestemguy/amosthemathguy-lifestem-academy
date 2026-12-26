# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/08-06.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('50',50)
near('6.0',6)
near('8.0',8)
near('24',24)
near('339',3e-9/e0)
near('57',3e-9/e0/6,1)
near('40',40)
near('3.5e-10',40*e0)
near('8.0e5',8e5)
near('6.4e5',6.4e5)
near('150',150)
near('10',10)
near('-15',-15)
near('1.0e3',8.85e-9/e0)
near('-1.8',-200*e0*1e9)
near('6.0',6)
near('9.0',9)
print('08-06 ok')
