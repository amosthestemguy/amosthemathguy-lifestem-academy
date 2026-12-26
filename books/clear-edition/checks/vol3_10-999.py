from sympy import symbols,solve,sqrt,Rational as R
x=symbols('x')
assert 180-62==118 and 30*12/12==30 and 4/sqrt(2)==2*sqrt(2) and round(float(2*sqrt(2)),1)==2.8
assert 97+83==180 and solve(4*x+8-6*x+20,x)==[14] and 4*14+8==64==6*14-20
assert R(6,18)==R(5,15) and 2*R(-1,2)==-1 and R(-1,2)*4+5==3
assert R(8-2,3)==R(5+1,3)==2 and 2*1+2!=-1          # same slope, different lines
assert 6/sqrt(2)==3*sqrt(2) and round(float(3*sqrt(2)),1)==4.2
f=lambda t:R(-3,2)*t+R(21,2); assert f(5)==3 and R(5-1,8-2)*R(-3,2)==-1 and 180-115==65
# By hand: 1 (alternate interior angles), 4 (theorem).
