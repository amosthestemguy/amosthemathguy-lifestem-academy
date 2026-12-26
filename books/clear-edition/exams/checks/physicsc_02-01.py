# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/02-01.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('3.0',24/8)
near('1.0',1)
near('2.0',12/6)
near('0.375',30/80)
near('0.83',2.5/3)
near('10',quad(lambda x:3+2*x,[0,2]))
near('11.33',quad(lambda x:x*(3+2*x),[0,2]))
near('1.13',1.1333)
near('2.0',300/150)
near('5',(400-300)/20)
near('2.0',8/4)
near('2.6',26/10)
near('0.40',2/5)
near('3.0',3)
near('0.67',2/3)
near('1.5',12/8)
near('0.80',(10-6)/5)
near('1.5',70*3/140)
assert Rational(5,6)/Rational(3,2)==Rational(5,9)
near('14',56/4)
print('02-01 ok')
