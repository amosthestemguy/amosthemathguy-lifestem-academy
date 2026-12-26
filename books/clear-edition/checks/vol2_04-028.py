from vol2_04_common import *
ex,pr=load('04-028'); new=[ex.pop(i) for i in (17, 12, 11, 4)][::-1]; assert (len(ex),len(pr))==(14,17)
for k,(p,s,g) in enumerate(ex[1:],1):
    r=rels(p); assert len(r)==2,p
    if k<=3: assert ('Yes' in s)==all(ok(q,pts(p)[0]) for q in r) and ('No' in s)!=('Yes' in s)
    else:
        a=solve(r)
        if isinstance(a,str): assert a in s
        elif 'How many' in p: assert 'one solution' in s
        else: assert a in pts(s)
    if g and k!=11: picture(r,g)                      # 11: both lines are the same, the second is dashed on purpose
    if k==11: L,_=figure(g); assert all(abs(2*a-3-b)<.01 for l in L for a,b in l[:2])
for k,(p,a) in enumerate(pr[1:],1):
    r=rels(p)
    if k<=2: assert a==('yes' if all(ok(q,pts(p)[0]) for q in r) else 'no')
    elif k==15: assert a=='$b=-2$' and solve([(3*x-2-y,'='),r[0]])=='infinitely many'
    elif k==16: assert ok(rels(a)[0],(2,5)) and ok(r[0],(2,5)) and sp.diff(sp.solve(rels(a)[0][0],y)[0],x)==-1
    else:
        t=solve(r); assert (a.startswith(t) if isinstance(t,str) else a=='one solution' if 'How many' in p else pts(a)==[t]),(k,t,a)
print('ok')
# added examples: 4, 11, 12, 17
assert not all(ok(q,(3,1)) for q in [(x+y-4,'='),(x-2*y-2,'=')])
for (p,s,g),t in zip(new[1:3],[(2,0),(-2,1)]): assert solve(rels(p))==t and t in pts(s); picture(rels(p),g)
assert solve([(-2*x+4-y,'='),(-2*x+1-y,'=')])=='no solution' 
