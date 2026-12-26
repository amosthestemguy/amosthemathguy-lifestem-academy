from fractions import Fraction as Q
from math import sqrt
def st(x,f=None):
    f=f or [1]*len(x);n=sum(f);m=Q(sum(Q(a)*g for a,g in zip(x,f)),1)/n
    return m,sum(g*abs(a-m) for a,g in zip(x,f))/n,sum(g*(Q(a)-m)**2 for a,g in zip(x,f))/n
r=lambda v,n=2:round(sqrt(v),n)
A=[6,7,8,9,10];B=[0,4,8,12,16];assert max(A)-min(A)==4 and max(B)-min(B)==16 and st(A)[0]==st(B)[0]==8 and st(A)[2]==2 and st(B)[2]==32 and (r(2),r(32))==(1.41,5.66)
m=st([3,5,8,10,14]);assert m==(8,Q('3.2'),Q('14.8')) and r(m[2])==3.85
assert st([10,12,15,19])[:2]==(14,3) and st([1,2,3,4],[2,3,3,2])[:2]==(Q('2.5'),Q('.9'))
assert st([1,4,7,10,13])[2]==18 and r(18)==4.24 and st([2,5,6,7])[2]==Q('3.5') and Q(4+25+36+49,4)==28.5
a=st([1,2,3,4,5],[2,5,6,5,2]);assert a[0]==3 and a[2]==Q('1.3') and r(a[2])==1.14
a=st([3,8,13,18],[4,7,6,3]);assert a[0]==10 and a[2]==Q('23.5') and r(a[2])==4.85
a=st([2,4,6,8],[3,4,2,1]);assert a[0]==Q('4.2') and a[2]==Q('3.56') and r(a[2])==1.89
base=[1,2,9];s=st(base)[2];assert st([v+5 for v in base])[2]==s and st([2*v for v in base])[2]==4*s and sqrt(9)*5==15
assert st([4,8,9,11])[0]==8 and st([4,8,9,11])[2]==6.5
P=[Q(v) for v in('12.0','12.1','12.2','12.1','12.1')];K=[Q(v) for v in('11.7','12.5','12.0','11.9','12.4')]
assert st(P)[0]==st(K)[0]==Q('12.1') and st(P)[2]==Q('.004') and st(K)[2]==Q('.092') and (r(st(P)[2]),r(st(K)[2]))==(.06,.30)
# practice
assert 12-3==9 and st([1,3,5,7])==(4,2,5) and r(5)==2.24 and st([2,4,6,8,10])[1]==Q('2.4') and st([6,9,11,14,15])[1]==Q('2.8') and st([4]*4)[2]==0 and st([2,2,6,6])[2]==4
assert st([10,20,30])[0]==20 and r(st([10,20,30])[2])==8.16 and 25-16==9 and r(st([0,1,2],[2,6,2])[2])==.63
a=st([2,3,4,5],[1,3,3,3]);assert (a[0],a[2])==(Q('3.8'),Q('.96'));a=st([2,5,8,11],[3,4,2,1]);assert a[0]==Q('5.3') and r(a[2])==2.83
assert 3*2==6 and 7*9==63 and st([4,5,7,8,6])[0]==6 and st([4,5,7,8,6])[2]==2
a=st([3,4,5,6,7],[2,5,6,5,2]);assert a[:2]==(5,Q('.9')) and r(a[2])==1.14;assert st([5,7,9])[2]==Q(8,3)
print('ok')
