# Classify/name problems checked by hand: Ex 1-4, Pr 1-3, 5.
from sympy import *
x=symbols('x'); S=lambda e:solve(e,x)[0]
def part(p,q,w):
    v=S(p+q-w); a,b=p.subs(x,v),q.subs(x,v); assert a+b==w and a>0 and b>0; return v,a,b
def bis(p,q):
    v=S(p-q); a=p.subs(x,v); assert a==q.subs(x,v)>0; return v,2*a
assert 25+40==65 and 115-68==47 and 70/2==35
assert part(3*x+7,2*x-2,80)==(15,52,28) and part(2*x+5,3*x-10,100)==(21,47,53)
assert bis(5*x-12,3*x+10)==(11,86) and bis(4*x+3,6*x-11)==(7,62)
assert 90/2==45 and 34+52==86 and 91-29==62 and 124/2==62 and 180-112==68 and (180-84)/2==48
assert part(2*x+10,3*x,140)==(26,62,78) and part(4*x+1,2*x+8,75)==(11,45,30)
assert bis(3*x+5,5*x-11)==(8,58) and bis(7*x-6,4*x+18)==(8,100)
# added examples
assert 360/12*5==150 and 2*41==82
