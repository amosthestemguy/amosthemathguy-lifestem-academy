from _c10 import *
ex,pr=load('10-02'); assert (len(ex),len(pr))==(12,14)
for q,b in ex[:11]: chain(q,b)
pairs=lambda N:[(a,b) for b in range(2,N) for a in range(2,b) if a*b+a+b+1==N]
assert pairs(35)==[(4,6)] and pairs(21)==[(2,6)]
assert 20*15+20*5+10*15+10*5==(20+10)*(15+5)==600
for q,a in pr[:12]: exact(q,a,True)
assert 6*9+6*11+4*9+4*11==(6+4)*(9+11)==200; print('ok')
