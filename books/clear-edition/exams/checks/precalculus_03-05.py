# Answers of exams/precalculus/03-05.tex, computed from the problems. Idea answers (words, pictures, reading) were solved again by hand.
from pc import *
eq(2**3,8);near(1.06**(1/12),1.00487,6e-6);near(math.exp(.25),1.284);f=5*exp(x-2)+1;eq(simplify(f.subs(x,2+log((x-1)/5))),x)
T=lambda f,g,P:[f(v)==g(v) for v in P];import itertools
def same(p,q,lo=-12,hi=120,N=4807):
    for i in range(N):
        v=lo+(hi-lo)*(i+.37)/N
        try:r=bool(p(v))
        except ValueError:r=False
        assert r==bool(q(v)),v
lg=lambda v,B:math.log(v)/math.log(B)
same(lambda v:2**(v-1)>16,lambda v:v>5);same(lambda v:.5**v>=8,lambda v:v<=-3);same(lambda v:lg(v-2,3)<2,lambda v:2<v<11);same(lambda v:math.log(v)>=math.log(6-v),lambda v:3<=v<6);same(lambda v:3**v<81,lambda v:v<4);same(lambda v:3.0**-v>9,lambda v:v<-2);same(lambda v:5**(2*v+1)>=125,lambda v:v>=1);same(lambda v:lg(v+1,2)>3,lambda v:v>7);same(lambda v:math.log10(v)<=2,lambda v:0<v<=100);same(lambda v:math.log(2*v)<math.log(v+3),lambda v:0<v<3);same(lambda v:.25**v<=16,lambda v:v>=-2);same(lambda v:lg(v-3,2)<=1,lambda v:3<v<=5)
assert [5+3*i for i in range(4)]==[5,8,11,14] and 5+3*5==20;near(math.exp(30/14),8.5,.05);assert [2+4*i for i in range(4)]==[2,6,10,14];near(1.21**.5,1.1);eq(12+2*4,20);eq(7-3,4)
