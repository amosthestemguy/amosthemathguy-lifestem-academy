from fractions import Fraction as Q
from math import comb as C
from statistics import NormalDist
q=Q
assert q('.5')+q('.4')-q('.2')==q('.7') and q('.2')/q('.4')==q('.5') and q('.5')*q('.4')==q('.2') and Q(10,18)==Q(5,9) and (q('.3')+q('.2')*2+q('.3'))==1
assert C(10,3)==120 and Q(C(6,2)*4,120)==Q(1,2)
b=lambda n,r,p:C(n,r)*p**r*(1-p)**(n-r)
assert b(5,3,Q(1,2))==Q(5,16) and 1-b(4,0,q('.1'))==q('.3439')
F=NormalDist().cdf
for z,v in((1,.8413),(1.5,.9332),(2,.9772)):assert round(F(z),4)==v
assert round(F(1.96),3)==.975 and round(.9332-(1-.8413),4)==.7745 and round(1-.9772,4)==.0228 and round(1/.0228)==44 and (76-60)/8==2
sp=lambda a,c:1-Q(6*sum((x-y)**2 for x,y in zip(a,c)),len(a)*(len(a)**2-1))
def reg(x,y):n=len(x);X=Q(sum(x),n);Y=Q(sum(y),n);m=(sum(a*c for a,c in zip(x,y))-n*X*Y)/(sum(a*a for a in x)-n*X*X);return Y-m*X,m
assert sp([1,2,3,4,5],[2,1,4,3,5])==q('.8') and reg([1,2,3,4],[3,5,6,8])==(q('1.5'),q('1.6'))
assert q('.2')/q('.5')==q('.4') and Q(C(5,3),C(9,3))==Q(5,42) and b(6,2,Q(1,2))==Q(15,64) and b(3,2,q('.8'))==q('.384') and (90-80)/5==2 and round(.8413*2-1,4)==.6826
assert sp([1,2,3,4],[4,3,1,2])==q('-.8') and reg([2,4,6,8],[1,3,4,6])==(q('-.5'),q('.8'))
assert Q(sum(x>3 for x in(2,4,6)),3)==Q(2,3)
print('ok')
