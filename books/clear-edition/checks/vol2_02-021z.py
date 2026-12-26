from sympy import *
x=symbols('x'); r=Rational
C=r(5,2)+r(7,4)*x; assert C.subs(x,8)==r(33,2) and solve(C-20,x)==[10]
d=r(4,5)*x;c=x-5; assert c.subs(x,d.subs(x,60))==43 and d.subs(x,c.subs(x,60))==44
assert solve(r(9,5)*x+32-68,x)==[20]
assert sqrt((10-2)**2+(9-3)**2)==10 and ((2+10)/2,(3+9)/2)==(6,6) and solve(12*x+5-89,x)==[7] and 9*20==180
h=80-16*x**2; assert (h.subs(x,2)-h.subs(x,0))/2==-32 and r(32-14,8-2)==3 and r(7,2)*45*6-20==925 and r(3,4)*(80-10)==r(105,2)
assert abs(85-120)==abs(155-120)==35 and 96/r(6,5)==80 and solve(45*x+80-305,x)==[5]
# added examples: 4, 5, 6, 7
assert sqrt((9+3)**2+(6-1)**2)==13 and (r(-3+9,2),r(1+6,2))==(3,r(7,2)) and r(20-8,10-6)==3 and 4*50==200 and 200*r(11,10)==220 and 220*r(9,10)==198
