# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/12-04.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('7.5e-4',20*mu0*3/.1)
near('15',20*mu0*3/.1/5e-5,1)
x,d=sp.symbols('x d',positive=True)
assert sp.simplify(sp.integrate((x**2+d**2)**sp.Rational(-3,2),(x,0,sp.oo))*2-2/d**2)==0
x,d,L=sp.symbols('x d L',positive=True)
assert sp.simplify(sp.diff(x/(d**2*sp.sqrt(x**2+d**2)),x)-(x**2+d**2)**sp.Rational(-3,2))==0
L=1.0
assert abs(4*L/(4*pi*(L/2)*sqrt(L*L/4+L*L/4))-2*sqrt(2)/pi)<1e-9
near('6.0e-4',mu0*100/(1.25**1.5*.15))
near('3.1e-5',mu0*5/.2)
near('1.0e-4',mu0*10/(2*pi*.02))
near('80',2e-3*.08/(mu0*1.6),1)
near('5.0',5)
print('12-04 ok')
