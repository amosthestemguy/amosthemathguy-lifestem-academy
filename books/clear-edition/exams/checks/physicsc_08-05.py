# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/08-05.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('1.8e3',72/.04)
near('1.2e3',72/.0625,1)
near('0.71',1/sqrt(2))
near('282',5e-9/(2*e0))
near('83',5e-9/(2*e0)*(1-1/sqrt(2)))
near('2.5e4',180*.05/.005**1.5)
near('180',90/.5)
near('1.4e4',45*.04/.05**3)
near('2.1',3/sqrt(2))
near('1.1e3',36/(pi*.01))
near('270',54/.2)
near('1.1e5',2e-6/(2*e0))
near('40',36*log(3),1)
print('08-05 ok')
