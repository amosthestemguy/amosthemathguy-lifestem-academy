from _v2ch56 import *
ex,pr=load('05-041'); new=[ex.pop(i-1) for i in (18, 13, 12, 8)][::-1]; x=Symbol('x')
def info(s): p=Poly(L(s),x); return p.degree(),p.LC(),len(p.terms())
desc=lambda s:[Poly(L(t),x).degree() for t in re.findall(r'[+-]?[^+-]+',s)]
for i in (0,1):
    s=rows(ex[i][1])[0]; q=mth(ex[i][0])[0]; assert eq(L(q),L(s)) and desc(s)==sorted(desc(s),reverse=True)
assert info(mth(ex[0][0])[0])==(7,-2,4) and info(mth(ex[1][0])[0])==(3,-2,3) and info('x^2+1')[2]==2 and info(mth(ex[3][0])[0])==(3,4,3)
for i,v in ((4,13),(5,4),(6,-12)):
    e,at=mth(ex[i][0]); r=L(at.split('=')[1]); assert L(e).subs(x,r)==v and all(L(p)==v for p in rows(ex[i][1])[0].split('='))
h=steps(ex,range(1,8)); assert [a for a,_ in h]==[8]; assert eq(L(mth(ex[7][0])[0]),L('3x^3+3x^2-3x-3'))
for i,k in ((0,(4,-1)),(1,(5,-3))):
    q,a=pr[i]; s=mth(a)[0]; assert eq(L(mth(q)[0]),L(s)) and desc(s)==sorted(desc(s),reverse=True) and info(s)[:2]==k
assert info(mth(pr[2][0])[0])[2]==1 and info(mth(pr[3][0])[0])[2]==3
for i in (4,5):
    e,at=mth(pr[i][0]); assert L(e).subs(x,L(at.split('=')[1]))==L(mth(pr[i][1])[0])
answers(pr,range(1,7)); print(len(ex),len(pr))
# added examples: 8, 12, 13, 18
first=lambda e:[('$'+mth(q)[0]+'$',b) for q,b in e]

assert all(L(p)==L(mth(new[0][0])[0]).subs(x,-1)==-9 for r in rows(new[0][1]) for p in r.split('=') if p)
assert not steps(first([new[1],new[3]]))
a,b=[L(m) for m in mth(new[2][0])]; assert all(eq(2*a+2*b,L(r.replace('\\text{ cm}','').strip('='))) for r in rows(new[2][1]))
