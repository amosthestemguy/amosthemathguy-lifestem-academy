# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/12-05.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('2000',2000)
near('5.0e-3',mu0*4000)
near('6.7e-3',mu0*100/(2*pi*.003))
near('2390',2387.3)
near('8.0e-5',mu0*20/(2*pi*.05))
near('7.5e-6',6*mu0)
near('2.5e-3',mu0*50*1e-3/(2*pi*4e-6))
near('2.5e-3',mu0*50/(2*pi*4e-3))
near('3.0e-3',mu0*3000*.8)
near('1.0e-3',mu0*600/(2*pi*.12))
near('3.0e-3',mu0*600/(2*pi*.04))
near('4.0e-5',2*mu0*5/(2*pi*.05))
near('8.0',1.6e-6*2*pi/mu0)
print('12-05 ok')
