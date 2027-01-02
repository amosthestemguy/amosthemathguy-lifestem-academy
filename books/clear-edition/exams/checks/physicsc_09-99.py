# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/09-99.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('100',100)
near('5.4',4+sqrt(2))
near('2000',2000)
near('120',120)
x=sp.Symbol('x')
V=1/x-1/(4-x)
assert V.subs(x,1)==Rational(2,3)
assert -sp.diff(V,x).subs(x,2)==Rational(1,2)
near('90',(450-180)/3)
near('1.0e-8',90/k)
near('0.10',.1)
print('09-99 ok')
