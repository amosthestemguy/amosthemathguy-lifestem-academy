from _c14 import *
t=T('04-03');E,P=t.E,t.P
pr=lambda n:n>1 and all(n%d for d in range(2,n))
def f(n):
    o=[];d=2
    while n>1:
        while n%d==0:o.append(d);n//=d
        d+=1
    return o
x=lambda n:'\\times '.join(map(str,f(n)))
# grid 1-50: colored = primes, crossed = all others (computed by code); trees 12, 60, 60, 20; rectangles 1x13, 3x5
S=[n for n in range(1,51) if pr(n)];assert len(S)==15;E(1,'15 primes');assert pr(13) and not pr(15) and pr(29) and not pr(51);E(2,'{prime}');E(3,'not prime',x(15));E(4,'{prime}');E(5,x(51),'Not prime');E(6,x(12));E(7,x(60));E(8,x(60));E(9,x(126));E(10,2*9*5);assert all(13%k for k in(2,3,4,5,6));t.W('None',13)
P(1,*[n for n in range(51,61) if pr(n)]);P(2,20//2,20//4);yn=lambda n:'yes' if pr(n) else 'no'
for i,n in enumerate((17,27,37,91),3):P(i,yn(n))
for i,n in enumerate((18,40,84,210),7):P(i,x(n))
P(11,8*3*5);S=[(a,20-a) for a in range(2,11) if pr(a) and pr(20-a)];assert S==[(3,17),(7,13)];P(12,'3 and 17','7 and 13');P(13,min(n for n in range(2,99) if len(set(f(n)))==3));t.done()
