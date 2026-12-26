# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/13-01.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('0.060',.06)
near('0.015',.015)
near('6.3e-3',.4*pi*.01*.5)
near('-0.80',-.8)
r,c,a=sp.symbols('r c a',positive=True)
assert sp.simplify(sp.integrate(1/r,(r,c,c+a))-sp.log((c+a)/c)).equals(0)
near('1.9e-6',mu0*6/(2*pi)*log(5))
near('3.6e-6',3.6e-6)
near('0.040',.04)
near('0.052',.06*sqrt(3)/2)
near('0.030',.03)
near('1.5',1.5)
near('1.0',1)
near('3.2e-6',mu0*2000*pi*4e-4)
near('4.4e-7',mu0*2/(2*pi)*log(3))
print('13-01 ok')
