from sympy import *
x,y=symbols('x y');R=Rational
def cr(e):                               # centre and r^2 found from the expanded equation
    p=Poly(expand(e),x,y);A=p.coeff_monomial(x**2);assert A==p.coeff_monomial(y**2)
    h,k=-p.coeff_monomial(x)/(2*A),-p.coeff_monomial(y)/(2*A);return h,k,h*h+k*k-p.coeff_monomial(1)/A
C=lambda h,k,r2:(x-h)**2+(y-k)**2-r2
d2=lambda p,q:(p[0]-q[0])**2+(p[1]-q[1])**2
assert expand((x-2)**2+(y+1)**2-9-C(2,-1,3**2))==0 and cr((x-4)**2+(y+1)**2-7)==(4,-1,7) and cr((x+3)**2+(y-4)**2-36)==(-3,4,36)
def dia(p,q): m=(R(p[0]+q[0],2),R(p[1]+q[1],2));return m+(d2(m,p),)
assert d2((-2,3),(1,7))==25 and dia((-1,2),(5,10))==(2,6,25) and d2((3,1),(6,5))==25 and dia((-4,1),(2,9))==(-1,5,25)
assert cr((x-5)**2+(y+2)**2-49)==(5,-2,49) and cr(x**2+(y-3)**2-20)==(0,3,20) and sqrt(20)==2*sqrt(5) and 9==9 and 2**2+2**2==8
for e,w in((x**2+y**2+10*x-4*y+20,(-5,2,9)),(x**2+y**2+6*x-10*y+18,(-3,5,16)),(2*x**2+2*y**2-12*x+8*y-6,(3,-2,16)),(x**2+y**2-9,(0,0,9)),((x+1)**2+(y-5)**2-16,(-1,5,16)),(x**2+(y+6)**2-5,(0,-6,5)),((x-5)**2+(y+1)**2-16,(5,-1,16)),((x+7)**2+y**2-12,(-7,0,12)),(x**2+y**2-6*x+8*y-11,(3,-4,36)),(x**2+y**2+10*x-4*y+13,(-5,2,16)),(x**2+y**2-8*y,(0,4,16)),(3*x**2+3*y**2+6*x-18*y+3,(-1,3,9))): assert cr(e)==w,e
assert {(s[x],s[y]) for s in solve([y-x,x**2+y**2-8],[x,y],dict=True)}=={(2,2),(-2,-2)} and {(s[x],s[y]) for s in solve([y-x,x**2+y**2-50],[x,y],dict=True)}=={(5,5),(-5,-5)}
assert (-3)**2+4**2==25     # picture 14: centre (-1,2), through (2,2): r=3
# added examples
import sympy as sp; _x,_y=sp.symbols('x y')
assert 6**2+8**2==100 and sp.expand((_x+1)**2+_y**2+4)==_x**2+_y**2+2*_x+5 and sp.expand((_x+4)**2+(_y-1)**2).subs({_x:-4+5,_y:1})==25
