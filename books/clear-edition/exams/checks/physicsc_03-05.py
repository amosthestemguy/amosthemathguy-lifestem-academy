# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/03-05.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('750',3000/4)
near('312500',500*625)
near('3.9e4',312500/8)
near('2.2e7',2000*10800)
near('1046',12000*sin(radians(5)))
near('2.9e4',20*(12000*sin(radians(5))+400))
near('8.0',400*20/1000)
near('3600',600*6)
near('48',3*16)
near('4.9',sqrt(24))
P,m,t=symbols('P m t',positive=True)
assert simplify(diff(sp.sqrt(2*P*t/m),t)-sp.sqrt(P/(2*m*t)))==0
near('15',sqrt(18000/80))
near('2400',600+1800)
near('240',240)
near('244',880000/3600)
near('300',300)
near('1200',2000*12/20)
near('30000',100*300)
near('750',750)
near('80',80*2*.5)
near('1200',30000/25)
near('900',60*15)
near('100',50+50)
near('6.0',sqrt(36))
near('23',20+3)
near('200',10*20)
print('03-05 ok')
