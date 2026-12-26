# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/03-03.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('60',30*2)
x=sp.Symbol('x')
U=2*x**3-9*x**2+12*x
near('-12',-diff(U,x).subs(x,3))
assert sp.solve(diff(U,x),x)==[1,2]
assert diff(U,x,2).subs(x,1)==-6 and diff(U,x,2).subs(x,2)==6
near('2.0',sqrt(4))
A,B=symbols('A B',positive=True)
assert simplify((A/(2*A/B)**2-B/(2*A/B))+B**2/(4*A))==0
near('1800',1800)
x=sp.Symbol('x')
near('15000',50*300)
near('2.0',200*.01)
near('-20',-10*2)
assert set(sp.solve(4*x**3-16*x,x))=={0,2,-2}
near('2',8/4)
near('6.0',sqrt(36))
near('-2.0e10',-G*ME*500/1e7)
print('03-03 ok')
