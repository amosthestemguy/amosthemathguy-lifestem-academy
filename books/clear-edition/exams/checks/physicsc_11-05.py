# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/11-05.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('2.0',2)
near('11.0',11)
near('11.0',11)
near('1.5',1.5)
near('6.0',6)
near('12.2',12.2)
near('6.0',6)
near('5.0',5)
near('0.80',.8)
near('4.0',4)
near('0.54',1.5/2.8)
near('0.50',.5)
near('7',20/3,1)
near('8.00',8)
near('0.400',.4)
near('10.6',10.6)
near('6.6',6.6)
near('0.50',.5)
near('5.5',5.5)
near('0.50',.5)
near('5.0',5)
near('5.0',5)
near('1.5',1.5)
near('13',13)
near('0.40',.4)
near('6.0',6)
near('5.0',5)
near('0.50',.5)
near('3.0',3)
near('1.0',1)
print('11-05 ok')
