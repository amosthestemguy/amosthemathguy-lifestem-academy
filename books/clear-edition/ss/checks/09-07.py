from sympy import Matrix as M, Rational as R, symbols, solve
x,y=symbols('x y');v=lambda *a:M(a);n=lambda w,d=2:round(float(w.norm()),d)
a,b=v(2,3),v(4,-1)
assert a+b==v(6,2) and a-b==v(-2,4) and v(1,-6)-v(-5,2)==v(6,-8) and 3*v(2,1)==v(6,3) and -2*v(2,1)==v(-4,-2) and 2*a-3*b==v(-8,9)
w=2*v(4,-2)+v(-1,3);assert w==v(7,-1) and n(w)==7.07
w=v(2,5)+v(4,-1);assert w==v(6,4) and n(w)==7.21 and v(7,-2)-v(3,1)==v(4,-3) and v(3,4).norm()==5
assert 2*v(2,5)==v(4,10) and R(6,-4)==R(-9,6) and solve(x*v(1,2)+y*v(3,-1)-v(9,4))=={x:3,y:2} and (v(2,6)+v(8,2))/2==v(5,4) and v(240,70).norm()==250
# practice
a,b=v(3,1),v(1,4);assert a+b==v(4,5) and a-b==v(2,-3) and 4*a==v(12,4) and 3*b-a==v(0,11) and 2*a+5*b==v(11,22) and n(a+b)==6.4
assert v(6,1)+v(2,-7)==v(8,-6) and v(8,-6).norm()==10 and v(5,-4)-v(-1,4)==v(6,-8) and v(9,2)-v(4,5)==v(5,-3) and 3*v(5,4)==v(15,12) and R(-3,2)*v(8,-2)==v(-12,3)
assert solve(x*v(2,1)+y*v(1,-1)-v(7,-1))=={x:2,y:3} and (v(-3,5)+v(7,1))/2==v(2,3) and 2*v(6,-2)-v(4,1)==v(8,-5) and v(-8,-15).norm()==17
w=3*v(3,-4)-v(-2,1);assert w==v(11,-13) and n(w,1)==17.0 and solve(x*v(3,2)+y*v(-1,4)-v(5,8))=={x:2,y:1}
# 18 by hand: PQ+QR=PR, and PR-SR=PR+RS=PS.
