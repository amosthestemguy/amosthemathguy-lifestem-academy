# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/03-04.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('6.0',sqrt(2*g*1.8))
near('0.45',.9*.5)
near('3.0',sqrt(9))
near('4.0',2+.2*9/.9)
near('1.0',1000*.01/10)
near('2.8',sqrt(8))
near('9.0',25-16)
near('0.40',16/40)
near('0.38',(-2+sqrt(4+1600))/100)
near('0.40',sqrt(16/100))
X=(-2+sqrt(4+1600))/100
near('6.48',50*X*X-2*X)
near('3.6',sqrt(2*(50*X*X-2*X)))
near('1.12e4',sqrt(2*G*ME/RE))
near('36',sqrt(1300),1)
near('130',3.6*sqrt(1300),1)
near('10',sqrt(100))
near('3.2',64/20)
near('15',sqrt(225))
near('2.0',sqrt(4))
near('4.5',sqrt(20))
near('9.0',.3*30)
near('22.5',60-37.5)
near('3.6',36/20/.5)
near('5.0',2.5*2)
near('0.10',(1+sqrt(1+4*110))/220)
near('5170',sqrt(2*G*6e23/3e6))
print('03-04 ok')
