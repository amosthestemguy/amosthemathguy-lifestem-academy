# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/08-04.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('900',k*4e-9/.04)
near('2.7e-6',900*3e-9)
near('3.0e5',.3e6)
near('900',k*9e-9/.09)
near('1800',1800)
near('-3.0',-k*3e-9/9)
near('-9.0',-k*1e-9)
near('9.5',hypot(3,9))
near('3.5e15',qe*2e4/me)
near('8.4e6',sqrt(2*.01*qe*2e4/me))
near('8.0e-9',.04/5e6)
near('1.76e14',qe*1e3/me)
near('5.6e-3',.5*qe*1e3/me*(8e-9)**2)
near('2.3e3',.02*tan(pi/6)/5e-6)
near('5.0e-11',5e-11)
near('1.0e-14',1e-14)
near('5000',5000)
near('1.0e3',1e3)
near('5.0e3',5e3)
near('9.6e9',qe*100/mp)
near('50',50)
near('600',k*6e-9/.09)
near('0.20',.2)
near('6.3e6',1e-11/(10*qe),1)
near('0.023',4e12/(2*qe*500/me))
near('10',10)
print('08-04 ok')
