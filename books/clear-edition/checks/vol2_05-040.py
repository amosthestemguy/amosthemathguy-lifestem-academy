from _v2ch56 import *
ex,pr=load('05-040')
def sci(s):
    m=re.fullmatch(r'([\d.]+)\\times 10\^\{?(-?\d+)\}?',s.strip()); assert m and 1<=float(m[1])<10,s; return L(s)
last=lambda b:rows(b)[-1].split('=')[-1].split(r'\longrightarrow')[-1]
for i,(q,b) in enumerate(ex,1):
    e=[L(x) for x in mth(q)]
    if i<=8:
        assert L(last(b))==e[0]
        if i<=4: sci(last(b))
    elif i<=14: assert all(eq(e[0],L(p)) for r in rows(b) for p in r.split('=') if p.strip()); sci(last(b))
    else: assert L(last(b))==max(e)
for i,(q,a) in enumerate(pr,1):
    e=[L(x) for x in mth(q)]; v=sci(mth(a)[0]) if '$' in a else Rational(a.replace(',',''))
    assert v==max(e),(q,a)
print(len(ex),len(pr))
