from _v2ch56 import *
ex,pr=load('06-048'); new=[ex.pop(i-1) for i in (15, 12, 9, 5)][::-1]; acsteps(ex); facs(pr); print(len(ex),len(pr))
# added examples: 5, 9, 12, 15
first=lambda e:[('$'+mth(q)[0]+'$',b) for q,b in e]
assert len(new)==4; acsteps(first(new))
