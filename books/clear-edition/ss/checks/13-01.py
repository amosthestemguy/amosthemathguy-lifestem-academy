from sympy import *
x,h,t=symbols('x h t')
L=lambda e,a,v=x:limit(e,v,a)
f=(x**2-9)/(x-3)
for a in('2.9','2.99','2.999','3.001','3.01','3.1'):assert f.subs(x,Rational(a))==Rational(a)+3
assert L(f,3)==6 and L(3*x**2+1,2)==13 and L((x**2+4*x-5)/(x-1),1)==6 and L((6*h+h**2)/h,0,h)==6
ch=lambda a,b:(Rational(b)**2-Rational(a)**2)/(Rational(b)-Rational(a))
assert [ch('1',b) for b in('3','2','1.5','1.1')]==[4,3,Rational('2.5'),Rational('2.1')] and expand(simplify(((1+h)**2-1)/h))==2+h
fp=lambda e:expand(limit(expand((e.subs(x,x+h)-e)/h),h,0))
assert fp(x**2)==2*x and fp(5*x)==5 and fp(3*x**2-4*x)==6*x-4 and fp(x**3)==3*x**2 and fp(2*x**2+5)==4*x and 4*3==12
assert expand(((5+h)**2-25)/h)==10+h
# practice
assert [L(e,a) for e,a in((2*x+3,4),((x**2-25)/(x-5),5),((x**2+x-6)/(x-2),2),((x**2+7*x)/x,0),((x**2-1)/(x+1),-1),((x**2-5*x+6)/(x-3),3))]==[11,10,5,7,-2,1] and L((8*h-3*h**2)/h,0,h)==8
assert ch('2','5')==7 and ch('2','2.1')==Rational('4.1') and expand(((2+h)**2-4)/h)==4+h
for e,d in((7*x,7),(4*x**2,8*x),(x**2+3*x,2*x+3),(x**2-6*x+1,2*x-6),(5-x**2,-2*x),(2*x**3,6*x**2),(3*x**2+2*x,6*x+2)):assert fp(e)==d
assert 6*2+2==14 and simplify(limit(simplify((1/(x+h)-1/x)/h),h,0)+1/x**2)==0
print('ok')
