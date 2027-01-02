# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/07-04.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('2.0',2*pi*sqrt(.1))
near('0.57',22.5/(4*pi**2))
near('4.9',2*sqrt(6))
near('1.8',2/sqrt(1.25))
near('2.5',2.5)
near('0.32',.32)
near('0.298',1.96*6/(4*pi**2))
near('0.12',1.96*6/(4*pi**2)-.18)
near('0.29',1/sqrt(12))
near('0.010',.01)
near('0.044',4*pi**2*.01/9)
near('9.80',4*pi**2/4.03)
near('3.1',pi)
near('19',60/pi,1)
near('1.3',2*pi*.2)
near('2.3',90/(4*pi**2))
near('3.2',3.2)
near('4.1',4*pi**2/9.61)
near('1.8',2*pi*sqrt(.08))
near('1.3',2*pi*.2)
near('2.0',2*pi*sqrt(.1))
near('3.1',pi)
near('1.3',2*pi*sqrt(.5/12.5))
near('0.32',.1*sqrt(10))
print('07-04 ok')
