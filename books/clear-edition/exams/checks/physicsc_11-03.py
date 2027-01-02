# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/11-03.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('0.30',.3)
near('2.7',2.7)
near('810',810)
near('0.50',.5)
near('240',240)
near('15',15)
near('24',24)
near('12',12)
R,r=sp.symbols('R r',positive=True)
P=R/(R+r)**2
assert sp.solve(sp.diff(P,R),R)==[r]
assert sp.simplify(P.subs(R,r)-1/(4*r))==0
near('60',60)
near('10',10)
near('146',4200*80/2300)
near('0.30',.3)
near('72',72)
near('2.0',2)
near('50',50)
near('6.0',6)
near('2.2e7',6*3.6e6)
near('500',500)
near('50',50)
near('72',144/2)
near('48',18*8/3)
near('40',40)
near('75',90/120*100)
print('11-03 ok')
