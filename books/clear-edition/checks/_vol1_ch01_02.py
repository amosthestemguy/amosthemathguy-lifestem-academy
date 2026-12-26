# Shared by checks/vol1_01-02 ... vol1_02-99. Reads the topic file itself, so the printed work is what gets checked.
import re,os
from sympy import Symbol,solve,Abs
from sympy.parsing.sympy_parser import parse_expr,standard_transformations as T,implicit_multiplication as I,rationalize
D=os.path.dirname(os.path.abspath(__file__))+'/../vol1/'
def grab(s,i):                       # brace group that starts at s[i]
    d=0
    for j in range(i,len(s)):
        if s[j]=='{' and s[j-1]!='\\': d+=1
        if s[j]=='}' and s[j-1]!='\\':
            d-=1
            if d==0: return s[i+1:j],j+1
def load(name):
    s=open(D+name+'.tex').read(); ex=[];pr=[]
    for m in re.finditer(r'^\\(exfig|ex|pr)\{',s,re.M):
        a,j=grab(s,m.end()-1); b,_=grab(s,j)
        (pr if m[1]=='pr' else ex).append((a,b))
    return ex,pr
def split(b):                        # rows of the example table; \\ inside an array does not count
    out=[''];d=0;i=0
    while i<len(b):
        if b[i]=='{': d+=1
        if b[i]=='}': d-=1
        if b.startswith('\\\\',i) and d==0: out.append('');i+=2;continue
        out[-1]+=b[i];i+=1
    return out
def py(t):
    t=re.sub(r'\\rule\[[^]]*\]\{[^}]*\}\{[^}]*\}','',t); t=t.replace('{,}','').replace('{-}','-').replace('\\;',' ').replace('\\,',' ').replace('\\$','').replace('\\square','x').replace('\\Box','x')
    while '\\dfrac{' in t or '\\frac{' in t:
        m=re.search(r'\\d?frac\{',t); a,j=grab(t,m.end()-1); b,k=grab(t,j); t=t[:m.start()]+'(('+a+')/('+b+'))'+t[k:]
    t=t.replace('\\lvert','abs(').replace('\\rvert',')').replace('\\times','*').replace('\\cdot','*').replace('\\div','/').replace('[','(').replace(']',')')
    t=re.sub(r'\^\{(\d+)\}',r'**\1',t); t=re.sub(r'\^(\d)',r'**\1',t)
    return t.strip()
def ev(t):
    t=py(t)
    if re.search(r'\\|[a-zA-Z]{2,}(?<!abs)',t.replace('abs','')) or not re.search(r'[\da-z]',t): raise ValueError(t)
    return parse_expr(t,local_dict={'abs':Abs,**{c:Symbol(c) for c in 'abcdhkmnprtwxyqs'}},transformations=T+(I,rationalize))
def true(seg):                       # a numeric statement such as 12-8=4 or -9<-4<0; None if it is not one
    p=re.split(r'(=|<|>|\\neq)',seg)
    if len(p)<3: return None
    try: v=[ev(x) for x in p[::2]]
    except Exception: return None
    if any(isinstance(x,(tuple,bool)) or x.free_symbols for x in v): return None
    return all({'=':a==b,'<':a<b,'>':a>b}[o] for a,o,b in zip(v,p[1::2],v[1:]))
def notes(name):                     # every numeric statement in the whole file is true
    s=open(D+name+'.tex').read(); n=0
    for m in re.findall(r'\$([^$]+)\$',s.replace('\\$','')):
        r=true(m); assert r is not False,m; n+=r is True
    for a,b in load(name)[0]:
        for r in split(b):
            for seg in re.split(r'\\qquad|\\quad',r.split(' & ')[0]):
                t=true(seg); assert t is not False,seg; n+=t is True
    return n
def math(p): return re.findall(r'\$([^$]+)\$',p)[-1]
def array(c):                        # result of a stacked + - x: last row, digits only
    return int(re.sub(r'\D','',c.split(' & ')[0].split(r'\hline')[-1].replace(r'\rlap{,}','')))
def simplifies(name,skip=()):        # each line of work "= ..." and each stacked answer equals the problem
    n=0
    for i,(p,b) in enumerate(load(name)[0],1):
        if i in skip: continue
        v=ev(math(p)); last=None
        for r in split(b):
            c=r.split(' & ')[0].strip()
            if 'array' in c:
                if 'div' not in p: assert array(c)==v,(i,p); last=v
                continue
            if re.match(r'(\\rule\S*)?=',c):
                for q in re.sub(r'^(\\rule\S*)?=','',c).split('='): last=ev(q); assert last==v,(i,c)
            elif '=' in c: last=ev(c.split('=')[-1]) if 'text{ R' not in c else v
        assert last==v,(i,p,last,v); n+=1
    return n
def eqn(t): a,b=t.split('='); return ev(a)-ev(b)
def sols(t):
    e=eqn(t); x,=e.free_symbols; return x,solve(e,x)
def equations(name):                 # every line of work has the same solution as the problem
    ex,pr=load(name)
    for p,b in ex:
        x,s=sols(math(p)); assert len(s)==1; last=None
        for r in split(b):
            c=r.split(' & ')[0]; e=eqn(c)
            if e.free_symbols: assert sols(c)==(x,s),(p,c); last=py(c)
            else: assert e==0,(p,c)
        assert last.replace(' ','') in ('%s=%s'%(x,s[0]),'%s=%s'%(s[0],x)),(p,last)
    for p,a in pr: assert sols(math(p))==sols(math(a)),(p,a)
    return len(ex),len(pr)
def num(a): return ev(re.sub(r'[$,]|units?','',a))
def practice(name,skip=()):          # printed answer = value of the printed problem
    for i,(p,a) in enumerate(load(name)[1],1):
        if i in skip: continue
        v=ev(math(p))
        if ' R ' in a:
            q=p.replace('{,}','').strip('$').split('\\div'); d,m=divmod(int(q[0]),int(q[1])); assert a=='%d R %d'%(d,m),(i,a)
        else: assert num(a)==v,(i,p,a)
def show(name): e,p=load(name); print(name,len(e),'examples',len(p),'practice',notes(name),'statements ok')
