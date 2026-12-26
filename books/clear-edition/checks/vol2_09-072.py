from sympy import *
x,k,a,b,c=symbols('x k a b c');h=Rational(1,2)
def q(e,A):
    assert {simplify(s) for s in solve(e,x)}=={simplify(s) for s in A},(e,solve(e,x))
D=lambda e:discriminant(e,x)
for e,abc in [(2*x**2-3*x+1,[2,-3,1]),(x**2-4*x+4,[1,-4,4]),(5*x**2-7,[5,0,-7]),(4*x**2-(x+6),[4,-1,-6])]: assert Poly(e,x).all_coeffs()==abc
for e,A in [(2*x**2+5*x-3,[h,-3]),(x**2-5*x+6,[2,3]),(3*x**2+5*x-2,[Rational(1,3),-2]),(2*x**2+3*x-7,[(-3+sqrt(65))/4,(-3-sqrt(65))/4]),(x**2-4*x-1,[2+sqrt(5),2-sqrt(5)]),
 (9*x**2-12*x+4,[Rational(2,3)]),(x**2-4*x+4,[2]),(x**2-2*x+5,[1+2*I,1-2*I]),(x**2-4*x+13,[2+3*I,2-3*I]),(3*x**2-2*x+5,[(1+I*sqrt(14))/3,(1-I*sqrt(14))/3]),
 (x**2-7*x+10,[5,2]),(2*x**2-x-6,[2,-3*h]),(4*x**2+4*x-3,[h,-3*h]),(x**2+3*x-5,[(-3+sqrt(29))/2,(-3-sqrt(29))/2]),(x**2-6*x+4,[3+sqrt(5),3-sqrt(5)]),
 (2*x**2+4*x-1,[(-2+sqrt(6))/2,(-2-sqrt(6))/2]),(4*x**2-12*x+9,[3*h]),(x**2+10*x+25,[-5]),(x**2-6*x+10,[3+I,3-I]),(x**2+4*x+20,[-2+4*I,-2-4*I]),(2*x**2-2*x+1,[(1+I)/2,(1-I)/2])]: q(e,A)
assert [D(x**2+x+1),D(x**2-3*x-4),D(x**2+2*x+1),D(2*x**2+x+3),D(x**2-7*x+2)]==[-3,25,0,-23,41]
assert set(solve(D(x**2+k*x+9),k))=={6,-6} and set(solve(D(x**2+k*x+16),k))=={8,-8}
X=(-b+sqrt(b*b-4*a*c))/(2*a); assert simplify(a*X**2+b*X+c)==0
# added examples
assert Poly(x**2+2-6*x,x).all_coeffs()==[1,-6,2] and solve(D(x**2-6*x+k),k)==[9]
q(x**2-3*x-10,[5,-2]); q(4*x**2+20*x+25,[-5*h])
