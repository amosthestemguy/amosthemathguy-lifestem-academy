# Made by exams/physicsc/tool.py from the %! lines in exams/physicsc/05-03.tex. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))

near('1.25',1.25)
near('2.0',2)
near('16',16)
near('25',25)
x,L=symbols('x L',positive=True)
assert integrate(x**2/L,(x,-L/2,L/2))==L**2/12 and integrate(x**2/L,(x,0,L))==L**2/3
r,R=symbols('r R',positive=True)
assert integrate(2*r**3/R**2,(r,0,R))==R**2/2
b,x,L=symbols('b x L',positive=True)
assert simplify(integrate(b*x**3,(x,0,L))-integrate(b*x,(x,0,L))*L**2/2)==0
near('1.44',1.44)
near('2.92',.04+2.88)
near('4.36',1.44+.04+2.88)
assert Rational(1,2)-Rational(1,32)==Rational(15,32)
near('3.44',.5625+2.88)
near('0.74',.5625+.18)
near('2.0',2)
near('8.0',4*2)
near('8.0',2*4)
near('2.0',6*4/12)
near('8.0',6*4/3)
near('1.0',.5*8*.25)
near('0.020',.4*5*.01)
near('7.5',3+4.5)
assert Rational(1,12)+Rational(1,16)==Rational(7,48)
x=symbols('x')
assert integrate(x**4,(x,0,1))/integrate(x**2,(x,0,1))==Rational(3,5)
assert Rational(1,12)+Rational(9,4)==Rational(7,3)
print('05-03 ok')
