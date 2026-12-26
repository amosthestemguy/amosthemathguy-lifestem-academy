from sympy import *
R=Rational; t=symbols('t'); r3=sqrt(3); A=[0,pi/6,pi/4,pi/3,pi/2]
T=lambda f:[simplify(f(a)) for a in A]
assert T(tan)==[0,r3/3,1,r3,zoo] and T(cot)==[zoo,r3,1,r3/3,0] and T(sec)==[1,2*r3/3,sqrt(2),2,zoo] and T(csc)==[zoo,2,sqrt(2),2*r3/3,1]
assert [tan(pi),csc(pi),tan(5*pi/6),sec(5*pi/3),cot(3*pi/4),csc(3*pi/2)]==[0,zoo,-r3/3,2,-1,-1]
def six(s,c): assert s*s+c*c==1; return s,c,s/c,c/s,1/c,1/s   # sin cos tan cot sec csc
c=R(5,13); assert six(-sqrt(1-c*c),c)==(R(-12,13),c,R(-12,5),R(-5,12),R(13,5),R(-13,12))
assert six(R(4,5),R(3,5))==(R(4,5),R(3,5),R(4,3),R(3,4),R(5,3),R(5,4))
s=R(-3,5); z=six(s,-sqrt(1-s*s)); assert (z[1],z[2],z[4])==(R(-4,5),R(3,4),R(-5,4))
z=six(R(-5,13),R(12,13)); assert z[2]==R(-5,12)
I=lambda l,r:all(abs(N((l-r).subs(t,v)))<1e-12 for v in(.3,1.1,2.4,4.0,5.5))
assert I((1-cos(t)**2)*csc(t),sin(t)) and I(cos(t)*tan(t),sin(t)) and I(tan(t)*csc(t)/sec(t),Integer(1)) and I(sec(t)**2-tan(t)**2,Integer(1))
# practice
assert [sec(0),csc(pi/2),cot(pi/4),tan(pi/2),csc(pi/6),tan(2*pi/3),sec(3*pi/4),cot(7*pi/6),csc(-pi/4)]==[1,1,1,zoo,2,-r3,-sqrt(2),r3,-sqrt(2)]
s=R(8,17); assert six(s,-sqrt(1-s*s))==(s,R(-15,17),R(-8,15),R(-15,8),R(-17,15),R(17,8))
c=R(-3,5); z=six(-sqrt(1-c*c),c); assert (z[0],z[2],z[5])==(R(-4,5),R(4,3),R(-5,4))
z=six(R(-7,25),R(-24,25)); assert z[2]==R(7,24)
assert I(sin(t)*cot(t),cos(t)) and I((1-sin(t)**2)*sec(t),cos(t)) and I(csc(t)/sec(t),cot(t)) and I(1+cot(t)**2,csc(t)**2)
# added examples
import sympy as sp; _r=sp.pi/180; _t=sp.Symbol('t')
assert sp.csc(sp.pi/4)==sp.sqrt(2) and sp.tan(240*_r)==sp.sqrt(3) and all(abs(sp.N(((sp.sec(v)**2-1)*sp.cot(v)-sp.tan(v))))<1e-9 for v in(.4,1.1,2.5,4))
