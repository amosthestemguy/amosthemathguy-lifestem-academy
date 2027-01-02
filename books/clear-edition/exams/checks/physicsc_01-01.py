# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/01-01.tex. Each near(printed, computed) recomputes a printed number.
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
X=2*t**3-5*t+4
near('19',diff(X,t).subs(t,2))
near('-5',diff(X,t).subs(t,0))
x=sp.Symbol('x')
near('8',integrate(3*x**2,(x,0,2)))
near('12',.5*2*12)
near('0.09983',sin(.1))
near('0.2',(0.1/sin(.1)-1)*100)
near('37.9',quad(lambda t:6*exp(-t/10),[0,10]))
x=sp.Symbol('x')
near('27',diff(x**3,x).subs(x,3))
near('9',integrate(2*x,(x,0,3)))
near('14',integrate(6*x**2,(x,1,2)))
near('1',integrate(1/x,(x,1,sp.E)))
near('2',integrate(sp.sin(x),(x,0,sp.pi)))
near('17',5+integrate(6*x,(x,0,2)))
assert sp.solve(diff(x**3-12*x,x),x)==[-2,2]
near('29.4',80*exp(-1))
near('10',integrate(3*x**2+1,(x,0,2)))
near('6',integrate(12/x**2,(x,2,sp.oo)))
print('01-01 ok')
