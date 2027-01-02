# Chapters 5 to 7: loads the printed answers of a topic, so that a value computed in the check is compared with what the book prints.
from sympy import *
import re,sys
from fractions import Fraction as F
x,y,k,n,a,b,c,t=symbols('x y k n a b c t')
def args(s,i,m):
    o=[]
    while len(o)<m:
        while s[i] in ' \n\t%': i+=1
        d=0;j=i
        while 1:
            if s[j]=='\\': j+=2;continue
            d+=(s[j]=='{')-(s[j]=='}')
            if d==0:break
            j+=1
        o.append(s[i+1:j]);i=j+1
    return o
def norm(s):
    s=re.sub(r'\\rule\[[^]]*\]\{0pt\}\{[^}]*\}','',s)
    for u,v in (('{,}',''),('$',''),(r'\,',''),(r'\;',''),(r'\quad',' '),(r'\ ',''),('~',''),(r'\naira',''),(r'\left',''),(r'\right',''),('dfrac','frac'),('tfrac','frac'),(r'\leq',r'\le'),(r'\geq',r'\ge'),(' ',''),('\n','')): s=s.replace(u,v)
    s=re.sub(r'\^\{(\w)\}',r'^\1',s)
    return re.sub(r'(?<=\d),(?=\d{3}(?!\d))','',s)
def f(v):
    if isinstance(v,(tuple,list)): return '('+','.join(f(i) for i in v)+')'
    if isinstance(v,str): return norm(v)
    if isinstance(v,float): return f'{v:.10g}'
    v=nsimplify(v) if not isinstance(v,Basic) else v
    return norm(latex(v))
def has(v,s,strict):
    t=f(v); q=re.escape(t); num=t[0].isdigit()
    pat=(r'(?<![\d.])' if num else '')+(r'(?<![=(,]-)(?<!^-)' if num and strict else '')+q+(r'(?!\d|\.\d)' if t[-1].isdigit() else '')
    return re.search(pat,s) is not None
T=open(sys.argv[0].replace('checks','topics').replace('.py','.tex')).read()
EX=[]; 
for m in re.finditer(r'\\ex(fig)?(?=\{)',T): EX.append(args(T,m.end(),2))
PR=[args(T,m.end(),2) for m in re.finditer(r'\\pr(?=\{)',T)]
WO=[args(T,m.end(),4) for m in re.finditer(r'\\world(?=\{)',T)]
sE,sP=set(),set()
def E(i,*v):
    s=norm(EX[i-1][1]); sE.add(i)
    for z in v: assert has(z,s,0),('example',i,f(z),s)
def P(i,*v):
    s=norm(PR[i-1][1]); sP.add(i)
    for z in v: assert has(z,s,1),('practice',i,f(z),s)
def W(*v):
    for z in v: assert has(z,norm(WO[0][3]),0),('world',f(z),norm(WO[0][3]))
def done(skipE=(),skipP=()):
    assert sE|set(skipE)==set(range(1,len(EX)+1)),('examples not checked',set(range(1,len(EX)+1))-sE)
    assert sP|set(skipP)==set(range(1,len(PR)+1)),('practice not checked',set(range(1,len(PR)+1))-sP)
    print('ok',len(EX),'examples',len(PR),'practice')
def lin(p,q): return simplify((q[1]-p[1])*Rational(1)/(q[0]-p[0]))
def dist(p,q): return sqrt((p[0]-q[0])**2+(p[1]-q[1])**2)
def mid(p,q): return (Rational(p[0]+q[0],2),Rational(p[1]+q[1],2))
def rd(v,d=2): return f'{float(v)+1e-9:.{d}f}'
def line(m,c0): # y=mx+c as printed
    m,c0=map(nsimplify,(m,c0)); u={1:'x',-1:'-x'}.get(m,f(m)+'x' if m else ''); return 'y='+u+('' if c0==0 else ('+' if c0>0 else '')+f(c0))
def N(v): # money as printed, without commas; kobo only when needed
    v=round(float(v)+1e-9,2); return str(int(v)) if v==int(v) else f'{v:.2f}'
def O(i,v): # objective question i: the option at the printed letter must be v, and v must not be another option
    q,l=PR[i-1]; m=re.search(r'\\opts(?=\{)',q); o=[norm(z) for z in args(q,m.end(),4)]; sP.add(i); w=[z for z in o if z.startswith(f(v)) and re.fullmatch(r'(?!\d|\.\d|x|y|\\|\+|-|/).*|',z[len(f(v)):],re.S)]
    assert len(set(o))==4 and w==[o['ABCD'.index(l.strip())]],('objective',i,f(v),o,l)
