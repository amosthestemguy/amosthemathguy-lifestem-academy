# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/11-01.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('16',16)
near('10',10)
near('15',15)
near('9.4e19',15/qe)
near('3.7e-4',5/(8.5e28*qe*1e-6))
near('1.3',3600*5/(8.5e28*qe*1e-6))
near('0.48',3e18*qe)
near('1.4e4',14400)
near('8.0',8)
near('0.30',.3)
near('28',28)
near('48',48)
near('20',20)
near('5.0e18',.8/qe)
near('5.0e6',5e6)
near('3.7e-4',5e6/(8.5e28*qe))
near('6.0',6)
near('0.96',6e15*qe*1000)
print('11-01 ok')
