"""Shared by checks/vol2_07-*.py and vol2_08-*.py. Reads the printed LaTeX, recomputes each answer
from the printed problem, and compares it with the printed steps, answer and conditions."""
import re, os, random
import sympy as S
HERE=os.path.dirname(os.path.abspath(__file__))
def group(s,i):
    d=0
    for j in range(i,len(s)):
        if s[j]=='{' and s[j-1]!='\\': d+=1
        elif s[j]=='}' and s[j-1]!='\\':
            d-=1
            if d==0: return s[i+1:j],j+1
    raise ValueError(s[i:i+80])
def items(name):
    s=open(f'{HERE}/../vol2/{name}.tex').read(); out=[]
    for m in re.finditer(r'\\(exfig|ex|pr)\{',s):
        a,i=group(s,m.end()-1); b,_=group(s,i); out.append((m[1][:2],a,b))
    return out
def maths(s): return re.findall(r'\$(.*?)\$',s)
def rows(steps):
    r=[]; steps=re.sub(r'\\rule\[.*?\]\{.*?\}\{.*?\}','',steps)
    for l in re.split(r'\\\\(?:\[[^\]]*\])?\s*\n',steps): r.append(re.split(r'(?<!\\)&',l)[0].strip())
    return r
class P:                       # small LaTeX parser; env maps letters to values
    def __init__(s,t,env,dens=None):
        s.dens=[] if dens is None else dens; s.env=env
        for a in (r'\left',r'\right',r'\;',r'\,',r'\!',r'\displaystyle',r'\quad',r'\qquad',r'\checkmark',r'\ '): 
            t=re.sub(re.escape(a)+(r'(?![a-zA-Z])' if a[-1].isalpha() else ''),' ',t)
        s.t=t.replace('{,}','').replace('[','(').replace(']',')') if r'\sqrt[' not in t else t.replace('{,}',''); s.i=0
    def ws(s):
        while s.i<len(s.t) and s.t[s.i] in ' \n~': s.i+=1
    def pk(s,x): s.ws(); return s.t.startswith(x,s.i)
    def eat(s,x):
        if s.pk(x): s.i+=len(x); return True
    def sub(s,x): return P(x,s.env,s.dens).all()
    def all(s):
        v=s.expr(); s.ws(); assert s.i==len(s.t),(s.t,s.i); return v
    def expr(s):
        n=s.eat('-'); s.eat('+') ; v=s.term(); v=-v if n else v
        while 1:
            if s.eat('+'): v=v+s.term()
            elif s.eat('-'): v=v-s.term()
            else: return v
    def term(s):
        v=s.pow()
        while 1:
            if s.eat(r'\cdot') or s.eat(r'\times'):
                v=v*(-s.pow() if s.eat('-') else s.pow())
            elif s.eat('/'): v=v/s.pow()
            elif s.eat(r'\div'):
                d=s.pow(); s.dens.append(d); v=v/d
            else:
                s.ws()
                if s.i<len(s.t) and (s.t[s.i].isalnum() or s.t[s.i] in '({' or any(s.pk(q) for q in(r'\dfrac',r'\frac',r'\tfrac',r'\sqrt',r'\cancel',r'\pi',r'\bigl'))): v=v*s.pow()
                else: return v
    def pow(s):
        b=s.atom()
        if s.eat('^'):
            s.ws()
            if s.t[s.i]=='{': g,s.i=group(s.t,s.i); e=s.sub(g)
            else: e=s.sub(s.t[s.i]); s.i+=1
            b=b**e
        return b
    def grp(s): s.ws(); g,s.i=group(s.t,s.i); return s.sub(g)
    def atom(s):
        s.ws()
        for f in (r'\dfrac',r'\tfrac',r'\frac'):
            if s.eat(f):
                a=s.arg(); b=s.arg(); s.dens.append(b); return a/b
        if s.eat(r'\sqrt'):
            n=2
            if s.eat('['): j=s.t.index(']',s.i); n=int(s.t[s.i:j]); s.i=j+1
            a=s.grp()
            if n%2 and a.is_number and a.is_real and a<0: return -S.root(-a,n)
            return S.root(a,n)
        if s.eat(r'\cancel'): return s.grp()
        if s.eat(r'\pi'): return S.pi
        if s.t[s.i]=='{': return s.grp()
        if s.eat('('):
            v=s.expr(); assert s.eat(')'),s.t[s.i:]; return v
        m=re.match(r'\d+(\.\d+)?',s.t[s.i:])
        if m: s.i+=m.end(); return S.Rational(m[0])
        c=s.t[s.i]; assert c.isalpha(),(s.t,s.i); s.i+=1; return s.env[c]
    def arg(s):
        s.ws()
        if s.t[s.i]=='{': return s.grp()
        c=s.t[s.i]; s.i+=1; return s.sub(c)
SY={c:S.Symbol(c,real=True) for c in 'abcdghkmnprstxyzABCDEFGHJKLMNPT'}; SY['i']=S.I
random.seed(5); NUM={c:S.Rational(random.randint(700,3500),997) for c in SY if c!='i'}; NUM['i']=S.I
def val(t): return P(t,NUM).all()
def sym(t,dens=None): return P(t,SY,dens).all()
def close(a,b): return abs(S.N(a-b,30))<1e-15
def norm(p):
    p=S.Poly(p,*sorted(p.free_symbols,key=str)); p=p.primitive()[1]
    return (p if p.LC()>0 else -p).as_expr()
def conds(dens):
    """real excluded values, as normalized linear factors, from every denominator"""
    out=set()
    for d in dens:
        n=S.numer(S.together(d))
        if n.free_symbols:
            for f,_ in S.factor_list(n)[1]:
                if S.Poly(f).total_degree()==1: out.add(norm(f))
                else: assert not S.real_roots(f),f
    return out
def printed(t):
    """conditions printed as x\\neq 1,\\,-2 ; a\\neq 0"""
    out=set()
    for m in re.finditer(r'([a-zA-Z])\\neq\s*((?:[^$a-zA-Z\\]|\\,|\\dfrac\{\d+\}\{\d+\}|[a-zA-Z](?!\s*\\neq))+)',t.replace(r'\;','').replace(r'\quad','')):
        for v in re.split(r',|\\,',m[2]):
            v=v.strip(' ;\n')
            if v: out.add(norm(SY[m[1]]-sym(v)))
    return out
CONDS=lambda k,b: ' , '.join(rows(b) if k=='ex' else maths(b))
CLEAN=lambda r: re.sub(r'\\text\s*\{[^{}]*\}','@',r)
def pieces(row):
    """math pieces of a row, with words and conditions removed"""
    for q in re.split(r'@|\\longrightarrow|\\quad|\\qquad|(?<!\\),(?!\})',CLEAN(row)):
        q=q.replace(r'\;',' ').replace(r'\checkmark','').strip()
        if q and not re.search(r'\\neq|\\geq|\\leq|<|>',q): yield q
def simplify_topic(name,problem=lambda a:max(maths(a),key=len),excluded=True,skip=lambda a:False,verbose=False):
    n={'ex':0,'pr':0}
    for k,a,b in items(name):
        n[k]+=1
        if skip(a): continue
        p=problem(a); v=val(p); dens=[]; sym(p,dens)
        try:
            if k=='ex':
                for r in rows(b):
                    if 'LCD' in r: continue
                    for q in pieces(r):
                        w=[val(e) for e in q.split('=') if e.strip()]
                        assert all(close(e,w[0]) for e in w),q        # every printed equality is true
                        if q.startswith('=') or len(w)==1 or r is rows(b)[-1]: assert close(w[0],v),q
                assert close(val([q for r in rows(b) for q in pieces(r) if 'LCD' not in r][-1].split('=')[-1]),v)
                got=printed(CONDS(k,b))
            else:
                e=maths(b)[0]
                for e in e.split('='): assert close(val(e),v),e
                got=printed(CONDS(k,b))
            if excluded: assert got==conds(dens),(got,conds(dens))
        except Exception as x: raise AssertionError((name,k,n[k],a,repr(x)))
    print(name,'ok',n)
    return n
def equation_topic(name,skip=lambda a:False):
    x=SY['x']; n={'ex':0,'pr':0}
    for k,a,b in items(name):
        n[k]+=1
        if skip(a): continue
        p=maths(a)[0]; dens=[]; l,r=[sym(t,dens) for t in p.split('=')[:2]] if p.count('=')==1 else [sym(t,dens) for t in re.split('=',p.split(r',')[0])]
        bad={-f.subs(x,0)/f.coeff(x,1) for f in conds(dens)}
        num=S.numer(S.together(l-r)); num=S.expand(num)
        try:
            if num==0: assert 'All real' in b and all(str(q) in b for q in bad); continue
            sol={s for s in S.solve(num,x) if s.is_real}-bad
            ext=set(S.solve(num,x))&bad if True else set()
            given=re.sub(r'\([^()]*extraneous\)|\$x=[^$]*\$ is extraneous;','',b) if k=='pr' else rows(b)[-1]
            if k=='ex' and not sol: assert 'No solution' in b; continue
            if k=='ex' and not re.search(r'x=',given): given=[q for q in rows(b) if re.match(r'x=|.*longrightarrow.*x=',q)][-1]
            if k=='ex' and 'checkmark' in given: given=[q for q in rows(b) if re.match(r'x=',q)][-1]
            if k=='pr' and not sol: assert 'no solution' in b; continue
            got={sym(t) for t in re.findall(r'x=(-?(?:\\dfrac\{\d+\}\{\d+\}|[\d.]+))\s*(?=$|\$|\\text|,)',given.split('longrightarrow')[-1].strip())}
            assert got==sol,(got,sol)
            if 'neq' in a: assert printed(' , '.join(maths(a)))==conds(dens),(printed(a),conds(dens))
            if k=='ex':                                   # every step must be true for every solution
                for row in rows(b):
                    if 'checkmark' in row or 'neq' in row or 'LCD' in row: continue
                    for s0 in sol:
                        ok=[]
                        for q in re.split(r'@',CLEAN(row.split('longrightarrow')[0].rstrip('\\ ').replace(r'\;',''))):
                            if q.count('=')>=1:
                                e=dict(SY); e['x']=s0; w=[P(t,e).all() for t in q.split('=')]; ok.append(all(S.simplify(w[0]-t)==0 for t in w))
                        assert not ok or any(ok),row
        except Exception as z: raise AssertionError((name,k,n[k],a,repr(z)))
    print(name,'ok',n); return n

def simplest(t):
    """no perfect n-th power left under a radical, no radical in a denominator"""
    for m in re.finditer(r'\\sqrt(?:\[(\d+)\])?\{([^{}]*(?:\{\d+\}[^{}]*)*)\}',t):
        n=int(m[1] or 2); g=S.gcd_list([1])
        c=re.match(r'\d+',m[2])
        if c: assert all(e<n for e in S.factorint(int(c[0])).values()),t
        ex=[int(a or b or 1) for a,b in re.findall(r'[a-z](?:\^(?:(\d)|\{(\d+)\}))?',m[2])]
        assert all(e<n for e in ex),t
        if ex and not c: assert S.gcd_list(ex+[n])==1,t       # index reduced
    d=[]; P(t,{k:v for k,v in NUM.items()},d).all()
    assert all(x.is_rational for x in d),t
def radical_topic(name,skip=lambda a:False):
    simplify_topic(name,excluded=False,skip=skip)
    for k,a,b in items(name):
        if skip(a): continue
        last=(maths(b)[0] if k=='pr' else [q for r in rows(b) for q in pieces(r)][-1]).split('=')[-1]
        simplest(last)
