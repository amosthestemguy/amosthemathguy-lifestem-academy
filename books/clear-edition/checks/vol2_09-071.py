from sympy import *
x=symbols('x');h=Rational(1,2)
for b,c in [(6,9),(-10,25),(5,Rational(25,4)),(4,4),(-12,36),(7,Rational(49,4))]:
    assert Rational(b,2)**2==c and expand((x+Rational(b,2))**2-(x**2+b*x+c))==0
def q(a,b,c,m,d): # roots m +- d
    assert {simplify(s) for s in solve(a*x**2+b*x+c)}=={simplify(m+d),simplify(m-d)},(a,b,c)
for t in [(1,6,5,-3,2),(1,8,-9,-4,5),(1,-6,2,3,sqrt(7)),(1,5,-3,-5*h,sqrt(37)/2),(1,-4,13,2,3*I),(2,12,10,-3,2),(2,-8,3,2,sqrt(10)/2),(3,6,-1,-1,2*sqrt(3)/3),
 (1,2,-8,-1,3),(1,6,-7,-3,4),(1,-10,21,5,2),(1,-4,-1,2,sqrt(5)),(1,10,22,-5,sqrt(3)),(1,3,-1,-3*h,sqrt(13)/2),(1,-2,10,1,3*I),(2,4,-16,-1,3),(2,12,5,-3,sqrt(26)/2),(3,-12,7,2,sqrt(15)/3)]: q(*t)
for b,c,hh,k in [(-6,11,3,2),(4,-1,-2,-5),(-8,16,4,0),(-2,5,1,4),(10,18,-5,-7)]: assert expand(x**2+b*x+c-(x-hh)**2-k)==0
assert factor(x**2+8*x+16)==(x+4)**2
# added examples
assert expand((x-3*h)**2)==x**2-3*x+Rational(9,4) and expand((x+3*h)**2-Rational(5,4))==x**2+3*x+1
q(1,4,-12,-2,4); q(4,-8,-5,1,3*h)
