# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/09-01.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('-0.30',-k*1e-11/.3)
near('0.30',.3)
near('1.15e-13',k*qe**2/2e-15)
near('7.2e5',k*qe/2e-15)
near('-5.4e-7',-k*12e-18*5)
near('5.4e-7',k*12e-18*5)
near('5.4',4+sqrt(2))
near('-9.6e-18',-qe*60)
near('-60',-60)
near('3.3e-11',k*(46*qe)**2/1.5e-14,1)
near('0.090',k*9e-12/.9)
near('-27',-k*qe/5.3e-11,1)
near('-0.30',-.3)
near('0.090',.09)
near('-3.0e-7',-3e-7)
near('-4.0',-4)
near('10',10)
near('200',200)
print('09-01 ok')
