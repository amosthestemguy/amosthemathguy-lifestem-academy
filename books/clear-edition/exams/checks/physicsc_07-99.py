# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/07-99.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('49',4*pi**2*.8/.64,1)
near('0.50',.5)
near('3.8',6/(pi/2))
near('2.5',100*10/400)
near('0.25',4/16)
near('2.8',sqrt(8))
near('5.3',sqrt(10/.009)/(2*pi))
assert abs(cos(pi/4)**2-.5)<1e-9
near('3.97',.119/.03)
near('0.039',.079-.0397)
near('9.9',4*pi**2/3.97)
near('0.0039',.039/3.97*.4)
print('07-99 ok')
