from fractions import Fraction as Q
from itertools import permutations as pm,product,combinations as cb,accumulate as ac
from math import comb as C,sqrt
assert 20/8==2.5 and 50-30/20==48.5 and Q(4+1+0+5,4)==2.5 and Q(2+5+6+11,4)==6 and sum((x-3)**2 for x in range(1,6))/5==2 and (50-34)/2==8 and C(7,3)==35
assert len(set(pm('COFFEE')))==180 and len(list(pm(range(5))))==120 and Q(6,36)==Q(1,6) and 1-Q('.8')**2==Q('.36')
f=[6,14,25,30,17,8];cf=list(ac(f));assert cf==[6,20,45,75,92,100]
def at(p):
    F=0
    for i,g in enumerate(f):
        if F+g>=p:return Q('.5')+10*i+Q(p-F,g)*10
        F+=g
assert [round(float(at(p)),1) for p in(50,25,75)]==[32.2,22.5,40.5] and 100-75==25
x=[2,5,8,11,14];g=[5,9,14,8,4];m=Q(sum(a*b for a,b in zip(x,g)),40);v=sum(b*(a-m)**2 for a,b in zip(x,g))/40
assert float(m)==7.775 and m==8+Q(sum(b*(a-8) for a,b in zip(x,g)),40) and round(sqrt(v),2)==3.45 and round(6.5+5/(5+6)*3,2)==7.86,(sqrt(v))
S=[sum(i>5 for i in c) for c in cb(range(11),5)];assert (len(S),S.count(3),sum(k>=4 for k in S))==(462,150,31)
assert sum(abs(p.index(1)-p.index(2))in(1,4) for p in((0,)+r for r in pm(range(1,5))))==12
B='r'*5+'w'*4+'b'*3;T=[B[i]+B[j] for i,j in pm(range(12),2)];P=lambda k:Q(sum(map(k,T)),len(T))
assert P(lambda s:s=='rr')==Q(5,33) and P(lambda s:s[0]==s[1])==Q(19,66) and P(lambda s:'b' in s)==Q(5,11)
print('ok')  # drawings: B1(b), B4(a)
