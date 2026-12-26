# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/07-02.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('1.3',2*pi/5)
near('1.0',1)
near('5.0',5)
near('-0.083',.2*cos(2))
near('-0.91',-sin(2))
near('2.1',-5*cos(2))
near('8.0',8)
near('0.80',.8)
near('0.15',.15)
near('0.50',.5)
near('0.93',atan(4/3))
near('3.14',pi)
near('13',4*pi,1)
near('4.0',4)
near('1.6',2*pi/4)
near('1.05',pi/3)
near('0.31',.1*pi)
near('0.33',.3*(pi/3)**2)
near('3',3.3,1)
near('2.0',2)
near('40',40)
near('2.0',2)
near('1.5',3*cos(pi/3))
near('0.63',.05*4*pi)
near('5.0',5)
near('0.12',.12)
near('0.20',.2)
near('10',sqrt(100))
assert abs(cos(2*pi/3)+.5)<1e-9
near('1.3',2*pi/5)
print('07-02 ok')
