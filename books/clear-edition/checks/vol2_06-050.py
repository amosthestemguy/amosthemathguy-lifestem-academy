from _v2ch56 import *
ex,pr=load('06-050'); solved(ex)
for i,(q,a) in enumerate(pr,1): assert sols(mth(q)[0])==sols(mth(a)[0]),(i,q,a)
print(len(ex),len(pr))
