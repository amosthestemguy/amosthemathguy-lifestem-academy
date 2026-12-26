# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/09-02.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('180',180)
near('9.0e-7',180*5e-9)
near('0.30',.3)
near('1.0e-8',90/k)
near('300',300)
near('1.8e-4',1.8e-4)
near('-90',-90)
near('3600',3600)
near('180',180)
near('720',720)
near('-20',-20)
near('900',45/.05)
near('150',150)
near('1.5e-4',1.5e-4)
near('-1.0e-6',-1e-6)
near('0.50',.5)
near('11',100/9,1)
print('09-02 ok')
