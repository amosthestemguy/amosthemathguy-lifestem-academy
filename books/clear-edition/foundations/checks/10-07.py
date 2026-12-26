from _c10 import *
import math
ex,pr=load('10-07'); assert (len(ex),len(pr))==(12,15); x,w,t=symbols('x w t')
def R(s): l,r=s.split('='); return set(solve(L(l)-L(r)))
def said(s): return {L(m.split('=')[-1]) for m in re.findall(r'x=[^$\\]*(?:\\d?frac\{?\d\}?\{?\d\}?)?',s)}
for q,b in ex[:10]:
    want=R(mth(q)[0])
    for r in rows(b):
        if 'Check' in r: l,z=r.split('}')[1].split('='); assert L(l)==L(z)==0; continue
        got=set()
        for p in re.split(r'\\text\{ or \}',r): got|=R(p)
        assert got==want,(q,r)
assert set(solve(w*(w+3)-40))=={-8,5}==set(solve(w**2+3*w-40))
f=lambda a,b,c:[round((-b+s*math.sqrt(b*b-4*a*c))/2/a,2) for s in(1,-1)]
assert f(1,-4,-1)==[4.24,-.24] and round(math.sqrt(20),3)==4.472 and f(1,-6,7)==[4.41,1.59]
assert set(solve(20*t-5*t**2))=={0,4}
for n,(q,a) in enumerate(pr[:11],1): assert R(mth(q)[0])=={L(m.split('=')[1]) for m in mth(a)},(q,a)
assert [n for n in range(2,60,2) if n*(n+2)==120]==[10]
assert solve(w*(w+5)-84)==[-12,7]
assert [v for v in solve(x**2+(x+7)**2-(x+8)**2) if v>0]==[5]; print('ok')
