# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/08-99.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

assert abs(9/3**2-4/2**2)<1e-9
near('2500',.01/4e-6)
near('63',1e9*sqrt(3.6e-5/k),1)
x=sp.Symbol('x',positive=True)
u=sp.Symbol('u',positive=True)
assert sp.simplify(sp.diff(sp.log(x+3)+3/(x+3),x)-x/(x+3)**2)==0
assert sp.series(sp.log(1+u)-u/(1+u),u,0,3).removeO()==u**2/2
print('08-99 ok')
