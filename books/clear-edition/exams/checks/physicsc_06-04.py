# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/06-04.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('35',35)
near('4.5',sqrt(20))
near('4.3',sqrt(28/1.5))
near('3.7',sqrt(14))
near('0.19',tan(pi/6)/3)
t,v,m,q,R=symbols('t v m q R',positive=True)
s=sp.solve(v-m*q*t-Rational(5,2)*m*q*t,t)[0]
assert simplify(s-2*v/(7*m*q))==0 and simplify(v-m*q*s-Rational(5,7)*v)==0
near('2.3',16/7)
near('5.7',40/7)
near('40',40)
near('28',28)
near('12',12)
near('75',75)
near('6.3',sqrt(40))
near('2.5',2.5)
near('3.6',5/1.4)
near('3.0',36/20*5/3)
near('3.0',3)
near('0.18',tan(radians(20))/2)
near('7.1',5*sqrt(2))
print('06-04 ok')
