# Words-only by hand: conjectures and rhombus counterexample. Patterns are recomputed from their rule on all given terms.
from fractions import Fraction as F
from sympy import isprime
def rec(t,f,k=2):
    for a,b in zip(t,t[1:]): assert f(a)==b
    o=[]; a=t[-1]
    for _ in range(k): a=f(a); o.append(a)
    return o
def nth(t,f,k=2):
    assert [f(n) for n in range(1,len(t)+1)]==t; return [f(n) for n in range(len(t)+1,len(t)+1+k)]
def fib(t):
    t=t[:]
    for i in range(2,len(t)): assert t[i]==t[i-1]+t[i-2]
    return [t[-1]+t[-2], 2*t[-1]+t[-2]]
assert rec([3,6,12,24],lambda a:2*a)==[48,96] and nth([2,5,10,17],lambda n:n*n+1,1)==[26] and nth([3,8,15,24,35],lambda n:n*n+2*n)==[48,63]
assert fib([1,1,2,3,5])==[8,13] and rec([3,7,15,31],lambda a:2*a+1)==[63,127] and nth([2,6,12],lambda n:n*(n+1),1)==[20]
assert all(sum(range(1,2*n,2))==n*n and sum(range(2,2*n+1,2))==n*(n+1) for n in range(1,50))
assert all((a+b)%2==0 and a*b%2==1 for a in range(1,40,2) for b in range(1,40,2)) and all(n*(n+1)%2==0 for n in range(100))
assert isprime(2) and -2-3<-3 and (-2)**2>-2 and -2<1 and 12%2==0==12%4 and 12%8
assert rec([5,10,20,40],lambda a:2*a)==[80,160] and nth([1,4,9,16],lambda n:n*n)==[25,36] and rec([50,43,36,29],lambda a:a-7)==[22,15]
assert rec([F(81),F(27),F(9),F(3)],lambda a:a/3)==[1,F(1,3)] and nth([2,6,12,20,30],lambda n:n*(n+1))==[42,56] and fib([1,3,4,7,11])==[18,29]
assert rec([4,9,19,39],lambda a:2*a+1)==[79,159] and nth([1,3,6],lambda n:n*(n+1)//2)==[10,15]
assert not any(map(isprime,(33,63,93))) and F(1,2)**2<F(1,2) and (-3)**2==9
# added examples
from sympy import isprime as _p
assert [40-6*k for k in range(6)]==[40,34,28,22,16,10] and [n*n+n+11 for n in(1,2,3)]==[13,17,23] and all(map(_p,(13,17,23))) and 10*10+10+11==121 and not _p(121)
