from sympy import *
t=symbols('t',real=True);h=pi/2
T=lambda x,y,*v:[(sympify(x).subs(t,q),sympify(y).subs(t,q)) for q in v]
assert T(t,t**2-3,-2,-1,0,1,2)==[(-2,1),(-1,-2),(0,-3),(1,-2),(2,1)] and T(3+t,1+2*t,0,1,2)==[(3,1),(4,3),(5,5)] and all(b==2*a-5 for a,b in T(3+t,1+2*t,0,1,2)) and T(t**2,t,-2,-1,0,1,2)==[(4,-2),(1,-1),(0,0),(1,1),(4,2)]
assert T(5*cos(t),5*sin(t),0,h,pi)==[(5,0),(0,5),(-5,0)] and T(2*sin(t),2*cos(t),0,h,pi)==[(0,2),(2,0),(0,-2)] and T(2*cos(t),2*sin(t),h,pi,3*h)==[(0,2),(-2,0),(0,-2)]
def turn(x,y): return sign(simplify(x*diff(y,t)-y*diff(x,t)))       # +1 counterclockwise, -1 clockwise
assert turn(5*cos(t),5*sin(t))==1 and turn(2*sin(t),2*cos(t))==-1 and turn(3*sin(t),3*cos(t))==-1 and turn(4*sin(t),4*cos(t))==-1
assert T(1+3*t,2-6*t,0,1)==[(1,2),(4,-4)] and T(2+4*t,1+8*t,0,1)==[(2,1),(6,9)] and simplify((2+6*cos(t)-2)**2+(-1+6*sin(t)+1)**2)==36 and T(3*sin(t),3*cos(t),0,h)==[(0,3),(3,0)]
assert T(t,2*t,0,1,2)==[(0,0),(1,2),(2,4)] and T(1-t,t**2,-1,0,1)==[(2,1),(1,0),(0,1)] and T(t-1,3*t,0,2)==[(-1,0),(1,6)]
assert T(3*cos(t),3*sin(t),0)==[(3,0)] and T(4*sin(t),4*cos(t),0,h,pi)==[(0,4),(4,0),(0,-4)] and T(cos(t),sin(t),pi,3*h,2*pi)==[(-1,0),(0,-1),(1,0)]
assert T(2*t,3+4*t,0,1)==[(0,3),(2,7)] and T(1+6*t,2-6*t,0,1)==[(1,2),(7,-4)] and simplify((2*cos(t))**2+(2*sin(t))**2)==4
x,y=symbols('x y',real=True);assert set(solve([y-x**2,x-y**2],[x,y]))=={(0,0),(1,1)}
# x=t,y=t^2 ; x=t,y=3 ; x=2,y=t: directions read from dx/dt=1 or dy/dt=1
# added examples
import math as _m
assert (3*_m.sin(0),3*_m.cos(0))==(0,3) and abs(3*_m.cos(_m.pi/2))<1e-9 and [(1+4*t,5-2*t) for t in(0,.5,1)]==[(1,5),(3,4),(5,3)] and round(max(12+10*_m.sin(k/1000) for k in range(6284)),4)==22
