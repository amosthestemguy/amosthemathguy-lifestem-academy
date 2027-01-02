from sympy import *
x=symbols('x');r=symbols('r',real=True)
def c(e,a): assert {simplify(s) for s in solve(e,x)}=={simplify(sympify(s)) for s in a},(e,a,solve(e,x))
s5,s2=sqrt(5),sqrt(2);h=Rational(1,2)
for e,a in [(x**2-81,[9,-9]),(x**2-20,[2*s5,-2*s5]),(2*x**2-50,[5,-5]),(x**2+13-4,[3*I,-3*I]),((x-4)**2-25,[9,-1]),((x-1)**2-9,[4,-2]),(3*(x+2)**2-12,[0,-4]),
 (3*(2*x+1)**2-48,[3*h,-5*h]),((x-3)**2-7,[3+sqrt(7),3-sqrt(7)]),((x+2)**2+20-4,[-2+4*I,-2-4*I]),
 (x**2-64,[8,-8]),(x**2-18,[3*s2,-3*s2]),(3*x**2-75,[5,-5]),(x**2+30-5,[5*I,-5*I]),((x-3)**2-49,[10,-4]),((x+6)**2-4,[-4,-8]),(2*(x-5)**2-18,[8,2]),
 ((3*x+1)**2-25,[Rational(4,3),-2]),((x+4)**2-11,[-4+sqrt(11),-4-sqrt(11)]),((x-1)**2+9,[1+3*I,1-3*I])]: c(e,a)
for e,a in [(r**3-27,3),(2*(r+1)**3-5-49,2),((2*r-1)**3+8,-h),(r**3+64,-4),(4*(r-2)**3+3-35,4)]:
    assert real_roots(expand(e)).count(a)>=1 and len(set(real_roots(expand(e))))==1
# x^(m/n)=a  <=> x^m=a^n (n odd, or n even with x>=0)
def f(m,n,a,ans):
    R={s for s in real_roots(r**m-Integer(a)**n) if n%2 or s>=0}; assert R==set(ans),(R,ans)
for q in [(1,2,5,[25]),(3,2,8,[4]),(2,3,16,[64,-64]),(4,3,81,[27,-27]),(1,2,9,[81]),(3,2,27,[9]),(2,3,9,[27,-27]),(4,3,16,[8,-8])]: f(*q)
# added examples
c(x**2-49,[7,-7]); c((2*x-3)**2-5,[(3+s5)/2,(3-s5)/2]); f(2,3,25,[125,-125])
assert set(real_roots(r**3+27))=={-3}
