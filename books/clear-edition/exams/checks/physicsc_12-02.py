# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/12-02.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('9.6e-14',qe*2e6*.3)
near('4.8e-14',qe*1e6*.3)
near('0.040',2e-6*2e5*.1)
near('0.070',mp*2e6/(qe*.3))
near('2.2e-7',2*pi*mp/(qe*.3))
near('0.015',100*sqrt(2*me*2000/qe))
near('3.0e5',3e5)
near('0.062',.062)
near('6.6e-27',qe*.2*.062/3e5)
near('2.3e7',qe*1.5/(2*pi*mp))
near('1.6e-13',qe*1e6)
near('2.1',mp*1e6/(qe*.5)*100)
near('3.6e-9',2*pi*me/(qe*.01))
near('2.0e5',2e5)
near('-0.080',-.08)
print('12-02 ok')
