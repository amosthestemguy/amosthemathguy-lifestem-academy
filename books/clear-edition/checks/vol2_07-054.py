from tex_v2c78 import *
from math import lcm
def lcd(ds):
    n=lcm(*[int(S.factor_list(d)[0]) for d in ds]); f={}
    for d in ds:
        for p,e in S.factor_list(d)[1]: f[p]=max(f.get(p,0),e)
    return n*S.prod([p**e for p,e in f.items()])
c={'ex':0,'pr':0}
for k,a,b in items('07-054'):
    c[k]+=1
    fr=maths(a); ds=[]
    for t in fr: sym(t,ds)
    L=lcd(ds)
    if k=='ex': got=sym(re.sub(r'\\text\{.*?\}','',[r for r in rows(b) if 'LCD' in r][0]).split(',')[0].split(r'\quad')[0].split('=')[-1].replace('is',''))
    elif 'neq' not in b: got=sym(b.strip('$'))
    else: got=None
    if got is not None: assert S.expand(got-L)==0,(a,got,L)
    if 'neq' in b:                       # rewritten fractions: same value, denominator is the LCD, conditions
        txt=CONDS(k,b)
        fin=re.findall(r'\\dfrac\{(?:[^{}]|\{[^{}]*\})*\}\{(?:[^{}]|\{[^{}]*\})*\}',txt); fin=[f for f in fin if S.expand((lambda d:(sym(f,d),d[-1])[1])([])-L)==0]
        assert len(fin)==len(fr) and all(S.simplify(sym(p)-sym(q))==0 for p,q in zip(fr,fin)),a
        assert printed(CONDS(k,b))==conds(ds),a
print('07-054 ok',c)
# added examples
x=S.Symbol('x')
assert S.lcm(x**2,x**3)==x**3 and S.expand(S.lcm(2*x+6,x**2-9)-2*(x-3)*(x+3))==0
assert S.lcm(x-5,x+2)==S.expand((x-5)*(x+2)) and S.expand(S.lcm(2*x+2,x+1)-2*(x+1))==0
assert S.cancel(4*(x+2)/((x-5)*(x+2))-4/(x-5))==0==S.cancel(6*(x-5)/((x-5)*(x+2))-6/(x+2)) and S.cancel(6/(2*(x+1))-3/(x+1))==0
