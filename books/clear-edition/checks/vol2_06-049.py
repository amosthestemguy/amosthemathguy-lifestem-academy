from _v2ch56 import *
ex,pr=load('06-049'); new=[ex.pop(i-1) for i in (20, 15, 10, 5)][::-1]; assert not steps(ex); [factored(rows(b)[-1].split('=')[-1]) for q,b in ex]; facs(pr); print(len(ex),len(pr))
# added examples: 5, 10, 15, 20
first=lambda e:[('$'+mth(q)[0]+'$',b) for q,b in e]
assert not steps(first(new)); [factored(rows(b)[-1].split('=')[-1]) for q,b in new]
