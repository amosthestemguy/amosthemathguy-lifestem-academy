# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/02-03.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('60',60/(2*sin(pi/6)))
near('167',100/.6)
near('133',80/.6)
near('4.0',16/4)
near('28',40-12)
near('3600',1200*3)
near('9.0',quad(lambda t:6-2*t,[0,3]))
near('11',.5*(24-2))
near('5.0',2.5e6/5e5)
near('3.0',18/6)
near('10',.2*50)
near('5.0',25/5)
near('5.0',15/3)
near('5.0',g*.5)
near('20',40*.5)
near('50',80/1.6)
near('100',100*tan(pi/4))
near('16',quad(lambda t:2*t,[0,4]))
near('24',2*12)
near('7500',1500*400/80)
print('02-03 ok')
