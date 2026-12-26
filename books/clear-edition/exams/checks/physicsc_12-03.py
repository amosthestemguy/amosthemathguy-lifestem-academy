# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/12-03.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('0.60',.6)
near('0.60',.12/.2)
t=sp.Symbol('t')
assert sp.integrate(sp.sin(t),(t,0,sp.pi))==2
near('0.030',.03)
near('0.015',.015)
near('7.5',160*pi*.015)
near('3.4',.5*.9*160*pi*.015)
near('0.60',.6)
near('0.30',.3)
near('0.25',.25)
near('0.40',.4)
near('0.060',.06)
near('10',10)
near('0.60',.6)
print('12-03 ok')
