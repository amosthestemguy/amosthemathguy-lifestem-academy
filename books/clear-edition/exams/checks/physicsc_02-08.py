# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/02-08.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('2.0',.3/.15)
near('50',sqrt(800/.32))
near('0.37',exp(-1))
near('2.9',8*exp(-1))
near('32',1600/50)
near('0.63',1-exp(-1))
near('0.40',4e-8/1e-7)
near('100',sqrt(10000))
near('4.0',2/.5)
near('0.40',.2/.5)
near('2.5',4*(1-exp(-1)))
near('7.5',(2-.5)/.2)
near('50',sqrt(600/.24))
near('2.2',6*exp(-1))
near('30',60/2)
near('0.69',log(2))
near('5.0',300/60)
near('0.95',1-exp(-3))
print('02-08 ok')
