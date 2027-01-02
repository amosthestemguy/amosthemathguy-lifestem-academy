# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/11-07.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

t,R,C,E=sp.symbols('t R C E',positive=True)
q=C*E*(1-sp.exp(-t/(R*C)))
assert sp.simplify(E-R*sp.diff(q,t)-q/C)==0
near('0.10',.1)
near('5.0',5)
near('6.3',10*(1-exp(-1)))
near('3.7',10*exp(-1))
near('0.069',.1*log(2))
near('2.9',4/log(4))
near('3.0',3)
near('1.0',1)
near('8.0',8)
near('16',16)
near('16',16)
t,R,C,E=sp.symbols('t R C E',positive=True)
assert sp.simplify(sp.integrate(E**2/R*sp.exp(-2*t/(R*C)),(t,0,sp.oo))-C*E**2/2)==0
near('2.0e-4',2e-4)
near('1.0',1)
near('3.0',log(20))
near('3.0',3)
near('22',60*exp(-1))
near('20',20)
near('7.8',9*(1-exp(-2)))
near('4.6',log(100))
near('2.9',6/log(8))
near('4.0',4)
near('0.20',.2)
near('20',20)
print('11-07 ok')
