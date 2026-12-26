# Logic and proof items by hand: Ex 1,2; Pr 3,4,5,7,9.
from sympy import isprime
assert 3*7+4==25 and (25-4)/3==7
t=[150,205,260,315]; assert all(t[i]==150+55*i for i in range(4)) and 150+55*6==480
assert [12+3*k for k in range(3)]==[12,15,18] and 12+3*9==39
f=lambda n:n*n+n+11; assert [f(n) for n in (1,2,3)]==[13,17,23] and all(isprime(f(n)) for n in range(1,10)) and f(10)==121==11*11
assert (68-20)/8==6 and 180-57==123
