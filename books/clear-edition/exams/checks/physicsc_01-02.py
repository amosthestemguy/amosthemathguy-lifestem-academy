# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/01-02.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('40',50*cos(radians(37)),1)
near('30',50*sin(radians(37)),1)
near('-17.3',-20*cos(pi/6))
near('10',20*sin(pi/6))
near('8.25',hypot(8,2))
near('5.39',hypot(5,2))
near('71.6',degrees(atan(3)))
near('108.4',degrees(atan2(6,-2)))
near('70.3',degrees(acos(5/sqrt(13*17))))
near('60',40*3*cos(pi/3))
near('10',4*5*sin(pi/6))
near('7',sp.Matrix([3,2,0]).cross(sp.Matrix([4,5,0]))[2])
near('6.5',hypot(6,2.5))
near('22.6',degrees(atan(2.5/6)))
near('6.0',10*cos(radians(53)))
near('8.0',10*sin(radians(53)))
near('34.2',100*sin(radians(20)))
near('6',12/2)
near('5',2*3-1*1)
near('1',6-5)
near('-10',20*cos(radians(120)))
near('17.3',20*sin(radians(120)))
print('01-02 ok')
