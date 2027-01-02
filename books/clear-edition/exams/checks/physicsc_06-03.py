# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/06-03.tex. Each near(printed, computed) recomputes a printed number.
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
near('9.0',9)
near('27',27)
near('18',18)
near('240',240)
near('0.67',240/360)
near('1.2',1.2)
near('3.0',3)
near('0.30',4.5/14.95)
near('2.5',2.5)
near('6.0',6)
near('7200',8e10*5.4e4/6e11)
near('12',12)
near('14.4',14.4)
near('2.3',14.4/(2*pi))
near('4.5',4.5)
near('6.75',6.75)
near('20.25',20.25)
near('6.0',6)
near('5.0',5)
near('1.0',1)
near('5.0',5)
near('20',20)
near('1.7',1.2/.7)
near('1.0',300/300)
near('1.8',1.8)
print('06-03 ok')
