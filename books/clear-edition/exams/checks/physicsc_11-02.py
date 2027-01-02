# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/11-02.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('7.9e-7',pi*.25e-6)
near('0.43',1.7e-8*20/(pi*.25e-6))
near('1.3',3*1.7e-8*20/(pi*.25e-6))
near('0.065',1.7e-8*3/(pi*.25e-6))
x,L=sp.symbols('x L',positive=True)
assert sp.simplify(sp.integrate(1/(1+x/L)**2,(x,0,L))-L/2)==0
near('20',20)
near('10',10)
near('17',6/.36,1)
near('5.0e-7',4*pi*4e-8)
near('30',4*pi*4e-8/1.7e-8,1)
near('600',600)
near('35',35)
near('7.0',7)
near('30',30)
near('50',50)
near('4.0',4)
near('1.0',1)
near('45',45)
near('0.060',.06)
near('5.0e-7',5e-7)
near('4',4)
print('11-02 ok')
