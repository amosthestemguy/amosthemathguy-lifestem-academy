from sympy import symbols,solve
import math
# every equation is tested at every integer -30..199 in the ORIGINAL form; squared forms (exact) are solved below
def C(v,n): return math.copysign(abs(v)**(1/n),v)
def S(u): return math.sqrt(u) if u>=0 else math.nan
def chk(f,ans): assert [c for c in range(-30,200) if abs(f(c))<1e-9]==sorted(ans),ans
ex=[(lambda x:S(x)-6,[36]),(lambda x:S(x+1)-3,[8]),(lambda x:S(2*x)-4,[8]),(lambda x:S(3*x-2)-4,[6]),(lambda x:S(x)+1-5,[16]),(lambda x:S(x+9)-2-3,[16]),
(lambda x:2*S(5*x)-20,[20]),(lambda x:S(4*x+1)+5-2,[]),(lambda x:S(x+7)-x+5,[9]),(lambda x:S(3*x+4)-x,[4]),(lambda x:S(x+7)-x-1,[2]),
(lambda x:C(x,3)-2,[8]),(lambda x:C(3*x-1,3)+4,[-21]),(lambda x:2*C(x+5,3)-6,[22]),(lambda x:S(2*x+5)-S(x+9),[4]),(lambda x:S(x+5)-S(x)-1,[4]),(lambda x:S(x+7)-S(x)-1,[9])]
pr=[(lambda x:S(x)-7,[49]),(lambda x:S(x+4)-5,[21]),(lambda x:S(3*x)-6,[12]),(lambda x:S(x)+3,[]),(lambda x:S(2*x+3)-5,[11]),(lambda x:S(x)+2-8,[36]),(lambda x:S(x-1)-4-2,[37]),
(lambda x:3*S(2*x)-12,[8]),(lambda x:S(x+3)-x+3,[6]),(lambda x:S(2*x+15)-x,[5]),(lambda x:S(x+13)-x-1,[3]),(lambda x:C(x,3)-5,[125]),(lambda x:C(2*x+1,3)+3,[-14]),
(lambda x:S(3*x+1)-S(x+11),[5]),(lambda x:S(x+9)-S(x)-1,[16]),(lambda x:S(x+16)-S(x)-2,[9])]
for f,a in ex+pr: chk(f,a)
z=symbols('z')
assert set(solve(z+7-(z-5)**2))=={9,2} and set(solve(3*z+4-z**2))=={4,-1} and set(solve(z+7-(z+1)**2))=={2,-3}
assert set(solve(z+3-(z-3)**2))=={6,1} and set(solve(2*z+15-z**2))=={5,-3} and set(solve(z+13-(z+1)**2))=={3,-4}
# added examples
for f,a in [(lambda x:S(x)+3-7,[16]),(lambda x:S(x-4)-x+4,[4,5]),(lambda x:C(x-2,3)+4-1,[-25]),(lambda x:S(x+21)-S(x)-3,[4])]: chk(f,a)
assert set(solve(z-4-(z-4)**2))=={4,5} and S(40)+3!=7
