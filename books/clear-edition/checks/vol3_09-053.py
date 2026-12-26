# Laws of logic by truth table; word examples checked by hand: which part (p, q, not p, not q) is given.
from itertools import product
B=(True,False); imp=lambda p,q:(not p) or q
assert all(q for p,q in product(B,B) if imp(p,q) and p)                         # detachment
assert all(imp(p,r) for p,q,r in product(B,B,B) if imp(p,q) and imp(q,r))       # syllogism
for given in (lambda p,q:q, lambda p,q:not p):                                  # Ex 4,5,12, Pr 5,12: other part is not decided
    c=[(p,q) for p,q in product(B,B) if imp(p,q) and given(p,q)]; assert len({(p if given(True,True) else q) for p,q in c})==2
assert 7%2==1 and 49%2==1 and 24%6==0 and (2+4)%3==0 and 64>50 and 2*4==8 and 2*4+1==9 and 42%6==0 and 42%2==0
assert 9<12 and 3*5==15 and 5**2==25 and 36%12==0 and 36%4==0 and 36%2==0
# added examples
assert 62>50 and 15%5==0 and 15%10!=0
