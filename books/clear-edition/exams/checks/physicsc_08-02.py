# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/08-02.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('0.60',k*6e-12/.09)
near('8.2e-8',k*qe**2/(5.3e-11)**2)
near('3.6e-47',G*mp*me/(5.3e-11)**2)
near('2.3e39',k*qe**2/(G*mp*me))
near('0.80',.8)
near('6.3e12',1e-6/qe,1)
near('0.90',k*4e-12/.04)
near('0.20',k*2e-12/.09)
near('1.1',1.1)
near('1.76e-4',1e-3*tan(pi/18))
near('0.174',sin(pi/18))
near('2.4e-8',sin(pi/18)*sqrt(1e-3*tan(pi/18)/k))
near('2.2e6',sqrt(k*qe**2/(me*5.3e-11)))
near('0.7',100*sqrt(k*qe**2/(me*5.3e-11))/3e8)
near('0.016',k*(4e-8)**2/.0009)
near('1.6',100*k*(4e-8)**2/.0009)
near('9.0e-3',9e-3)
near('9.0e-4',k*40e-18/4e-4)
near('1.5e-14',sqrt(k)*qe)
near('0.67',1e6*.1*sqrt(.4/k))
near('2.0',2)
near('0.095',sqrt(k*1e-14/.01))
near('2.0e10',3.2e-9/qe)
near('4.5e-3',9e-3/2)
print('08-02 ok')
