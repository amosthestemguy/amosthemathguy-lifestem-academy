# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/13-03.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('1.2',1.2)
near('0.40',.4)
near('0.12',.12)
near('0.48',.48)
t,g,T,=sp.symbols('t g T',positive=True)
v=T*(1-sp.exp(-g*t/T))
assert sp.simplify(sp.diff(v,t)-(g-g*v/T))==0
near('3.1',3.125)
near('1.5',1.5)
near('0.40',.4)
near('0.20',.2)
near('0.45',.45)
near('0.90',.9)
near('0.60',.6)
near('0.75',.75)
near('2.0',2)
near('0.20',sqrt(6/150))
print('13-03 ok')
