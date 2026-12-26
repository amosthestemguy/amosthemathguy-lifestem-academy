# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/05-01.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('5.0',5)
near('90',90)
near('14',90/(2*pi),1)
near('62.8',20*pi)
near('125.7',40*pi)
near('-15.7',-(20*pi)**2/(80*pi))
near('18',54-36)
near('24',24)
assert 6*4-24==0
near('21',21)
near('27',quad(lambda t:3+2*t*t,[0,3]))
near('4.0',4)
near('78',18+60)
near('2.0',.4*5)
near('8.0',8)
near('10',.4*25)
near('13',hypot(8,10),1)
near('12',3/.25)
near('40',40)
near('20',20)
near('40',sqrt(1600))
near('2.6',25*2*pi/60)
near('68',26*25*2*pi/60,1)
near('245',3.6*26*25*2*pi/60)
near('18.8',6*pi)
near('10',10)
near('4.7',1.5*pi)
near('6.0',6)
near('125',125)
near('-4.0',-400/100)
near('15',15)
near('16',16)
near('15',15)
near('750',.3*2500)
print('05-01 ok')
