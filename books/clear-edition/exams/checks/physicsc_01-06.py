# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/01-06.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('6.1',hypot(6,1))
near('3.6',sqrt(13))
near('0.40',sqrt(1.6/g))
near('1.2',3*.4)
near('5.0',hypot(3,4))
near('2.4',24/g)
near('38.4',16*2.4)
near('7.2',144/20)
near('0',10+5*2-20)
near('17',20*cos(pi/6),1)
near('25',sqrt(225+400))
near('7.0',12-5)
near('2',12-10)
near('20',400/20)
near('5',hypot(3,4))
near('3.0',sqrt(9))
near('36',12*3)
near('25.2',9*2.8)
near('9.8',196/20)
near('78',90*sin(pi/3),1)
near('26',30*cos(pi/6),1)
near('5.2',8.1*sin(radians(40)))
print('01-06 ok')
