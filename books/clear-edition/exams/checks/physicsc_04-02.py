# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/04-02.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('3.0',240/80)
near('480',480)
near('360',360)
near('840',840)
near('-1.5',-4.5/3)
near('2.0',6/3)
near('4.0',4)
near('-1.05',-105/100)
near('0.45',1.5-1.05)
near('0.10',12/120)
near('90',90)
near('2.0',10/5)
near('4.0',80/20)
near('15',60/4)
near('2.0',(150-40)/55)
near('3.0',12/4)
near('125',1000/8)
near('2.0',2)
near('2.5',.5*4+.5*4*.25)
near('7.5',30000/4000)
near('4.0',4)
near('0.50',120/240)
print('04-02 ok')
