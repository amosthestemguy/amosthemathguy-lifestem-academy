from sympy import *
x=symbols('x');S=lambda e,f:solve(Eq(e,f),x)[0]
rr=lambda a,b:Rational(a+b-sqrt(a*a+b*b),2);r=lambda A,*s:Rational(2*A,sum(s))
def heron(a,b,c):s=Rational(a+b+c,2);return sqrt(s*(s-a)*(s-b)*(s-c))
def eq(e,f):v=S(e,f);assert e.subs(x,v)==f.subs(x,v);return v,e.subs(x,v)
assert S(5*x,20)==4 and eq(3*x+2,5*x-8)==(5,17) and eq(2*x+3,4*x-9)==(6,15)
v,h=eq(3*x+8,5*x-12);assert (v,h,2*h)==(10,38,76)
assert sqrt(10**2-6**2)==8 and rr(6,8)==2 and rr(9,12)==3 and rr(3,4)==1==r(6,3,4,5)
assert heron(13,14,15)==84==14*12/2 and r(84,13,14,15)==4
# practice (1, 6, 7, 8, 14 are the theorems)
assert S(4*x,28)==7 and eq(4*x-5,2*x+9)==(7,23) and eq(7*x-6,4*x+9)==(5,29)
assert 2*eq(4*x+1,6*x-15)[1]==66 and sqrt(13**2-5**2)==12
assert [rr(5,12),rr(8,15),rr(20,21)]==[2,3,6]
assert heron(10,10,12)==48 and r(48,10,10,12)==3
# Added examples (numbers above are from before they were added):
assert eq(2*x+1,3*x-4)==(5,11) and sqrt(15**2+8**2)==17 and rr(7,24)==3
