# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/06-05.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('6.77e6',RE+4e5)
near('7.67e3',sqrt(G*ME/6.77e6))
near('5550',2*pi*6.77e6/sqrt(G*ME/6.77e6))
near('92',2*pi*6.77e6/sqrt(G*ME/6.77e6)/60,1)
near('4.2e7',(G*ME*86400**2/(4*pi**2))**(1/3))
near('6.6',(G*ME*86400**2/(4*pi**2))**(1/3)/RE)
near('1.4e10',G*ME*1000/2*(1/7e6-1/1.4e7))
near('-1.45e7',.5*8400**2-G*ME/8e6)
near('1.95e7',G*ME/(G*ME/8e6-.5*8400**2)-8e6)
near('3.4e3',8400*8e6/1.95e7)
near('1.9e27',4*pi**2/(G*3.1e-16))
near('8.7',G*ME/6.77e6**2)
near('89',100*(RE/6.77e6)**2,1)
near('6.3e3',sqrt(G*ME/1e7))
near('1.0e4',2*pi*1e7/sqrt(G*ME/1e7))
near('-1.2e10',-G*ME*500/1.6e7)
near('1.2e10',G*ME*500/1.6e7)
near('-1.2e10',-1.2e10)
near('1.0',1)
near('6.4e25',4*pi**2*2.7e25/G/2.5e11)
near('6.3e3',sqrt(8*5e6))
print('06-05 ok')
