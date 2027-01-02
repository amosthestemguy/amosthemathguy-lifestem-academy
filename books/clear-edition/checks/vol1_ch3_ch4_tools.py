"""Reads the printed LaTeX of a topic, then recomputes it.
run('04-02', ex={...}, pr={...}): ex/pr give hand-written checks (True/False) for the items that are not plain math;
every other item is parsed from the .tex file: value and expression problems must equal every step and the answer,
'Evaluate ... when x=..' is substituted, and equations are solved with sympy (every step must keep the same solution)."""
import re,os
from sympy import sympify,simplify,symbols,solveset,S,Rational as Q,Eq
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','vol1')
def args(s,i,n):
    out=[]
    for _ in range(n):
        while s[i]!='{': i+=1
        d=0;j=i
        while 1:
            if s[j]=='\\': j+=2; continue
            d+=(s[j]=='{')-(s[j]=='}')
            if d==0: break
            j+=1
        out.append(s[i+1:j]); i=j+1
    return out
def items(f):
    t=re.sub(r'\\rule(?:\[[^\]]*\])?\{0pt\}\{\d+pt\}','',open(os.path.join(D,f+'.tex')).read()); ex=[];pr=[]
    for m in re.finditer(r'\\(exfig|ex|pr)\{',t):
        k=m.group(1); a=args(t,m.end()-1,2); (pr if k=='pr' else ex).append(a)
    return ex,pr
def expr(s):
    s=re.sub(r'\\text\{[^{}]*\}(\^\d)?','',s); s=re.sub(r'\\(over|under)set\{[^{}]*\}\{\\cancel\{([^{}]*)\}\}',r'(\2)',s)
    s=re.sub(r'\\cancel\{([^{}]*)\}',r'(\1)',s); s=s.replace('{,}','').replace(r'\$','').replace('^\\circ','')
    s=re.sub(r'\\(left|right|bigl|bigr|Bigl|Bigr|displaystyle|mathbf|[,;!:])',' ',s)
    s=re.sub(r'\\dfrac(\d)(\d)',r'\\dfrac{\1}{\2}',s)
    while 1:
        i=s.rfind(r'\dfrac')
        if i<0: break
        a,b=args(s,i,2); j=i+6
        for _ in range(2):
            j=s.index('{',j); d=0
            while 1:
                d+=(s[j]=='{')-(s[j]=='}'); j+=1
                if d==0: break
        p=re.search(r'(\d+)\s*$',s[:i]); fr='((%s)/(%s))'%(a,b)
        s=(s[:p.start()]+'(%s+%s)'%(p.group(1),fr) if p else s[:i]+fr)+s[j:]
    s=s.replace(r'\times','*').replace(r'\cdot','*').replace(r'\div','/').replace('{','(').replace('}',')').replace('[','(').replace(']',')').replace('^','**')
    s=re.sub(r'\s+','',s); assert '\\' not in s,s
    for _ in range(2): s=re.sub(r'(?<=[\w)])(?=\()|(?<=\))(?=\w)|(?<=[0-9a-zA-Z])(?=[a-zA-Z])','*',s)
    return sympify(s,locals={c:symbols(c) for c in 'abcdefghijklmnopqrstuvwxyzACFIPNES'},rational=True)
same=lambda a,b: simplify(a-b)==0
def math(s): return re.findall(r'(?<!\\)\$((?:\\\$|[^$])*)\$',s)
def rows(b):
    r=[]
    for x in re.split(r'\\\\(?:\[[^\]]*\])?',b):
        l=re.split(r'(?<!\\)&',x)[0]; r+=[p for p in re.split(r'\\q?quad|\\text\{ or \}|\\longrightarrow',l) if re.sub(r'\\text\{[^{}]*\}|\s','',p)]
    return r
def sol(e):
    l,r=e.split('='); f=expr(l)-expr(r); v=sorted(f.free_symbols,key=str) or list((expr(l)+expr(r)).free_symbols)
    return solveset(Eq(simplify(f),0),v[0],S.Complexes) if v else (S.Complexes if simplify(f)==0 else S.EmptySet)
def chain(r,target=None,skip=()):
    for x in r:
        p=[expr(q) for q in x.split('=') if q.strip() and not re.fullmatch(r'\s*[PdAFICV]\s*',q)]
        for q in p:
            assert same(q,target if target is not None else p[0]),(x,q,target)
def check(prob,steps):
    m=math(prob); assert m,prob
    if m[0].count('=')==1 and re.match(r'Solve|\$',prob) and len(m)==1:   # equation
        s=sol(m[0]); last=False
        for x in steps:
            if x.lstrip().startswith(r'\text{Check'): chain([x]); continue
            y=x.split('=')
            if len(y)>2: chain(['='.join(y[1:])]); x='='.join(y[:2])
            assert sol(x)==s,(prob,x,s,sol(x)); last=re.fullmatch(r'\s*[a-z]\s*=.*',x) is not None
        assert last,(prob,'not solved')
        return
    sub=[re.fullmatch(r'\s*([a-zC])\s*=(.*)',x) for q in m[1:] for x in q.split(',\\;')]; t=expr(m[0].split('=')[-1]); assert '=' not in m[0] or sub,prob
    t=t.subs({symbols(a.group(1)):expr(a.group(2)) for a in sub if a},simultaneous=True)
    assert steps; chain(steps,t)
def run(f,ex={},pr={}):
    E,P=items(f)
    for name,L,H in(('example',E,ex),('practice',P,pr)):
        for n,(a,b) in enumerate(L,1):
            if n in H: assert H[n] is True or bool(H[n]),(f,name,n); continue
            try: check(a,rows(b) if name=='example' else (math(b) or [b]))
            except Exception as e: raise SystemExit(f'{f} {name} {n}: {a} -> {b}\n   {type(e).__name__} {e}')
        assert not [k for k in H if k>len(L)]
    print(f,'ok:',len(E),'examples,',len(P),'practice;','by hand',len(ex),len(pr)); return E,P
def last(f,kind,n):
    "the printed final expression of item n"
    a,b=items(f)[kind=='pr'][n-1]; r=rows(b) if kind=='ex' else (math(b) or [b]); return expr(r[-1].split('=')[-1])
