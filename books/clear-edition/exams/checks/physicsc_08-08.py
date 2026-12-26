# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/08-08.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('3.0e3',90/.03)
near('9.0',9)
near('1.0e3',8.85e-9/e0)
near('1.6e-5',2*e0*.01*tan(pi/18)/2e-9)
near('1.8e-3',2*k*.3e-6/3e6)
near('90',36/.4)
near('3.0',54/18)
near('1.0e3',17.7e-9/(2*e0))
near('4.4e-7',5e4*e0)
near('200',800/4)
near('180',36/.2)
near('4.8e10',500*qe/mp)
print('08-08 ok')
