# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/02-07.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('50',6/.12)
near('40',8/.2)
near('0.175',7/40)
near('25',200*.05/.4)
near('0.10',10/100)
near('0.24',36/150)
near('0.20',30/150)
near('0.10',6/60)
near('20',1/(1/30+1/60))
near('0.050',450/9000)
near('10',250*.04)
near('40',12/.3)
near('0.050',15/300)
near('200',200)
near('50',50)
near('30',1/(1/40+1/120))
near('320',80*4)
near('8.0',4/.5)
near('0.15',15/100)
near('50',3/.06)
near('0.16',.2-2/50)
print('02-07 ok')
