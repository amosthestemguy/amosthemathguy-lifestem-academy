# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/05-02.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('10',12*sin(pi/3),1)
near('34.6',40*sin(pi/3))
near('0.26',.3*sin(pi/3))
near('16',16)
near('4.0',4)
near('-1.0',-6+5)
near('-60',-60)
near('240',240)
near('36',36)
near('-22',-10-12)
c,y,L=symbols('c y L',positive=True)
assert simplify(integrate(c*y**2,(y,0,L))/integrate(c*y,(y,0,L))-2*L/3)==0
near('110',110.4,1)
near('55',55.25,1)
near('10',10)
near('5.0',5)
near('4.5',4.5)
near('150',150)
near('12',12)
near('-5',1-6)
near('2.0',12-7-3)
near('12',.6*20)
near('50',50*2*.5)
print('05-02 ok')
