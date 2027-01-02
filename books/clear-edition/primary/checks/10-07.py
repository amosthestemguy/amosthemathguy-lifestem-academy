from _ch09_12 import *
from sympy import symbols,solve,Rational as Q
t=T('10-07');x=symbols('x');S=lambda e:solve(e,x)[0]
for k,e in enumerate([x/12-Q(2,3),x/20-Q(3,4),5/x-Q(15,24),x/9-Q(8,12),3*x/4-12,2*x/3-10,x/2+x/3-10,x/3-x/5-4,(x+1)/4-Q(3,2),(x+2)/3-(x-1)/2,x/20-Q(3,4)],1):t.ex(k,S(e))
t.world(S(14/x-Q(2,5)))
for k,e in enumerate([x/10-Q(1,2),3*x/5-18,x/20-Q(2,5),x/4-Q(9,6),7/x-Q(21,30),x/32-Q(3,8),2*x/5-6,x/3+x/4-14,x/3-x/6-2,(x-2)/3-2,(x-3)/5-(x+1)/7,x/8-Q(750,5),x/4+x/6-15],1):t.pr(k,S(e))
t.done()
# fraction bars: touch 3/4 and 6/8; ex1 2/3 and 8/12; ex5 3 of 4; ex6 2 of 3; ex7 5 of 6; pr1 1/2, 5/10; pr2 3 of 5
