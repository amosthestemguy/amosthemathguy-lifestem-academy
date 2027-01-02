# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/09-03.tex. Each near(printed, computed) recomputes a printed number.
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
near('20',20)
near('-10',-10)
near('4.0e4',4e4)
near('80',80)
near('-2.0',-2)
near('500',500)
near('0.40',.4)
near('0.40',.4)
near('-8',-8)
near('3.0',3)
near('3.0e4',3e4)
near('100',100)
near('50',50)
near('16',16)
near('500',500)
near('414',180*log(10))
near('1.0e-6',1e-6)
print('09-03 ok')
