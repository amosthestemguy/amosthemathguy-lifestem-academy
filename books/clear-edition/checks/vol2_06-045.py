from _v2ch56 import *
from functools import reduce
ex,pr=load('06-045'); G=lambda q:reduce(gcd,[L(m) for m in mth(q)])
for q,b in ex[:3]: assert G(q)==L(rows(b)[-1])
for q,a in pr[:2]: assert G(q)==L(mth(a)[0])
s=[(q,b.replace(r'(\blank+\blank)','(2x+3)')) for q,b in ex]; assert not steps(s,(1,2,3)); answers(pr,(1,2))
def nogcf(t): # nothing common is left inside any parentheses
    for m in re.findall(r'\(([^()]*)\)',t):
        m=L(m); assert reduce(gcd,m.as_ordered_terms())==1,t
for q,b in ex[3:]: nogcf(rows(b)[1 if 'blank' in b else -1])
for q,a in pr[2:]: nogcf(mth(a)[0])
print(len(ex),len(pr))
