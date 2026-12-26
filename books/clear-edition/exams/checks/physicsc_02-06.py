# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/02-06.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('3.0',(25-.2*50)/5)
near('2.6',(20-.2*35)/5)
near('36',36/(2*.05*g))
near('2.0',20/10)
near('3.3',10*(.5-.2*cos(pi/6)))
near('6.7',10*(.5+.2*cos(pi/6)))
near('0.173',.2*cos(pi/6))
near('24',8*3)
near('1.7',10/6)
near('17',2*(10-10/6),1)
near('25',400/16)
near('100',400/4)
near('10',.25*40)
near('0.40',80/200)
near('2.0',(18-12)/3)
near('32',64/2)
near('0.47',tan(radians(25)))
near('4.9',10*sin(pi/4)*(1-.3))
near('20',10/.5)
near('3.5',.35*g)
near('4.0',(50-10)/10)
near('0.36',tan(radians(20)))
print('02-06 ok')
