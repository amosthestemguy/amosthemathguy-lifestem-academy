from sympy import *
x=symbols('x',real=True); R=Rational; L=lambda a,b:simplify(log(a)/log(b))
assert [2**5,R(2)**-1,3**4,R(7)**-2]==[32,R(1,2),81,R(1,49)]
assert [L(8,2),L(81,3),L(1000,10),L(R(1,1000),10),L(1,5),simplify(log(exp(5)))]==[3,4,3,-3,0,5]
N=lambda a,b,v:abs(float(log(a)/log(b))-v)<1e-12
assert N(3,9,1/2) and N(16**R(1,3),2,4/3)
D=lambda e:solveset(e>0,x,S.Reals)
assert D(2*x-6)==Interval.open(3,oo) and D(x+7)==Interval.open(-7,oo) and D(5-x)==Interval.open(-oo,5)
assert D(x**2-4)==Union(Interval.open(-oo,-2),Interval.open(2,oo))
assert 4**R(3,2)==8 and 2**4+1==17 and real_root(27,3)==3
# practice
assert [5**3,sqrt(9),2**6,R(5)**-2]==[125,3,64,R(1,25)]
for a,b,v in [(32,2,5),(1,7,0),(10**5,10,5),(R(1,16),4,-2),(E,E,1),(5,25,.5),(27**R(1,4),3,.75)]: assert N(a,b,v)
assert D(3*x-12)==Interval.open(4,oo) and D(8-2*x)==Interval.open(-oo,4) and 9**R(3,2)==27 and 3**2-2==7 and 2**4==16
# added examples
assert log(1)==0 and L(8,2)==3 and [v for v in solve(x**2-64) if v>0]==[8]
