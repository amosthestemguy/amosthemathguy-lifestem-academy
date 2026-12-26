# Proofs solved by hand line by line: Ex 1-5; Pr 10-13. Vocabulary: Pr 1,2,5.
from sympy import *
x=symbols('x'); a,b,c=symbols('a b c'); S=lambda e:solve(e,x)[0]
assert solve([a+b-180,c+b-180],[a,c])=={a:180-b,c:180-b} and solve([a+b-90,c+b-90],[a,c])=={a:90-b,c:90-b} and solve([a+b-180,a-b],[a,b])=={a:90,b:90}
def lin(p,q):
    v=S(p+q-180); return v,p.subs(x,v),q.subs(x,v)
def same(p,q):
    v=S(p-q); m=p.subs(x,v); assert m==q.subs(x,v); return v,m
assert 180-64==116 and lin(4*x+20,2*x+40)==(20,100,80) and lin(3*x+12,5*x-4)==(Rational(43,2),Rational(153,2),Rational(207,2))
assert same(2*x+10,4*x-30)==(20,50) and same(4*x+3,6*x-11)==(7,31) and 90-31==59
assert 180-71==109 and same(5*x-12,3*x+8)==(10,38) and lin(7*x+5,3*x+15)==(16,117,63) and same(3*x+25,5*x-15)==(20,85) and same(2*x+30,5*x-15)==(15,60)
# added examples
assert 3*35==105 and 35+40==75 and 105+75==180 and 180-128==52 and 2*(83+97)==360
