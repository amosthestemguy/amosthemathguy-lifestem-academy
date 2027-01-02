from _v2ch56 import *
ex,pr=load('05-999'); x=Symbol('x'); R=Rational
A=L('(2x+3)(x-1)'); assert eq(A,L('2x^2-2x+3x-3')) and eq(A,L('2x^2+x-3')) and A.subs(x,5)==52==13*4
assert 3*10**8*60==L('1.8*10^{10}') and eq(L('(9x+2)-(3x-1)-(4x+5)'),L('2x-2'))
sol=[(3*x+2)**2,(5*x**2)**3,(2*x+3)+(x**2-1)+(3*x+4),(-2*x**2+120*x)-(40*x+300),cancel((6*x**2+11*x-10)/(2*x+5)),R(15*10**10)/(3*10**8),R(5,10**5)*4*10**6,(x+3)*(x-3),x*(12-2*x)*(16-2*x),R(1,2**5)]
for i,((q,a),s) in enumerate(zip(pr,sol),1): assert eq(L(mth(a)[0]),s),(i,q,a)
assert sol[3].subs(x,10)==300 and eq(x**2-sol[7],9) and len(pr)==10
print(len(ex),len(pr))
