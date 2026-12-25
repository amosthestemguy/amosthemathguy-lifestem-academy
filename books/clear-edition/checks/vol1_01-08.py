from _vol1_ch01_02 import *
from fractions import Fraction as F
import statistics as S
n='01-08'; ex,pr=load(n); nums=lambda s:[int(x) for x in re.findall(r'\d+',s)]
def want(p,L):
    o=[]; m=S.multimode(L); m=[] if len(set(L))==len(L) else sorted(m)
    q=p.lower()
    if 'mean' in q: o.append(('mean',[F(sum(L),len(L))]))
    if 'median' in q: o.append(('median',[F(S.median(L))]))
    if 'mode' in q: o.append(('mode',m))
    if 'range' in q: o.append(('range',[max(L)-min(L)]))
    return o
def missing(k,mean,known): return mean*k-sum(known)
for p,b in ex[:13]:
    L=nums(math(p)); t=re.sub(r'\\rule\[[^]]*\]\{[^}]*\}\{[^}]*\}','',b); t=' '.join(r.split(' & ')[0] for r in split(t))
    for k,v in want(p,L):
        if k=='mode': assert (nums(re.search(r'\\text\{modes?\}=(\d+(\\text\{ and \}\d+)?)',t)[1])==v) if v else 'no mode' in t,p
        else:
            seg=t.split('\\text{'+k+'}')[-1] if '\\text{'+k+'}' in t else t
            assert F(re.findall(r'=(\d+(?:\.\d+)?)(?=\D|$)',seg.split('\\text')[0])[-1])==v[0],(p,k,v)
    for r in split(b):     # ordered lists
        c=r.split(' & ')[0]
        if r'\;' in c and 'text' not in c: assert nums(c)==sorted(L),c
assert [missing(4,15,[12,18,11]),missing(5,20,[18,25,14,22]),missing(5,85,[84,91,76,88])]==[19,21,86]
assert all(str(v) in ex[i][1] for i,v in ((13,19),(14,21),(15,86)))
for p,a in pr[:12]:
    w=want(p,nums(math(p))); g=[F(x) for x in re.findall(r'\d+(?:\.\d+)?',a)]; assert g==[F(x) for _,v in w for x in v],(p,a,w)
w=[missing(3,14,[10,17]),missing(4,25,[21,30,19]),missing(4,16,[12,18,15]),12*7-11*6]; assert [nums(a)[0] for _,a in pr[12:]]==w
show(n)
