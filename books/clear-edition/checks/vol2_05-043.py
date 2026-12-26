from _v2ch56 import *
ex,pr=load('05-043'); new=[ex.pop(i-1) for i in (21, 17, 9, 8)][::-1]; assert not steps(ex); answers(pr); print(len(ex),len(pr))
# added examples: 8, 9, 17, 21
first=lambda e:[('$'+mth(q)[0]+'$',b) for q,b in e]
assert len(new)==4 and not steps(first(new))
