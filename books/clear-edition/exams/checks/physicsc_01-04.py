# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/01-04.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('65',8*5+.5*2*25)
near('-3.5',-4900/1400)
near('20',70/3.5)
near('45',.5*g*9)
near('30',g*3)
near('0',20+15*4-5*16)
near('25',400/16)
near('35',10+400/16)
near('8.0',12/1.5)
near('24',3*8)
near('24',6+12+6)
near('12',.5*4*6)
near('1280',6400/5)
near('2',6/3)
near('40',400/10)
near('20',5*4)
near('45',900/20)
near('6.0',60/10)
near('1.0',400/400)
near('25',sqrt(25+600))
near('24',.5*4*12)
near('6',6*2/2)
near('70',25*.8+625/12.5)
near('8.0',(1.8-5*.04)/.2)
print('01-04 ok')
