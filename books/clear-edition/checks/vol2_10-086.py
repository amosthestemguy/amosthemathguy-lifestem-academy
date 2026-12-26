from math import *
from fractions import Fraction as F
# substitute each exact answer in the equation; solve the rest by bisection
i=lambda a,b:isclose(a,b,rel_tol=1e-12,abs_tol=1e-9)
assert 2**5==32 and F(3)**-2==F(1,9) and 4**3==64 and i(5**3.,125) and i(4**1.5,8) and 9**3==27**2
assert all(i(2**(2*x)-6*2**x+8,0) for x in(1,2)) and i(e**(2*log(3))-3-6,0) and 2**7==128 and i(10**-3,.001) and 3**4==81 and F(6)**-2==F(1,36) and i(9**1.5,27) and 8**4==4**6
assert all(2**(2*x)-9*2**x+8==0 for x in(0,3)) and all(i(u*u-5*u+6,0) for u in(2,3))
def z(f,l=-20,h=20):
  assert f(l)*f(h)<0
  for _ in range(200):
    m=(l+h)/2
    if f(l)*f(m)<=0:h=m
    else:l=m
  return round(l,3)
T=[(lambda x:5**x-47,2.392),(lambda x:7**x-20,1.540),(lambda x:exp(x)-12,2.485),(lambda x:4*3**x-100,2.930),(lambda x:3*exp(2*x)-24,1.040),(lambda x:2**(x-3)+5-17,6.585),
(lambda x:3**(x+1)-7**x,1.297),(lambda x:exp(2*x)-exp(x)-6,1.099),(lambda x:3**x-50,3.561),(lambda x:exp(x)-.4,-.916),(lambda x:10**x-275,2.439),(lambda x:5*2**x-65,3.700),(lambda x:2*exp(3*x)-14,.649),(lambda x:4**(x+2)-3-30,.522),(lambda x:500*1.07**x-1000,10.245),(lambda x:2**(x+1)-5**x,.756)]
for f,a in T: assert z(f,.0 if a in(1.297,.756) else -20)==a,(z(f,0),a)
# added examples
assert F(1,3)**-3==27 and 3*2**4==48!=6**4 and z(lambda x:5**(x-1)-2**x,0)==1.756 and all(3**(2*x)-10*3**x+9==0 for x in(0,2))
