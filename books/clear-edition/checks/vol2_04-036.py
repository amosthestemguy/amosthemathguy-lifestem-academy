from vol2_04_common import *
ex,pr=load('04-036'); assert (len(ex)-1,len(pr)-1)==(12,14)
col=lambda s:[l.split('&')[0] for l in s.split(r'\\')]
def good(s): return {q for l in col(s) if 'no}' not in l for q in pts(l)}
for k,(p,s,g) in enumerate(ex[1:],1):
    r=rels(p)
    if k<=3: assert solve(r) in pts(s)
    elif k<=10:
        picture(r,g); assert good(s)==corners(r),(k,corners(r))
        for l in col(s):
            if 'no}' in l: assert not all(ok(q,pts(l)[0]) for q in r)
J=[(2*x+3*y-24,'<='),(4*x+y-28,'<='),(x,'>='),(y,'>=')]; assert good(ex[11][1])==corners(J) and set(rels('$'+'$ $'.join(col(ex[11][1]))+'$'))>=set(J); picture(J,ex[11][2])
T=[(3*x+2*y-12,'<='),(x,'>='),(y,'>=')]; assert corners(T)=={(0,0),(4,0),(0,6)} and '3x+2y' in ex[12][1]; picture(T,ex[12][2])
for k,(p,a) in enumerate(pr[1:13],1): assert set(pts(a))==({solve(rels(p))} if k<=3 else corners(rels(p))),k
S=[(2*x+5*y-40,'<='),(x+y-14,'<='),(x,'>='),(y,'>=')]; assert rels(pr[13][1])==S and set(pts(pr[14][1]))==corners(S)
print('ok')
