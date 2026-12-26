# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/10-01.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('4.0e-8',5e-9/(4*pi*.01))
near('4.5e3',5e-9/(4*pi*.01)/e0)
near('4.5e3',4500)
near('1.0e4',1e4)
near('-5.3e-9',-600*e0)
near('0',0)
near('360',360)
near('-2',-2)
near('7',7)
near('2.7e-5',3e6*e0)
near('6.0e5',6e5)
near('4.5e4',4e-7/e0)
print('10-01 ok')
