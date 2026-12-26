from sympy import *
x=symbols('x')
D=lambda p,q:sqrt((q[0]-p[0])**2+(q[1]-p[1])**2); M=lambda p,q:(Rational(p[0]+q[0],2),Rational(p[1]+q[1],2)); E=lambda p,m:(2*m[0]-p[0],2*m[1]-p[1])
assert [D((1,2),(4,6)),D((-3,0),(2,0)),D((-3,2),(5,-4)),D((-1,3),(3,5))]==[5,5,10,2*sqrt(5)]
assert [M((0,0),(6,8)),M((-2,5),(4,1)),M((-7,-2),(3,-6)),E((1,4),(5,1))]==[(3,4),(1,3),(-2,-4),(9,-2)]
T=lambda f,X:[f(a) for a in X]
assert T(lambda x:2*x-3,range(-1,4))==[-5,-3,-1,1,3] and T(lambda x:x*x-2,range(-2,3))==[2,-1,-2,-1,2] and T(lambda x:abs(x)-1,[-4,-2,0,2,4])==[3,1,-1,1,3]
I=lambda e:(sorted(solve(e,x)),e.subs(x,0))
assert [I((12-3*x)/4),I(2*x-6),I(x**2-9)]==[([4],3),([3],-6),([-3,3],-9)]
# practice (1, 2: signs read by hand)
assert [D((0,0),(6,8)),D((2,3),(10,9)),D((-4,1),(1,13)),D((-2,1),(4,4))]==[10,10,13,3*sqrt(5)]
assert [M((2,3),(10,9)),M((7,-1),(-5,9)),M((3,4),(8,-1)),E((-2,3),(1,-1))]==[(6,6),(1,4),(Rational(11,2),Rational(3,2)),(4,-5)]
assert T(lambda x:-2*x+1,range(-1,3))==[3,1,-1,-3] and T(lambda x:x*x-1,range(-2,3))==[3,0,-1,0,3]
assert [I((10-2*x)/5),I(3*x+9),I(x**2-4)]==[([5],2),([-3],9),([-2,2],-4)]
assert [D((0,0),(4,3)),D((4,3),(8,0)),D((0,0),(8,0))]==[5,5,8]
# added examples: 8, 9, 14, 18
assert D((2,1),(5,5))==5 and [D((0,0),(6,2)),D((6,2),(4,8)),D((0,0),(4,8))]==[2*sqrt(10),2*sqrt(10),4*sqrt(5)] and M((2,5),(7,1))==(Rational(9,2),3)
assert T(lambda x:4-x*x,range(-2,3))==[0,3,4,3,0]
