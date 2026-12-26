# College Mathematics checks: every computed value must appear in the printed answer (or in the option that the letter names).
import re,sys,os
from fractions import Fraction as F
from math import comb,perm,factorial,sqrt,exp,log,pi,ceil,gcd
D=os.path.dirname(os.path.abspath(__file__))+'/..'
def args(s,i,m):
    o=[]
    while len(o)<m:
        while s[i] in ' \n\t%':i+=1
        d=0;j=i
        while 1:
            if s[j]=='\\':j+=2;continue
            d+=(s[j]=='{')-(s[j]=='}');j+=1
            if d==0:break
        o.append(s[i+1:j-1]);i=j
    return o
def norm(s):
    s=str(s)
    for u,v in (('{,}',','),(r'\fs',''),('dfrac','frac'),('tfrac','frac')):s=s.replace(u,v)
    s=re.sub(r'\\text\{([^{}]*)\}',r'\1',s);s=re.sub(r'(?<=\d),(?=\d{3}(?!\d))','',s)
    s=re.sub(r'\\frac\{([^{}]*)\}\{([^{}]*)\}',r'\1/\2',s);s=re.sub(r'\\frac(\d)(\d)',r'\1/\2',s)
    s=re.sub(r'\\(?:text|textbf|mathbf|emph)\b','',s);s=re.sub(r'\\[,;: !]|\\quad|\\qquad|[${}~\s]','',s)
    return re.sub(r'(?<=\d),(?=\d{3}(?!\d))','',s.replace('\\','')).lower()
def has(v,s):
    if isinstance(v,float):v=f'{v:.10g}'
    t=norm(v);assert t,'empty value';num=t[0].isdigit()
    return re.search((r'(?<!\d)(?<!\d\.)' if num else '')+re.escape(t)+(r'(?!\d|\.\d)' if t[-1].isdigit() else ''),norm(s)) is not None
m2=lambda v:f'{v+1e-9:.2f}'                      # money, to the cent
r=lambda v,n:f'{v+1e-12:.{n}f}'                  # n decimal places
def opts(q):
    m=re.search(r'\\opts(?=\{)',q);return args(q,m.end(),4) if m else None
def answer(q,a):
    o=opts(q)
    if not o:return a
    assert a[0] in 'ABCD' and len({norm(x) for x in o})==4,('options',q);return o['ABCD'.index(a[0])]
N=os.path.basename(sys.argv[0])[:-3];PATH=f'{D}/collegemath/{N.split("_")[1]}.tex' if '_' in N else ''
if N.split('_')[-1]=='tests':PATH=D+'/books/clep-college-mathematics/tests.tex'
T=open(PATH).read();T=re.sub(r'(?m)(?<!\\)%.*$','',T)
EX=[args(T,m.end(),2) for m in re.finditer(r'\\ex(?:fig)?(?=\{)',T)];PR=[args(T,m.end(),2) for m in re.finditer(r'\\pr(?=\{)',T)]
WO=[args(T,m.end(),4) for m in re.finditer(r'\\world(?=\{)',T)];QN=[args(T,m.end(),3) for m in re.finditer(r'\\q(?=\{)',T)]
sE,sP=set(),set()
def E(i,*v):
    sE.add(i)
    for x in v:assert has(x,EX[i-1][1]),(N,'example',i,x,EX[i-1][1])
def W(*v):
    for x in v:assert has(x,WO[0][3]),(N,'world',x)
    sE.add('W')
def P(i,*v):
    sP.add(i);q,a=(PR[i-1] if PR else QN[i-1][1:]);s=answer(q,a)
    for x in v:assert has(x,s),(N,'problem',i,x,s,q[:90])
def yes(i,c,*v):                                  # an idea answer that code can confirm: c must be true
    assert c,(N,i);P(i,*v)
def done(hand=(),handE=(),exam=False):
    """hand, handE: problems and examples re-solved by hand (reading or idea answers)."""
    L=PR or [q[1:] for q in QN];k=[a[0] for q,a in L if opts(q)];[answer(q,a) for q,a in L]
    miss=[i for i in range(1,len(L)+1) if i not in sP and i not in hand];mE=[i for i in range(1,len(EX)+1) if i not in sE and i not in handE]
    if WO and 'W' not in sE and 'W' not in handE:mE.append('W')
    assert not miss and not mE,(N,'not checked: problems',miss,'examples',mE)
    if not exam:assert len(EX)>=10 and 20<=len(L)<=24 and len(k)>=8,(N,len(EX),len(L),len(k))
    c=[k.count(z) for z in 'ABCD'];assert max(c)-min(c)<=1,(N,'letters',c)
    print(N,'ok:',len(EX),'examples,',len(L),'problems, letters',c)
