from sympy import *
x=symbols('x'); s=lambda e:solve(e,x)[0]; R=Rational
m=lambda a,b:R(a+b,2); A=lambda h,a,b:h*m(a,b); iso=lambda a,b,l:sqrt(l*l-R(b-a,2)**2)
assert (m(14,22),2*14-9,s((2*x+8)/2-13),A(9,14,22))==(18,19,9,162) and 180-64==116
v=s(8*x+20-180); assert (v,3*v+8,5*v+12)==(20,68,112)
v=s(5*x-10-3*x-2); assert (v,5*v-10)==(6,20)
assert iso(10,22,10)==8 and A(8,10,22)==128 and R(360-120-50,2)==95 and R(8*14,2)==56
assert sqrt(36+16)==2*sqrt(13) and sqrt(36+81)==3*sqrt(13)
# practice
assert (m(8,12),18-5,s(2*x-24),A(7,16,10),180-57)==(10,13,12,91,123)
v=s(6*x-180); assert (v,2*v+10,4*v-10)==(30,70,110)
v=s(7*x-3-4*x-18); assert 7*v-3==46
assert iso(6,16,13)==12 and A(12,6,16)==132 and R(140,2)==70 and R(360-160,2)==100 and 360-290==70 and (sqrt(25+144),sqrt(144+256))==(13,20)
# Added examples (numbers above are from before they were added):
assert m(6,20)==13 and A(20,30,50)==800 and R(1,2)*10*12==60
