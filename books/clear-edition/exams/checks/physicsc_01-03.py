# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/01-03.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('3.3',40/12)
near('6.7',80/12)
t=sp.Symbol('t')
X=t**3-6*t**2+9*t
near('-3',diff(X,t).subs(t,2))
near('0',diff(X,t,2).subs(t,2))
assert [X.subs(t,q) for q in (0,1,3)]==[0,4,0]
assert sp.solve(diff(X,t),t)==[1,3]
near('48',3*4**2)
near('64',4**3)
near('7',5+quad(lambda q:2-q,[0,2]))
near('0.64',quad(lambda q:.8*(1-exp(-5*q)),[0,1]))
near('0.0013',.2*exp(-5))
assert abs(-18+4.5*4)<1e-9
near('3.6',(1.92-1.2)/.2)
near('3.2',.32/.1)
near('8',(4-3.2)/.1)
near('32',80+quad(lambda q:-.5-.01*q,[0,60]))
near('3',30/10)
near('5',50/10)
near('28',10*3-2)
near('18',12*1.5)
near('11',3+2*4)
near('10',2+8)
near('8',4*2)
near('16',2**4)
near('5',10/2)
near('-2',2*1-4)
near('-2.25',3*.25-3)
near('3',6*.5)
near('4',quad(lambda q:6*q-3*q*q,[0,2]))
print('01-03 ok')
