from _v2ch56 import *
ex,pr=load('05-040'); new=[ex.pop(i-1) for i in (21, 17, 13, 5)][::-1]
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
# added examples: 5, 13, 17, 21
first=lambda e:[('$'+mth(q)[0]+'$',b) for q,b in e]

h=steps(first([new[0],new[2]])); assert not h; [sci(last(new[i][1])) for i in (0,2)]
a,b=[L(m) for m in mth(new[1][0])]; assert a*b==L('15\\times 10^7')==sci(last(new[1][1]).replace('\\text{ km}',''))
a,b=[L(m) for m in mth(new[3][0])[:2]]; assert a==Rational('0.0006') and b==Rational('0.002') and b>a
