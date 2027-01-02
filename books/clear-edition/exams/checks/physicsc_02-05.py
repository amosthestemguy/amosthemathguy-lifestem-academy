# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/02-05.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('589',G*ME*60/RE**2)
near('9.8',G*ME/RE**2)
near('0.9',9/10)
near('8.7',G*ME/6.77e6**2)
near('89',100*(6.37/6.77)**2,1)
near('1.7e-5',G*1e6/4)
near('120',75*1.6)
near('3.7',G*6.4e23/3.4e6**2)
near('6.0',12/2)
near('3.5',7/2)
r=sp.Symbol('r')
assert integrate((1-r)*4*sp.pi*r**2,(r,0,1))==sp.pi/3
print('02-05 ok')
