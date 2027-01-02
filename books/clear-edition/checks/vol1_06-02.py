from vol1_ch5_ch6_helper import *
import sympy as S
x=S.symbols('x')
def s(a,b,c,d):                     # a/b = c/d
    r=S.solve(S.Eq(S.nsimplify(a)/b,S.nsimplify(c)/d),x); assert len(r)==1; return Fr(int(r[0].p),int(r[0].q))
yn=lambda a,b,c,d:'Yes' if Fr(a,b)==Fr(c,d) else 'No'
R=S.Rational
E=[yn(6,8,9,12),yn(5,7,15,21),yn(2,3,5,8),s(x,4,6,8),s(3,x,9,12),s(5,8,15,x),s(x,9,2,3),s(4,x,10,25),s(7,x+2,21,27),s(x-1,5,6,10),s(x,x+4,3,5),s(2*x+1,3,x+4,2),
 s(R(21,10),3,x,8),s(150,5,420,x),s(2,15,R(94,10),x),s(6,9,x,45)]
P=[yn(4,6,10,15),yn(3,5,7,12),s(2,7,x,21),s(10,x,4,6),s(x,12,15,36),s(9,4,x,10),s(x+3,8,5,4),s(6,x-2,3,5),s(x,x+6,2,5),s(3*x-1,4,x+3,2),s(3,24,x,60),s(126,7,x,30),s(45,R(3,2),120,x),s(1,25,x,175),s(1,8,R(7,2),x),s(R(3,2),2,x,12)]
check('06-02',E,P)
