from _v2ch56 import *
ex,pr=load('06-046'); new=[ex.pop(i-1) for i in (14, 13, 9, 8)][::-1]; assert not steps(ex); [factored(rows(b)[-1].split('=')[-1]) for q,b in ex]; facs(pr); print(len(ex),len(pr))
# added examples: 8, 9, 13, 14
first=lambda e:[('$'+mth(q)[0]+'$',b) for q,b in e]
assert not steps(first(new)); [factored(rows(b)[-1].split('=')[-1]) for q,b in new]
