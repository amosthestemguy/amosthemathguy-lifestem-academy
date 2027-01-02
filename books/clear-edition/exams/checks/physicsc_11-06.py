# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/11-06.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('1.0',1)
x,y=sp.symbols('x y')
s=sp.solve([6*x+4*y-10,4*x+5*y-8],[x,y])
assert abs(float(s[x])-1.286)<.001 and abs(float(s[y])-.571)<.001
near('1.3',s[x])
near('0.57',s[y])
near('1.9',s[x]+s[y])
near('7.4',52/7.)
near('7.4',10-18/7.)
near('7.4',8-4/7.)
x,y=sp.symbols('x y')
s=sp.solve([6*x+4*y-10,4*x+5*y-5],[x,y])
near('-0.71',s[y])
near('9.0',9)
near('4.0',4)
near('8.0',8)
near('6.0',6)
near('2.0',2)
near('2.4',2.4)
x,y=sp.symbols('x y')
s=sp.solve([6-x-2*(x+y),3-y-2*(x+y)],[x,y])
near('3.0',3)
near('2.0',2)
near('1.0',1)
near('-10',-10)
near('2.0',6/3.)
near('2.4',s[x])
near('-0.60',s[y])
near('1.8',s[x]+s[y])
near('3.0',3)
near('300',300)
near('2.0',2)
near('-3.0',-3)
print('11-06 ok')
