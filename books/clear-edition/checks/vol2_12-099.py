from fractions import Fraction as F
from sympy import symbols,solve,Rational as R
G=lambda a,r,n:a*r**(n-1)
rt=lambda *l:{F(y,x) for x,y in zip(l,l[1:])}
c=lambda x,y:abs(x-y)<.005000001
assert rt(3,12,48,192)=={4} and rt(80,40,20,10)=={F(1,2)} and rt(5,-10,20,-40)=={-2} and len(rt(3,6,9,12))>1 and rt(3,6,12,24,48)=={2}
assert G(3,4,7)==12288 and G(5,-2,8)==-640 and G(81,F(1,3),6)==F(1,3) and rt(3,-6,12,-24)=={-2} and G(3,-2,8)==-384
a,r=symbols('a r',real=True)
def S(p,x,q,y): return {(s[r],s[a]) for s in solve([a*r**(p-1)-x,a*r**(q-1)-y],[a,r],dict=True)}
assert S(2,18,5,486)=={(3,6)} and S(3,20,5,5)=={(R(1,2),80),(-R(1,2),80)}
assert c(5000*1.04**10,7401.22) and c(18000*.85**4,9396.11) and 12*F(3,4)**3==F(81,16) and c(81/16,5.06)
assert rt(2,6,18)=={3} and rt(48,12,3)=={F(1,4)} and rt(4,-12,36)=={-3} and len(rt(7,14,21,28))>1 and G(5,2,4)==40 and G(1,-2,5)==16 and G(4,3,3)==36 and G(4,3,6)==972 and G(64,F(1,2),7)==1 and rt(27,-18,12)=={F(-2,3)} and G(27,F(-2,3),5)==F(16,3) and rt(7,35,175)=={5}
assert S(2,12,5,96)=={(2,6)} and S(3,16,6,2)=={(R(1,2),64)} and S(2,6,4,54)=={(3,2),(-3,-2)}
assert c(2000*1.05**8,2954.91) and c(24000*.85**5,10648.93)
# added examples
assert rt(27,18,12,8)=={F(2,3)} and rt(16,-24,36)=={F(-3,2)} and G(16,F(-3,2),5)==81 and [G(5,2,n) for n in(1,2,3)]==[5,10,20] and c(8000*1.03**5,9274.19)
