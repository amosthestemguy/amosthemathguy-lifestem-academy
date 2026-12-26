# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/05-04.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('267',1600/6)
near('433',700-1600/6)
near('2.0',2)
near('100',100)
near('87',100*cos(pi/6),1)
near('50',50)
near('400',400)
near('0.29',1/(2*tan(pi/3)))
near('160',160)
near('1.25',200/160)
near('12',12)
near('5000',60000/12)
near('1.0',1)
near('60',60)
near('20',20)
near('30',30)
near('40',40)
near('0.25',30*.5/60)
near('0.83',1/1.2)
near('0.50',.5)
near('22',degrees(atan(.4)),1)
near('67',200-400/3,1)
near('133',400/3)
near('280',14/.05)
near('240',240)
print('05-04 ok')
