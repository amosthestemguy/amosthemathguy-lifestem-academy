# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/01-07.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('4.9',1.95/.4)
near('9.8',2*4.9)
near('0.41',.64**2)
near('0.20',.45**2)
near('0.10',.32**2)
near('0.30',.55**2)
near('0.64',(.62+.65+.63+.66+.64)/5)
near('0.02',.04/2)
near('3',2/.64,1)
near('16',.32/.02)
near('1.62',2*.81)
near('1.8',3.6/2)
near('9.80',4*pi**2/4.03)
near('5.0',3/.6)
near('1.23',(1.21+1.25+1.23)/3)
near('2',1/.5)
print('01-07 ok')
