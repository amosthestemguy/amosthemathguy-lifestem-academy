# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/02-02.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('4.0',20/5)
near('8.0',2*4)
near('12',3*4)
near('720',60*12)
near('2.0',240/120)
near('50',50)
near('70',50+20)
near('30',50-20)
near('630',70*9)
near('12',4*3)
near('3.0',1*3)
near('3.0',150/50)
print('02-02 ok')
