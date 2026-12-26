# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/01-99.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

t=sp.Symbol('t')
assert diff(2*t**3-9*t**2+12*t,t).subs(t,1.5)<0
near('8',2*4+.5*2*4-.5*2*4)
near('4.0',sqrt(16))
near('2',integrate(6*sp.exp(-3*t),(t,0,sp.oo)))
near('1.2',sqrt(2.25-.81))
near('1.75',hypot(1.5,.9))
near('1.5',2/(1+1/3))
near('12.5',.6*125/6)
b_,T_=sp.symbols('b T',positive=True)
assert simplify(integrate(b_*t*(T_-t),(t,0,T_))-b_*T_**3/6)==0
near('3.0',sqrt(10*1.8/2))
near('0.37',.61**2)
near('0.79',.89**2)
near('1.46',1.21**2)
near('2.22',1.49**2)
print('01-99 ok')
