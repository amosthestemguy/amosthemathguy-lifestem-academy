# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/10-03.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('1.8e-10',e0*20)
near('708',4*pi*e0*RE*1e6)
near('240',240)
near('1.4e-3',.5*20e-6*144,1)
near('40',.5*e0*9e12,1)
near('1.1e8',1e-3/e0)
near('11',sqrt(1e-3/e0)/1000,1)
near('192',192)
near('24',24)
near('5.0',5)
near('0.13',.125,1)
near('1.8e-10',e0*20)
near('1.8e-8',e0*2000)
near('63',sqrt(4000),1)
near('3',3)
near('1.1e-11',.1/k)
near('0.044',.5*e0*1e10)
near('3.8e-4',5e-6*75,1)
near('2.9e-3',20e-6*144)
print('10-03 ok')
