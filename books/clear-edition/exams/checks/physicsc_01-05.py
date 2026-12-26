# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/01-05.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('18.5',20-1.5)
near('-8',22-30)
near('20',1200/60)
near('5.0',hypot(3,4))
near('53',degrees(atan(4/3)),1)
near('30',120/4)
near('90',3*30)
near('48.6',degrees(asin(.75)))
near('2.65',sqrt(7))
near('45',120/sqrt(7),1)
near('204',hypot(200,40))
near('11.3',degrees(atan(.2)))
near('0.67',sqrt(5.4/12))
near('50',110/2.2)
near('79',110/1.4,1)
near('21',18+3)
near('19',12+7)
near('25',300/12)
near('20',160/8)
near('6.5',hypot(6,2.5))
near('15',90/6)
near('37.5',2.5*15)
near('1.2',sqrt(1.3**2-.25))
near('62',degrees(atan(15/8)),1)
near('5',hypot(3,4))
near('20',1/(1/60+1/30))
print('01-05 ok')
