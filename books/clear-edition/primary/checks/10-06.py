from _ch09_12 import *
from sympy import symbols,solve,Rational
t=T('10-06');x=symbols('x');S=lambda e:solve(e,x)[0]
for k,e in enumerate([2*x+5-17,3*x+4-16,4*x-3-21,x/2+3-8,3*(x+2)-21,4*(x-1)-20,3*(x+1)+2*x-23,4*x-2*x-8,3*x+2-x-10,4*x-3-2*x-9,2*(x+5)-3*(x-1)],1):t.ex(k,S(e))
t.world(S(3*x+6-27));t.pr(1,2,4,14,S(2*x+4-14));t.pr(2,3,12,S(3*x-x-12))
for k,e in enumerate([2*x+1-11,5*x+3-38,3*x-4-14,x/5-2-4,2*(x+3)-14,5*(x-2)-30,6*x-4*x-10,7*x-3*x-24,5*x-4-2*x-11,2*(3*x-1)-4*(x+2),Rational(5,2)*x+Rational(3,2)-9,5*(x+4)-45],3):t.pr(k,S(e))
t.done()
# balances (bags,ones|bags,ones): touch 2,3|0,11 and 2,0|0,8; ex1 2,5|0,17; ex2 3,4|0,16; ex8 4,0|2,8 then 2,0|0,8; ex9 3,2|1,10 then 2,2|0,10; pr1 2,4|0,14; pr2 3,0|1,12
