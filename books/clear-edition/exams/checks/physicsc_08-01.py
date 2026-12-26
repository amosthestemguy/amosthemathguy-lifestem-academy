# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/08-01.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('6.0',6)
near('12',12)
near('1.0',4*.5*cos(pi/3))
near('1.5',3e4*5e-5)
near('6.0',6)
near('8.0',8)
near('0.16',5*pi*.01)
near('1.39',log(4))
near('4',4)
near('0.050',.25-.2)
near('3',3)
near('12',12)
near('-8',-8)
near('10',10)
print('08-01 ok')
