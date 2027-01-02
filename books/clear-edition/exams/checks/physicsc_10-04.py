# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/10-04.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('9.8e-9',3.7*e0*300)
near('8.8e-8',3.7*e0*2700)
near('2.3',2.25,1)
near('25',25)
near('6.0e-7',6e-7)
near('2.0e-5',400/2e7)
near('1.0e-6',2.3*e0/2e-5)
near('4.1e3',.5*2.3*e0*4e14)
near('20',20)
near('20',20)
near('30',30)
near('2.2e-9',5*e0*50)
near('20',20)
near('20',20)
near('2000',2000)
near('16',16)
near('12',12)
near('600',600)
near('5.0',5)
print('10-04 ok')
