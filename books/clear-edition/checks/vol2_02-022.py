from sympy import *
x=symbols('x'); r=Rational
def L(p,q): m=r(q[1]-p[1],q[0]-p[0]); return expand(m*(x-p[0])+p[1])
z=lambda f:solve(f,x)[0]
f=2*x-5; assert (f.subs(x,0),f.subs(x,4),z(f))==(-5,3,r(5,2)) and z(-r(3,5)*x+2)==r(10,3) and z(-x+3)==3
S=lambda e,y=symbols('y'):expand(solve(e(y),y)[0])
assert S(lambda y:2*x+3*y-12)==-r(2,3)*x+4
lin=lambda X,Y:len({r(Y[i+1]-Y[i],X[i+1]-X[i]) for i in range(len(X)-1)})==1
assert lin([0,2,4,6],[1,7,13,19]) and L((0,1),(2,7))==3*x+1 and not lin([0,1,2,3],[2,4,8,16])
assert [L((-2,7),(4,-5)),L((1,4),(5,16)),L((-1,4),(3,-4))]==[-2*x+3,3*x+1,-2*x+2] and (3*x+1).subs(x,10)==31 and z(-2*x+2)==1
assert [r(3,2)*k-1 for k in (0,2,4)]==[-1,2,5] and z(-2*x+4)==2 and L((0,2),(3,1))==-x/3+2 and z(2-x/3)==6
# practice
assert (4*5-3,-3*4+8,z(6*x+9),z(r(3,4)*x-6))==(17,-4,-r(3,2),8) and S(lambda y:5*x-2*y-10)==r(5,2)*x-5
assert lin([0,1,2,3],[9,5,1,-3]) and L((0,9),(1,5))==-4*x+9 and not lin([0,1,2,3],[0,1,4,9])
assert [L((0,1),(2,9)),L((3,2),(6,-7)),L((2,11),(6,23)),L((-4,1),(2,4)),L((0,1),(1,3))]==[4*x+1,-3*x+11,3*x+5,x/2+3,2*x+1]
assert (3*10+5,z(x/2+3),z(-r(2,5)*x+7-1),z(r(2,3)*x-2),2*-2+1)==(35,-6,15,3,-3)
# added examples: 7, 12, 13, 17
assert lin([1,2,4,5],[3,5,9,11]) and L((1,3),(5,11))==2*x+1 and (-x/2+4).subs(x,6)==1 and z(r(3,4)*x+5-11)==8 and L((0,-3),(4,0))==r(3,4)*x-3
