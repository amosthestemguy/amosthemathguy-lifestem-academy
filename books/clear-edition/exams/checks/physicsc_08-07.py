# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/08-07.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('7200',18/.0025)
near('900',36/.04)
near('1.1e4',3e-7/(3*e0))
near('-4.5e5',-e0*100*4*pi*RE**2)
near('1.0e3',90/.09)
near('0',0)
near('900',144/.16)
near('225',225)
near('-10',-360*.25/9)
near('1800',1800)
near('25',6e-6*4/3*pi*1e-3*1e9,1)
print('08-07 ok')
