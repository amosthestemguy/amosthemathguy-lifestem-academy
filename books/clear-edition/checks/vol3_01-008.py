from sympy import *
x=symbols('x',real=True); R=Rational; cb=real_root
def inv(f,g,pts):  # g(f(t))=t on the domain of f; f(g(s))=s follows on the range
    for t in pts: assert simplify(g.subs(x,f.subs(x,t))-t)==0,(f,g,t)
big=[R(0),2,3,7,11]
c=lambda e:real_root(e,3)
inv(5*x-1,(x+1)/5,big); inv(x**3,c(x),[-8,-1,0,2]); inv(c(x+5)-1,(x+1)**3-5,[-13,-4,3,22]); inv((2*x-1)/(x+4),(4*x+1)/(2-x),big)
rng=lambda f,d:calculus.util.function_range(f,x,d); dom=lambda f:calculus.util.continuous_domain(f,x,S.Reals); I_=Interval
def sq(f,d,g,r): inv(f,g,[d,d+1,d+4,d+R(1,2)]); assert rng(f,I_(d,oo))==I_(r,oo)
sq((x-2)**2,2,2+sqrt(x),0); sq(x**2+4,0,sqrt(x-4),4); sq(sqrt(x+3)-1,-3,(x+1)**2-3,-1); sq(x**2-6*x+5,3,3+sqrt(x+4),-4)
assert dom(sqrt(x-4))==I_(4,oo) and rng(sqrt(x-4),I_(4,oo))==I_(0,oo) and dom(sqrt(x)+2)==I_(0,oo) and rng(sqrt(x)+2,I_(0,oo))==I_(2,oo)
ge=lambda e:solveset(e>=0,x,S.Reals)
assert ge(x**2-9)==Union(I_(-oo,-3),I_(3,oo)) and ge((x+3)/(x-1))==Union(I_(-oo,-3),I_.open(1,oo))
# practice (1: f^-1(5)=2 means f(2)=5; 7: x^2 is increasing on x>=0)
inv(3*x-7,(x+7)/3,big); inv((x-4)/5,5*x+4,big); inv((x+1)**3-2,c(x+2)-1,[-3,-1,0,2]); inv(c(x-6)+4,(x-4)**3+6,[-2,6,7,14]); inv((2*x+1)/(x-3),(3*x+1)/(x-2),[0,2,4,7])
sq(x**2-1,0,sqrt(x+1),-1); sq((x+5)**2,-5,sqrt(x)-5,0); sq(sqrt(x-2)+5,2,(x-5)**2+2,5); sq(x**2+2*x-3,-1,-1+sqrt(x+4),-4)
assert ge(2*x+10)==I_(-5,oo) and ge(x+1)==I_(-1,oo) and rng(sqrt(x+1)-3,I_(-1,oo))==I_(-3,oo) and ge(16-x**2)==I_(-4,4) and ge((x-2)/(x+4))==Union(I_.open(-oo,-4),I_(2,oo))
# added examples
inv(2*x,x/2,big); inv(R(9,5)*x+32,R(5,9)*(x-32),big); assert dom(sqrt(6-2*x))==I_(-oo,3)
