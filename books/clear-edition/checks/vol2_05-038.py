from _v2ch56 import *
ex,pr=load('05-038'); new=[ex.pop(i-1) for i in (14, 10, 6, 5)][::-1]; assert not steps(ex); answers(pr); print(len(ex),len(pr))
# added examples: 5, 6, 10, 14
first=lambda e:[('$'+mth(q)[0]+'$',b) for q,b in e]
assert len(new)==4 and not steps(first(new))
