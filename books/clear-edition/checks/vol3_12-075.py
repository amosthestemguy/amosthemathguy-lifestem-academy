from sympy import *
x=symbols('x');S=lambda e,f:solve(Eq(e,f),x)[0]
c=lambda *p:tuple(Triangle(*map(Point,p)).centroid);H=lambda *p:tuple(Triangle(*map(Point,p)).orthocenter)
R=Rational;alt=lambda a,b:R(a*b)/sqrt(a*a+b*b)
assert 12/2==6 and 12+6==18 and (R(2,3)*21,R(1,3)*21)==(14,7) and (2*4.5,3*4.5)==(9,13.5)
v=S(4*x,2*(x+3));assert (v,4*v+v+3)==(3,18)
assert c((-2,1),(4,7),(7,-2))==(3,2) and c((2,1),(8,3),(5,11))==(5,5) and c((1,2),(6,3),(2,7))==(3,4)
assert H((0,0),(6,0),(2,4))==(2,2) and H((0,0),(4,0),(1,3))==(1,1) and H((0,0),(8,0),(2,3))==(2,4)
assert (Point(0,0)-Point(2,3)).dot(Point(8,0)-Point(2,3))<0 and alt(9,12)==R(72,10)
# practice
assert 10/2==5 and (33*2/3,33/3)==(22,11) and 2*8==16
v=S(6*x,2*(2*x+5));assert (v,6*v+2*v+5)==(5,45)
assert c((-2,1),(4,5),(1,-3))==(1,1) and c((2,5),(-4,1),(8,0))==(2,2) and c((0,0),(12,0),(6,9))==(6,3) and c((0,0),(5,1),(1,8))==(2,3)
assert H((0,0),(10,0),(4,6))==(4,4) and H((0,0),(6,0),(3,9))==(3,1) and H((0,0),(5,0),(0,7))==(0,0) and H((0,0),(9,0),(3,2))==(3,9)
assert alt(6,8)==R(48,10) and R(2*40,16)==5
# Added examples (numbers above are from before they were added):
assert (R(2,3)*24,R(1,3)*24)==(16,8) and c((-1,-2),(3,4),(7,1))==(3,1) and R(2*30,12)==5
