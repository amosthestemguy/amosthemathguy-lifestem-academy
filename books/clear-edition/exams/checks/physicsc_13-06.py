# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/13-06.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

t,L,C,Q=sp.symbols('t L C Q',positive=True)
q=Q*sp.cos(t/sp.sqrt(L*C))
assert sp.simplify(q/C+L*sp.diff(q,t,2))==0
near('3.2e3',1/sqrt(1e-7))
near('2.0',2*pi*sqrt(1e-7)*1000)
near('0.19',60e-6/sqrt(1e-7))
near('0.010',.01)
near('0.63',sqrt(.4))
near('2.5e-10',1/(4*pi**2*1e12*1e-4))
near('6.5e-10',1/(4*pi**2*125e3**2*2.5e-3))
near('1.0e3',1000)
near('0.40',2*pi*sqrt(4e-9)*1000)
near('0.10',.1)
near('0.090',.09)
near('0.020',.79/(4*pi**2))
near('2',2)
near('1.0',40*sqrt(5e-6/8e-3))
print('13-06 ok')
