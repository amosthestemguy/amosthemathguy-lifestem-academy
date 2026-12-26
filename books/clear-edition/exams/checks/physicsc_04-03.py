# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/04-03.tex. Each near(printed, computed) recomputes a printed number.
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
near('24',36-12)
near('2.0',4/2)
near('0.20',4/20)
near('40',.5*.01*160000/20)
near('18',.5*4+.5*2*16)
assert -2+2*4==6
near('32',24+8)
near('32',32)
near('0.50',.5)
near('13.75',.25+13.5)
near('45',100*(25-13.75)/25)
near('4.5',4.5)
near('2.5',.5+2)
near('8.0',8)
near('4.0',4)
near('6.0',6)
near('3.0',3)
near('6.0',24-18)
near('3.0',3/5*5)
near('8.0',8/5*5)
near('-2.0',-2/4*4)
near('2.0',2/4*4)
near('2.0',6/3)
near('0.80',4/5)
near('1.0',3/3)
near('2.0',3/1.5)
near('9.0',9)
near('3.0',.75*4)
print('04-03 ok')
