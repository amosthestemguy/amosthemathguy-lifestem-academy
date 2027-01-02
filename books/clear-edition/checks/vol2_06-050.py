from _v2ch56 import *
ex,pr=load('06-050'); new=[ex.pop(i-1) for i in (19, 15, 10, 4)][::-1]; solved(ex)
for i,(q,a) in enumerate(pr,1): assert sols(mth(q)[0])==sols(mth(a)[0]),(i,q,a)
print(len(ex),len(pr))
# added examples: 4, 10, 15, 19
first=lambda e:[('$'+mth(q)[0]+'$',b) for q,b in e]
assert len(new)==4; solved(first(new))
