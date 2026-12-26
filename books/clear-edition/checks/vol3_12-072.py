from sympy import *
x=symbols('x');a,b,c=symbols('a b c',positive=True);S=lambda e,f:solve(Eq(e,f),x)[0]
P=Point;m=lambda p,q:P(p).midpoint(P(q));d=lambda p,q:simplify(P(p).distance(P(q)));s=lambda p,q:simplify(Line(P(p),P(q)).slope)
assert Rational(18,2)==9 and 2*7==14
v=S(2*(3*x+1),5*x+16);assert (v,3*v+1,5*v+16)==(14,43,86)
v=S(2*(3*x-2),2*x+14);assert (v,3*v-2,2*v+14)==(Rational(9,2),Rational(23,2),23)
assert (10+16+12)/2==19
def mids(A,B,C):M,N=m(A,C),m(B,C);assert s(M,N)==s(A,B);assert 2*d(M,N)==d(A,B);return M,N,d(M,N),d(A,B)
assert mids((0,0),(8,0),(2,6))==(P(1,3),P(5,3),4,8)
assert mids((0,0),(8,0),(4,6))==(P(2,3),P(6,3),4,8)
assert mids((0,0),(8,2),(2,6))==(P(1,3),P(5,4),sqrt(17),2*sqrt(17)) and s((0,0),(8,2))==Rational(1,4)
hyp=lambda p,q:(m(p,q),{d(m(p,q),t) for t in [(0,0),p,q]})
assert hyp((6,0),(0,8))==(P(3,4),{5}) and hyp((2*a,0),(0,2*b))==(P(a,b),{sqrt(a**2+b**2)})
M,N=m((0,0),(2*b,2*c)),m((2*a,0),(2*b,2*c));assert M==P(b,c) and N==P(a+b,c) and d(M,N)==a
# practice
assert 26/2==13 and 2*9==18 and 22/2==11
v=S(2*(2*x+3),5*x-1);assert (v,2*v+3,5*v-1)==(7,17,34)
v=S(2*(x+4),3*x-5);assert (v,v+4,3*v-5)==(13,17,34)
assert [i/2 for i in(14,18,20)]==[7,9,10] and 46/2==23
assert m((-3,7),(5,-1))==P(1,3) and m((0,0),(6,4))==P(3,2)
assert mids((0,0),(10,0),(4,8))==(P(2,4),P(7,4),5,10)
assert mids((-4,-2),(4,-2),(0,4))==(P(-2,1),P(2,1),4,8)
mids((0,0),(10,2),(4,6));assert s((0,0),(10,2))==Rational(1,5)
assert hyp((10,0),(0,24))==(P(5,12),{13}) and hyp((a,0),(0,a))==(P(a/2,a/2),{sqrt(2)*a/2})
# Added examples (numbers above are from before they were added):
assert 60/2==30 and 2*10==20 and hyp((12,0),(0,16))==(P(6,8),{10})
