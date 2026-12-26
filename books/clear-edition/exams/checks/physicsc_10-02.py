# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/10-02.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('3.0',3)
near('6.0',6)
near('810',810)
near('270',270)
near('3.6',.5*9e-9*810*1e6,1)
near('1.2',.5*9e-9*270*1e6)
near('2.4',.5*9e-9*540*1e6)
near('3.8e10',6e-9/qe,1)
near('1.1e-5',4e5*.25/k)
near('2',2)
near('8',8)
near('3',3)
near('3.0',3)
near('450',450)
near('3',3)
near('450',450)
near('-2.0',-2)
near('0',0)
near('120',18*(10-10/3))
print('10-02 ok')
