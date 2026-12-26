from math import sqrt
from sympy import symbols,solve
x=symbols('x')
assert (180-110)/2==35 and sqrt(13**2-5**2)==12 and 90-63==27
assert 108/3==36 and solve(4*x+20-180,x)==[40] and sqrt(17**2-8**2)==15 and (180-54)/2==63
assert (36-10)/2==13 and sqrt(13**2-5**2)==12 and solve(3*x+1-10,x)==[3] and (2+3,-(1-4))==(5,3)
# By hand: 4 (SAS, CPCTC), 8 (SSS), 9 (ASA, CPCTC).
