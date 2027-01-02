# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/04-01.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('-5.4',.15*-36)
near('-540',-5.4/.01)
near('-3.0',-.15*20)
near('16',16)
near('10',10)
near('0.80',6e5*(.01*4e-4-8e-6/3))
near('16',.8/.05)
near('4.0',.5*.4*20)
near('11',3+8)
near('10',10)
near('10',hypot(8,6))
near('100',100)
near('1190',.43*25/.009)
near('18000',18000)
near('-4.0',-.2*20)
near('15',15)
near('1200',300/.25)
near('12',12)
near('27',27)
near('3.0',3)
near('24',144/6)
near('8.0',.5*.2*80)
near('12',12)
near('4.4',.4*(6+5))
print('04-01 ok')
