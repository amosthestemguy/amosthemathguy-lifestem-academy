from _c10 import *
ex,pr=load('10-05'); assert (len(ex),len(pr))==(11,15)
for n,(q,b) in enumerate(ex[:10],1):
    chain(q,b)
    if n<10: assert isfac(cl(rows(b)[-1][1:])),n
a,c,x=symbols('a c x')
for q,_ in ex[:4]: # the two numbers multiply to a*c and add to b
    A,B,C=Poly(L(mth(q)[0])).all_coeffs(); m,n=roots(x**2-B*x+A*C); assert m*n==A*C and m+n==B
assert (15*-4,15-4)==(6*-10,11)
assert factor(x**2+9)==x**2+9 # example 11
assert Rational(22,7)*(40**2-30**2)==Rational(22,7)*70*10==2200
for q,a in pr[:14]: exact(q,a,mth(q)[0][0:2] not in('51','78'))
assert 85**2-15**2==100*70==7000; print('ok')
# picture, example 6: x=10 drawn, 7 by 7 cut out, strips 3 wide: area 10*3+7*3 = (10+7)(10-7)
assert 100-49==17*3
