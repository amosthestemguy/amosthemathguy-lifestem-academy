# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/06-02.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('30',30)
near('18',18)
near('0.18',.18)
near('3.6',3.6)
near('19',19)
near('24',24)
near('16',16)
near('450',450)
near('3.0',3)
near('6.0',6)
near('12',12)
near('1.2e5',1.2e5)
near('-12',-12)
near('20',20)
near('18',18)
near('18',18)
near('-10',-30/3)
near('8.0',8)
near('6.0',2*3)
t,h,v,q=symbols('t h v q')
assert simplify(v*t*(-q*t)-(h-q*t**2/2)*v+v*(h+q*t**2/2))==0
print('06-02 ok')
