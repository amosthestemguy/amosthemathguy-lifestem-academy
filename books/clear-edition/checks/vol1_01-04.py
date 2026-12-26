from _vol1_ch01_02 import *
from sympy import isprime,divisors,gcd,lcm,primerange
from functools import reduce
n='01-04'; ex,pr=load(n); ints=lambda s:[int(x) for x in re.findall(r'\d+',s.replace('{,}',''))]
def prime_product(t):   # value of 2^3*3, and every base is prime and in order
    b=[int(re.match(r'\d+',x.strip())[0]) for x in t.split(r'\cdot')]
    assert all(isprime(x) for x in b) and b==sorted(b),t; return ev(t)
for p,b in ex:
    N=ints(p); R=[r.split(' & ')[0] for r in split(b)]
    if 'List' in p: assert ints(R[-1])==divisors(N[0]); assert all(ev(q)==N[0] for q in re.split(r',\\;\\;',R[0])) and len(re.split(r',\\;\\;',R[0]))==(len(divisors(N[0]))+1)//2
    elif 'prime or' in p: assert ('prime' in R[-1])==isprime(N[0])
    elif 'factorization' in p: assert all(prime_product(x)==N[0] for x in R[-1].split('=')[1:])
    else: assert ints(R[-1])[-1]==reduce(gcd if 'GCF' in p else lcm,N),p
for p,a in pr:
    N=ints(p)
    if 'Sieve' in p:
        P=list(primerange(100)); assert ints(a)==[len(P)]+[z for q in P if q+2 in P for z in(q,q+2)]
    elif 'List all' in p: assert ints(a)==divisors(N[0])
    elif 'List the' in p: assert ints(a)==list(primerange(*N))
    elif 'prime or' in p: assert a.startswith('prime' if isprime(N[0]) else 'composite')
    elif 'factorization' in p: assert prime_product(a.strip('$'))==N[0]
    else: assert int(a)==reduce(gcd if 'GCF' in p else lcm,N),p
assert isprime(97) and 11**2>97 and list(primerange(40))==[2,3,5,7,11,13,17,19,23,29,31,37]
show(n)
