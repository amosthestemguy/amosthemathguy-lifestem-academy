# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/10-99.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('190',sqrt(2*3e-3*6e-6)*1e6,1)
near('4.4e-8',5000*e0)
r,a,b,l,L,e=sp.symbols('r a b l L e',positive=True)
U=sp.integrate(e/2*(l/(2*sp.pi*e*r))**2*2*sp.pi*r*L,(r,a,b))
assert sp.simplify(sp.expand_log(U-(l*L)**2/(2*2*sp.pi*e*L/sp.log(b/a)),force=True))==0
print('10-99 ok')
