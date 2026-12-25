# Shared by checks/vol2_05-*.py and vol2_06-*.py. Reads the printed .tex file, turns the math into sympy,
# and tests every step of every example and every practice answer against the printed problem.
from sympy import *
import re,os,sys
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','vol2')
def arg(s,i):
    while s[i]!='{': i+=1
    d=0
    for j in range(i,len(s)):
        if s[j]=='{': d+=1
        if s[j]=='}':
            d-=1
            if d==0: return s[i+1:j],j+1
def load(n):
    s=re.sub(r'\\\\\[\d+pt\]',r'\\\\',open(os.path.join(ROOT,n+'.tex')).read()); ex=[];pr=[]
    for m in re.finditer(r'\\(exfig|ex|pr)\{',s):
        a,i=arg(s,m.end()-1); b,i=arg(s,i); (pr if m[1]=='pr' else ex).append((a,b))
    return ex,pr
def mth(s): return re.findall(r'\$([^$]*)\$',s)
class P:
    def __init__(z,s):
        s=s.replace('{,}','').replace(r'\left','').replace(r'\right','').replace(r'\dfrac',r'\frac').replace(r'\div','/').replace(r'\times','*').replace(r'\cdot','*')
        s=re.sub(r'\\[;,!:]|\\q?quad|~|\\ ','',s); s=re.sub(r'\\mathbf','',s); s=re.sub(r'\\[Bb]ig+[lr]?','',s)
        z.t=re.findall(r'\d+\.?\d*|\\[a-z]+|[^\s]',s); z.i=0
    def pk(z): return z.t[z.i] if z.i<len(z.t) else None
    def nx(z): z.i+=1; return z.t[z.i-1]
    def E(z):
        g=1
        if z.pk() in('+','-'): g=-1 if z.nx()=='-' else 1
        v=g*z.T()
        while z.pk() in('+','-'):
            v=v+z.T() if z.nx()=='+' else v-z.T()
        return v
    def T(z):
        v=z.F()
        while z.pk() is not None and z.pk() not in ('+','-',')','}',']'):
            if z.pk()=='*': z.nx(); v=v*z.F()
            elif z.pk()=='/': z.nx(); v=v/z.F()
            else: v=v*z.F()
        return v
    def F(z):
        t=z.nx()
        if t in '([{': v=z.E(); z.nx()
        elif t=='-': return -z.F()
        elif t==r'\frac':
            z.nx(); a=z.E(); z.nx(); z.nx(); b=z.E(); z.nx(); v=a/b
        elif re.match(r'\d',t): v=Rational(t)
        elif re.fullmatch('[a-zA-Z]',t): v=Symbol(t)
        else: raise ValueError(t)
        while z.pk()=='^':
            z.nx()
            if z.pk()=='{': z.nx(); e=z.E(); z.nx()
            else:
                t=z.nx(); e=Rational(t[0]) if t.isdigit() else Symbol(t)
                if t.isdigit() and len(t)>1: z.t.insert(z.i,t[1:])
            v=v**e
        return v
def L(s):
    p=P(s); v=p.E()
    if p.pk() is not None: raise ValueError(s)
    return v
def eq(a,b): return simplify(a-b)==0
def rows(b): # left cells of the example
    out=[];d=0;cur='';k=0;i=0
    while i<len(b):
        if b.startswith(r'\begin',i): k+=1
        if b.startswith(r'\end',i): k-=1
        if b[i] in '{}': d+=1 if b[i]=='{' else -1
        if k==0 and d==0 and b.startswith(r'\\',i): out.append(cur);cur='';i+=2;continue
        cur+=b[i];i+=1
    out.append(cur); r=[]
    for c in out:
        k=0
        for j in range(len(c)):
            if c.startswith(r'\begin',j):k+=1
            if c.startswith(r'\end',j):k-=1
            if c[j]=='&' and k==0: c=c[:j];break
        r.append(c.strip())
    return r
def steps(ex,skip=()):
    "every '=' chain in an example must equal the problem; returns the rows that need a check by hand"
    hand=[]
    for n,(q,b) in enumerate(ex,1):
        if n in skip: continue
        p=L(mth(q)[-1])
        for r in rows(b):
            if r'\text' in r or r'\begin' in r or r'\longrightarrow' in r: hand.append((n,r[:90])); continue
            for part in r.split('='):
                if part.strip():
                    try: v=L(part)
                    except (ValueError,TypeError,IndexError): hand.append((n,part)); continue
                    assert eq(p,v),(n,q,part)
    if '-v' in sys.argv:
        for h in hand: print('  by hand:',h)
    return hand
def answers(pr,skip=()):
    for n,(q,a) in enumerate(pr,1):
        if n not in skip: assert eq(L(mth(q)[-1]),L(mth(a)[0].split('=')[-1])),(n,q,a)
def factored(s):
    "every factor printed in s is irreducible over the integers and has no common number left in it"
    z=P(s); n=0
    if z.pk()=='-': z.nx()
    while z.pk() is not None:
        assert z.pk() not in '+-',s  # a sum, not a product
        f=z.F(); b=f.base if f.is_Pow else f; n+=1
        if b.is_number or b.is_Symbol: continue
        c,l=factor_list(b); assert abs(c)==1 and len(l)==1 and l[0][1]==1,(s,b)
    assert n>1 or f.is_Pow,s
def isfac(s):
    try: factored(s); return True
    except AssertionError: return False
def facs(pr,skip=()):
    answers(pr,skip)
    for n,(q,a) in enumerate(pr,1):
        if n not in skip: factored(mth(a)[0])

def acsteps(ex,skip=()):
    "trinomials: rows with a comma hold the two-number search; the pair must multiply to a*c and add to b"
    for n,(q,b) in enumerate(ex,1):
        if n in skip: continue
        p=L(mth(q)[-1]); X=Symbol('x'); t=Poly(p.subs(Symbol('y'),1),X).primitive()[1]
        while t.eval(0)==0: t=quo(t,Poly(X,X))
        if t.LC()<0: t=-t
        c=[v for v in t.all_coeffs()]
        if len(c)==5: c=c[::2]
        A,B,C=c; got=0
        for r in rows(b):
            if ',' in r and r'\text' not in r:
                e=[[L(z).subs({Symbol('a'):A,Symbol('b'):B,Symbol('c'):C}) for z in w.split('=')] for w in r.split(',')]
                assert [set(w) for w in e]==[{A*C},{B}],(n,r); got+=1
            elif r'\text' not in r and r'\begin' not in r:
                for w in r.split('='):
                    if w.strip(): assert eq(p,L(w)),(n,w)
        assert got==2 and any(isfac(w) for r in rows(b) if '\\' not in r and ',' not in r for w in r.split('=') if w),(n,got)
def sols(s,v=None):
    "solution set of a row such as (x-3)(x+2)=0  or  x=3 \\text{ or } x=-2  or  x=\\pm 3"
    out=set()
    for w in re.split(r'\\text\{,? ?or \}|\\text\{ or \}|,',s):
        l,r=w.split('=')
        for g in ((r.replace(r'\pm',''),'-'+r.replace(r'\pm','')) if r'\pm' in r else (r,)):
            e=L(l)-L(g); out|=set(solve(e,v or list(e.free_symbols)[0]))
    return out
def solved(ex,skip=()):
    for n,(q,b) in enumerate(ex,1):
        if n in skip: continue
        want=sols(mth(q)[-1])
        for r in rows(b):
            if r and not re.search(r'\\text\{(?!,? ?or )',r): assert sols(r)==want,(n,r,want)
