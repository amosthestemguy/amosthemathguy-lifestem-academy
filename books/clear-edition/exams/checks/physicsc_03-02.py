# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/03-02.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('24',quad(lambda x:6*x*x+4,[0,2]))
near('4.9',sqrt(24))
assert 6*4+4==28
near('4.5',150*.03)
near('1.5',150*.01)
near('6.0',integrate(12/symbols('x')**2,(symbols('x'),2,sp.oo)))
near('27',9+18)
near('33',6+27)
near('4.7',sqrt(22))
near('4.2',sqrt(18))
near('15',9+6)
near('45',.5*180*.5)
near('67',sqrt(4500))
x=sp.Symbol('x')
near('40',2.5*16)
near('7',8-1)
near('16',32-16)
near('10',250*.04)
near('12.5',250*.05)
near('6.0',sqrt(36))
near('12',3*4)
near('0.40',8*sqrt(.5/200))
near('22',20*log(3),1)
near('22',30-8)
assert simplify(integrate(sp.sin(sp.pi*x),(x,0,1))-2/sp.pi)==0
print('03-02 ok')
