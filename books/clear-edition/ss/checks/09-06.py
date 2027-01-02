from math import *
from sympy import symbols,solve,sqrt as S
x=symbols('x');V=lambda p,q:(q[0]-p[0],q[1]-p[1]);m=lambda v:hypot(*v);g=lambda v:round(degrees(atan2(v[1],v[0])),1)
# examples (1 is read from the grid: A(1,1) B(4,3) C(5,5) D(1,4))
assert V((1,1),(4,3))==(3,2) and V((5,5),(1,4))==(-4,-1) and V((1,2),(5,5))==(4,3) and V((3,5),(1,2))==(-2,-3) and V((2,3),(8,2))==(6,-1)
assert m((3,4))==5 and m((-5,12))==13 and S(4+16)==2*S(5) and round(m((2,4)),2)==4.47 and m(V((1,1),(4,5)))==5 and set(solve(x**2+64-100))=={6,-6}
assert g((4,3))==36.9 and g((-3,4))==126.9 and round(degrees(atan(4/3)),1)==53.1 and m((5,12))==13 and round(degrees(atan(5/12)),1)==22.6
assert 4-1==3 and V((1,1),(3,4))==V((5,2),(7,5))==(2,3) and m(V((2,3),(50,58)))==73
# practice (8 is read from the grid: P(1,4) Q(6,1) R(6,4) S(3,5))
assert m((6,8))==10 and m((-8,15))==17 and S(9+36)==3*S(5) and V((2,1),(7,4))==(5,3) and V((4,-2),(-1,6))==(-5,8) and V((5,1),(2,8))==(-3,7) and V((-1,5),(3,3))==(4,-2)
assert V((1,4),(6,1))==(5,-3) and V((6,4),(3,5))==(-3,1) and m(V((2,3),(7,15)))==13 and 2*-3==-6 and -2+3==1
assert g((2,2))==45 and g((5,2))==21.8 and g((-1,sqrt(3)))==120 and set(solve(81+x**2-225))=={12,-12} and set(solve(x**2+(x+1)**2-25))=={3,-4}
assert V((0,2),(2,6))==V((4,1),(6,5)) and m((60,80))==100 and round(degrees(atan(60/80)))==37
