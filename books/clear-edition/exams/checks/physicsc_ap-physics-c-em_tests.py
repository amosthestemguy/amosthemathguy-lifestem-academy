# Made by exams/physicsc/tool.py from the %! lines in exams/books/ap-physics-c-em/tests.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('40',40)
near('1.0e-4',2e-9*10/2e-4)
near('8.7',6/log(2))
near('24',24)
near('3.0',3)
near('-9.0e-7',k*(-10e-18)/.1)
near('0.50',.5)
near('3.0',3)
near('100',100)
near('60',60)
near('2',2)
near('12',12)
near('300',300)
r,R=sp.symbols('r R',positive=True)
assert sp.integrate((1-r/R)*4*r**2,(r,0,R))==R**3/3
E=r/3-r**2/(4*R)
assert sp.solve(sp.diff(E,r),r)==[2*R/3]
assert sp.simplify(E.subs(r,R)-R/12)==0
near('8.85e-13',(1770e-12-885e-12)/1000)
near('2.5',8.85e-13/(e0*.04))
near('-27',-3e3*e0*1e9,1)
near('1.6',1.6)
near('2.0',2)
near('16',16)
x=sp.Symbol('x',positive=True)
assert sp.solve(sp.diff(x/(x**2+1)**sp.Rational(3,2),x),x)==[sp.sqrt(2)/2]
near('2.7e-14',8e-14/3)
near('1.25',1.25)
near('18',18)
near('2.0',2)
near('5.0e-6',1/(.05*4e6))
near('4',4)
near('2.5',.5*.2/.04)
near('0.50',.1*.2/.04)
r,a=sp.symbols('r a',positive=True)
assert sp.simplify((1/r-1/(3*a)).subs(r,a)-sp.Rational(2,3)/a)==0
near('7.5e-4',(2.50-.75)*1e-3/(1/.3-1))
near('1.3e-6',(2.50-.75)*1e-3/(1/.3-1)/600,1)
near('1.26e-6',mu0)
print('ap-physics-c-em_tests ok')
