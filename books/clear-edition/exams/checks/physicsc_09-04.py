# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/09-04.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('8.0e-17',500*qe)
near('1.3e7',sqrt(1000*qe/me))
near('43',sqrt(mp/me),1)
near('600',600)
near('5.2e3',mp*1e12/(2*qe))
near('8.0e-13',8e-13)
near('4.6e-14',158*k*qe**2/8e-13)
near('0.18',.027*(10-10/3))
near('13',sqrt(.36/.002),1)
near('960',1e17*qe*6e4)
near('1.6e-16',1.6e-16)
near('5.9e6',sqrt(200*qe/me))
near('209',mp*4e10/(2*qe),1)
near('0.20',1-.8)
near('1.3',sqrt(2*8e-4/1e-3))
near('14',k*qe/1e-10,1)
near('2.9e-14',k*20*qe/1e6)
near('200',200)
near('3.2e-13',3.2e-13)
print('09-04 ok')
