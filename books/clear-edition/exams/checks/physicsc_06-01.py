# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/06-01.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('25',25)
near('1.1e6',12.5*9e4)
near('110',1.1e6/1e4,1)
near('2.0',3200/1600)
near('31.4',10*pi)
near('377',120*pi)
near('15.9',sqrt(80*pi))
near('21',30-9)
near('2.6',sqrt(7))
near('600',600)
near('3.9',sqrt(15))
near('5.5',sqrt(30))
near('1.5',1.5)
near('50',50)
near('9.0',.5*.5*36)
near('24',24)
near('10',10)
near('12',12)
near('3000',3000)
near('20',20)
near('4.5',sqrt(20))
near('5.0',5)
near('7.1',sqrt(50))
near('2.8',sqrt(2*20*1.2/6))
print('06-01 ok')
