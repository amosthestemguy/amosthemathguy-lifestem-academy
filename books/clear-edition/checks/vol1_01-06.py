from _vol1_ch01_02 import *
n='01-06'; ex,pr=load(n)
for p,b in ex:                       # every line has the solution of the problem; a last numeric line is the check
    L=[r.split(' & ')[0] for r in split(b)]; x,s=sols(math(p) if '$' in p.replace('\\$','') else L[0]); assert len(s)==1; last=None
    for c in L:
        e=eqn(c)
        if e.free_symbols: assert sols(c)==(x,s),(p,c); last=py(c)
        else: assert e==0,(p,c)
    if last.replace(' ','') not in ('%s=%s'%(x,s[0]),'%s=%s'%(s[0],x)): assert re.match(r'\s*%s\b'%s[0],L[-1]),(p,last)
names={'8+0=8':'identity','7+2=2+7':'commutative'}
for p,a in pr:
    if 'property' in p: assert names[math(p)] in a
    elif 'bag' in p: assert sols(math(a))[1]==[20]==[23-3] and '20 kg' in a
    else: assert sols(math(p))==sols(math(a)),(p,a)
show(n)
