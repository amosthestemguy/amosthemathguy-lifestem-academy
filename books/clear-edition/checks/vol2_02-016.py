from sympy import *
from sympy.calculus.util import continuous_domain as cd, function_range as fr
x=symbols('x',real=True); R=S.Reals; oo_=oo
d=lambda f:cd(f,x,R); r=lambda f:fr(f,x,d(f))
O=lambda *a:R-FiniteSet(*a)
assert [d(2*x+1),d(1/(x-5)),d((x+2)/(x**2-9)),d(sqrt(x-3)),d(sqrt(2*x+8))]==[R,O(5),O(-3,3),Interval(3,oo),Interval(-4,oo)]
assert d(sqrt(x+2)).intersect(O(3))==Union(Interval.Ropen(-2,3),Interval.open(3,oo))
assert [r(x**2),r(4-x**2),r(sqrt(x-3)),r(Abs(x)+2)]==[Interval(0,oo),Interval(-oo,4),Interval(0,oo),Interval(2,oo)]
g=lambda f,D:fr(f,x,D)
assert g(x+2,Interval.Ropen(-4,3))==Interval.Ropen(-2,5) and g(x**2-4,Interval(-1,3))==Interval(-4,5) and g(3-x/2,Interval.open(-2,oo))==Interval.open(-oo,4)
# practice
assert [d(4*x-9),d(1/x),d(7/(x+4)),d(8/(x**2-25)),d(sqrt(x)),d(sqrt(x+7)),d(sqrt(3*x-12))]==[R,O(0),O(-4),O(-5,5),Interval(0,oo),Interval(-7,oo),Interval(4,oo)]
assert d(sqrt(x-1)).intersect(O(5))==Union(Interval.Ropen(1,5),Interval.open(5,oo))
assert [r(Abs(x)),r(x**2-6),r(9-x**2),d(sqrt(x-1)+2),r(sqrt(x-1)+2)]==[Interval(0,oo),Interval(-6,oo),Interval(-oo,9),Interval(1,oo),Interval(2,oo)]
assert g(-x-1,Interval.Lopen(-5,4))==Interval.Ropen(-5,4) and g(4-x**2,Interval(-3,2))==Interval(-5,4)
# interval notation examples 1-3 and practice 1-2 checked by hand
# added examples: 4, 11, 16, 20
assert [d(sqrt(5-x)),d(sqrt(x+2)-3),r(sqrt(x+2)-3),g(20-4*x,Interval(0,5))]==[Interval(-oo,5),Interval(-2,oo),Interval(-3,oo),Interval(0,20)] and Interval.open(-oo,3)==(x<3).as_set()
