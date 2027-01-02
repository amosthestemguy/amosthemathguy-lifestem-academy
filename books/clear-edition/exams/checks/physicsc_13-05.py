# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/13-05.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

t,R,L,E=sp.symbols('t R L E',positive=True)
I=E/R*(1-sp.exp(-R*t/L))
assert sp.simplify(E-I*R-L*sp.diff(I,t))==0
near('0.050',.05)
near('2.0',2)
near('40',40)
near('1.3',2*(1-exp(-1)))
near('4.4',12*exp(-1))
near('7.6',12*(1-exp(-1)))
near('0.035',.05*log(2))
near('2.0',2)
near('3.0',3)
near('6.0',6)
t,R,L=sp.symbols('t R L',positive=True)
assert sp.simplify(sp.integrate(R*sp.exp(-2*R*t/L),(t,0,sp.oo))-L/2)==0
near('12',12)
near('6.0',6)
near('6.0',6)
near('2.0',2)
near('6.0',2*log(20))
near('0.020',.02)
near('3.0',3)
near('20',20)
near('0.68',5*exp(-2))
near('0.20',.2)
near('2.5',2.5)
near('0.50',.5)
near('9.0',9)
near('0.35',log(2)/2)
print('13-05 ok')
