from fractions import Fraction as F
from sympy import symbols,solve,Rational as R
f=lambda a,b,x:F(a)*F(b)**x
assert [f(1,2,x) for x in(3,0,-2)]==[8,1,F(1,4)] and [f(3,2,x) for x in(0,3,-1)]==[3,24,F(3,2)] and f(1,5,-2)==F(1,25)
h=F(1,2); assert f(5,h,3)==F(5,8) and f(5,h,-2)==20
assert F(3)**-1<1 and 1.5>1>.4
assert [f(1,2,x) for x in range(-2,4)]==[F(1,4),h,1,2,4,8] and [f(1,h,x) for x in range(-3,3)]==[8,4,2,1,h,F(1,4)]
assert [f(1,2,x)-3 for x in range(-1,4)]==[F(-5,2),-2,-1,1,5]
a,b=symbols('a b',positive=True)
S=lambda *p:solve([a*b**x-y for x,y in p],[a,b])
assert S((0,7),(3,189))==[(7,3)] and S((0,5),(2,45))==[(5,3)] and S((0,3),(2,48))==[(3,4)] and S((0,40),(3,5))==[(40,R(1,2))] and S((1,6),(2,18))==[(2,3)]
assert solve(b**3-125)==[5] and solve(b**4-16)==[2]
assert [f(1,2,5),f(1,3,-2),f(4,3,0),f(4,3,2),f(6,2,-1),f(8,h,4),f(8,h,-1)]==[32,F(1,9),4,36,3,h,16]
assert [f(1,3,x) for x in(-1,0,1,2)]==[F(1,3),1,3,9] and 2**0-4==-3
# added examples
assert 4**.5==2 and 4**1.5==8 and [f(3,2,x) for x in(-2,-1,0,1)]==[F(3,4),F(3,2),3,6] and S((1,10),(3,40))==[(5,2)]
assert F(1,2)*3>F(1,2)
