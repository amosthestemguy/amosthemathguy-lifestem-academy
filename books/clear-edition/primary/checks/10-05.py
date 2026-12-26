from _ch09_12 import *
from sympy import symbols,solve,Rational
t=T('10-05');x=symbols('x');S=lambda e:solve(e,x)[0]
for k,e in enumerate([x+7-12,x+6-10,x+25-60,x-3-9,x-15-40,3*x-12,4*x-20,7*x-63,x/4-6,x/3-7,2*x-8],1):t.ex(k,S(e))
t.world(S(x+5-17))
t.pr(1,4,10,S(x+4-10));t.pr(2,3,15,S(3*x-15))
for k,e in zip(range(3,12),[x+9-14,x+18-50,x-6-11,x-20-35,5*x-35,8*x-72,x/2-9,x/5-8,x+Rational(5,2)-7]):t.pr(k,S(e))
t.pr(12,6,54,S(6*x-54));t.pr(13,f'-12=29$, {S(x-12-29)}');t.done()
# balances (bags, ones | ones): touch 1,3|7 and 1,0|4; ex1 1,7|12; ex2 1,6|10; ex6 3,0|12; ex7 4,0|20; ex11 2,0|8; pr1 1,4|10; pr2 3,0|15
