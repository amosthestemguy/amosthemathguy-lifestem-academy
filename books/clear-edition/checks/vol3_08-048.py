from sympy import *
x=symbols('x'); S=lambda e:solve(e,x)[0]; C=lambda a:90-a; T=lambda a:180-a
assert [C(25),T(125),C(38),T(38),T(110),T(63),C(37),T(84),C(61),T(61),T(53),T(42)]==[65,55,52,142,70,117,53,96,29,119,127,138]
def pair(p,q,w):
    v=S(p+q-w); return v,p.subs(x,v),q.subs(x,v)
def vert(p,q):
    v=S(p-q); a=p.subs(x,v); assert a==q.subs(x,v); return v,a,180-a
assert pair(x,3*x+12,180)==(42,42,138) and S(x-4*(90-x))==72 and pair(2*x,7*x,180)==(20,40,140)
assert vert(5*x-20,3*x+16)==(18,70,110) and pair(x+30,2*x,180)==(50,80,100) and vert(4*x+10,6*x-20)==(15,70,110)
assert pair(3*x+10,x+30,180)==(35,115,65) and pair(2*x+5,3*x-15,90)==(20,45,45) and vert(4*x+7,6*x-13)[:2]==(10,47)
assert vert(7*x-15,4*x+30)==(15,90,90) and pair(5*x+6,4*x+12,180)==(18,96,84) and pair(x,5*x,90)==(15,15,75)
assert S(x-(180-x)-30)==105 and S(x-2*(90-x)-20)==Rational(200,3) and S(180-x-4*(90-x))==60
# added examples
assert 100+80==180 and 180-45==3*(90-45) and 180-35==145
