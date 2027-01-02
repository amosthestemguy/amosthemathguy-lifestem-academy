from _vol1_ch01_02 import *
n='01-03'; ex,pr=load(n)
for i,(p,b) in enumerate(ex,1):
    t=py(math(p))
    if '*' in t: a,c=map(int,t.split('*')); assert array(b)==a*c,p
    else:
        a,c=map(int,t.split('/')); q,r=divmod(a,c); last=py(split(b)[1].split(' & ')[0]).split('=')[-1]
        assert last==(str(q) if r==0 else r'%d\text{ R }%d'%(q,r)),(p,last)
        assert re.sub(r'\D','',split(b)[0].split(r'\cline')[0].split(r'\text')[0].split('@{}}')[-1])==str(q),p   # quotient in the bracket
practice(n); show(n)
