from sympy import *
x=symbols('x');S=lambda e,f:solve(Eq(e,f),x)[0];R=Rational;g=lambda a,b:sqrt(a*b)
sh=lambda t,*r:[R(t,sum(r))*i for i in r]
assert R(18,24)==R(3,4) and R(24,8)==3 and R(45,120)==R(3,8)
assert S(x/6,R(10,15))==4 and S(R(3,8),x/20)==R(15,2) and S(x/(x+4),R(3,7))==3 and S((x+4)/9,(x-1)/6)==11
assert sh(180,2,3,4)==[40,60,80] and sh(60,3,4,5)==[15,20,25] and sh(32,5,3)==[20,12]
assert g(4,9)==6 and g(8,18)==12 and g(5,15)==5*sqrt(3) and g(5,20)==10
# practice
assert R(20,35)==R(4,7) and R(36,9)==4 and S(x/9,R(8,12))==6 and S(R(5,8),x/12)==R(15,2) and S(x/(x+6),R(2,5))==4 and S((x+2)/10,(x-1)/4)==3
assert sh(180,1,2,3)==[30,60,90] and sh(48,4,5,7)==[12,15,21] and sh(27,7,2)==[21,6]
assert g(2,8)==4 and g(3,12)==6 and g(6,15)==3*sqrt(10) and g(4,16)==8 and S(4*x,100)==25
# Added examples (numbers above are from before they were added):
assert R(180,45)==4 and R(200,50)==4 and S(3*x,36)==12 and g(3,12)==6
