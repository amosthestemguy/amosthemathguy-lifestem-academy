# Shared by ss/checks/01-* to 04-*: reads the printed .tex, turns the printed math into sympy.
# T(n): loads topic n. has(text, values): every value is printed there. auto(): every line of pure numbers a=b=c is true,
# and every line that begins with = equals the expression in the line before it.
import os,sys
from sympy import *
from sympy.parsing.sympy_parser import parse_expr,standard_transformations as ST,implicit_multiplication_application as IM,rationalize
import re
H=os.path.dirname(os.path.abspath(__file__))
def arg(s,i):
    while s[i]!='{': i+=1
    d=0;j=i
    while 1:
        if s[j]=='\\': j+=2;continue
        d+=(s[j]=='{')-(s[j]=='}'); j+=1
        if d==0: return s[i+1:j-1],j
class T:
    def __init__(t,n):
        s=open(f'{H}/../topics/{n}.tex').read(); s=re.sub(r'\\rule\[[^\]]*\]\{[^}]*\}\{[^}]*\}','',s).replace('{-}','-'); t.ex=[];t.pr=[];t.s=s
        for m in re.finditer(r'\\(exfig|ex|pr)\{',s):
            a,i=arg(s,m.end()-1); b,i=arg(s,i); (t.pr if m[1]=='pr' else t.ex).append((a,b))
        t.w=[]
        for m in re.finditer(r'\\world\{',s):
            i=m.end()-1;w=[]
            for _ in range(4): a,i=arg(s,i);w.append(a)
            t.w.append(w)
        t.seen=set();t.seenx=set()
    def P(t,n,*v,q=None):
        "practice n: the printed answer shows the values v (numbers, expressions, or a piece of text); q: a piece of the question"
        a=t.pr[n-1]; t.seen.add(n); assert q is None or q in a[0],(n,q,a[0]); has(a[1],v,f'practice {n}')
    def E(t,n,*v,q=None):
        "example n: its lines show the values v"
        a=t.ex[n-1]; t.seenx.add(n); assert q is None or q in a[0],(n,q,a[0]); has(a[1],v,f'example {n}',True)
    def M(t,n,*v):
        "objective question n: the option named in the answer shows the values v, and no other option shows all of them"
        q,a=t.pr[n-1]; t.seen.add(n); i=q.index(r'\opts')+5; o=[]
        for _ in range(4): x,i=arg(q,i);o.append(x)
        k='ABCD'.index(a.strip()[0]); has(o[k],v,f'option {n}'); assert len(set(o))==4,o
        for j in range(4):
            if j==k: continue
            try: has(o[j],v,'')
            except AssertionError: continue
            assert 0,('two right options',n,o)
    def W(t,*v): has(t.w[0][3],v,'world')
    def hand(t,ex=(),pr=()): t.seenx|=set(ex); t.seen|=set(pr)
    def done(t):
        a=[i+1 for i in range(len(t.ex)) if i+1 not in t.seenx]; b=[i+1 for i in range(len(t.pr)) if i+1 not in t.seen]
        n=t.auto(); assert not a and not b,('not checked: examples',a,'practice',b); print('ok',len(t.ex),'examples',len(t.pr),'practice',n,'printed lines')
    def auto(t):
        n=0
        for q,b in t.ex:
            prev=None
            for r in re.split(r'\\\\(?:\[[^\]]*\])?',b):
                r=r.split('&')[0].strip()
                if r'\text' in r or r'\begin' in r or r'\equiv' in r or r'\ne' in r or r'\pm' in r or '<' in r or '>' in r or r'\overline' in r or r'\div' in r and 'r' in re.sub(r'\\\w+','',r): prev=None;continue
                for piece in re.split(r'\\quad|\\qquad|,(?!\})',r):
                    parts=[p for p in re.split(r'=|\\approx',piece)]
                    v=[]
                    for p in parts:
                        try: v.append(L(p) if p.strip() else None)
                        except Exception: v=None;break
                    if not v: prev=None;continue
                    if v[0] is None and prev is not None: v[0]=prev
                    v=[z for z in v if z is not None]
                    if len(v)<2: prev=v[0] if v else None;continue
                    fs=set().union(*[z.free_symbols for z in v]); ident=piece.strip().startswith('=') or not fs
                    if ident:
                        for z in v[1:]:
                            d=v[0]-z; d=simplify(d) if d.free_symbols else (0 if d==0 or abs(N(d))<1e-12*max(1,abs(N(z))) else d); ok=d==0 or (not d.free_symbols and (r'\approx' in piece or '.' in piece) and abs(N(d))<=.011*max(1,abs(N(z))))
                            assert ok,('line not true',q,r)
                        n+=1
                    prev=v[-1] if ident else None
        return n
def tex(s):
    s=re.sub(r'\\pmod(\{[^}]*\}| ?\w)','',s)
    s=re.sub(r'\\(?:d|t)frac',r'\\frac',s); s=s.replace('{,}','').replace(r'\left','').replace(r'\right','').replace(r'\,','').replace(r'\;','').replace(r'\naira','').replace(r'\%','').replace(r'\degree','')
    s=s.replace('{-}','-'); s=re.sub(r'\\text\{[^}]*\}','',s); s=re.sub(r'\\cancel',r'',s)
    s=re.sub(r'\\frac(\d)(\d)',r'\\frac{\1}{\2}',s)
    s=re.sub(r'\\sqrt\s*(\w)',r'\\sqrt{\1}',s)
    s=s.replace(r'\cdot','*').replace(r'\times','*').replace(r'\div','/').replace('[','(').replace(']',')') if r'\sqrt[' not in s else s.replace(r'\cdot','*').replace(r'\times','*').replace(r'\div','/')
    while r'\frac' in s:
        i=s.rindex(r'\frac'); a,j=arg(s,i+5); b,j=arg(s,j); s=s[:i]+f' (({a})/({b})) '+s[j:]
    while r'\sqrt' in s:
        i=s.rindex(r'\sqrt'); m=re.match(r'\\sqrt\[(\w+)\]',s[i:]); k=i+(m.end() if m else 5); a,j=arg(s,k); s=s[:i]+f' real_root(({a}),{m[1] if m else 2}) '+s[j:]
    P=r'\s*([\d.]+|[a-z])(?:\^(\{[^}]*\}|\w))?'; pw=lambda z,e: f'(({z})**({(e or "1").strip("{}")}))'
    s=re.sub(r'\\log_(\{\w+\}|\w)'+P+r'(?!\w)',lambda m:f' (log({pw(m[2],m[3])})/log({m[1].strip("{}")})) ',s)
    s=re.sub(r'\\log(?!_)'+P+r'(?!\w)',lambda m:f' (log({pw(m[1],m[2])})/log(10)) ',s)
    s=s.replace('{','(').replace('}',')').replace('^','**'); return s
def L(s):
    s=tex(s).strip().rstrip('.;'); 
    if '\\' in s or not s or re.search(r'[?!&]|[a-z]{4,}(?<!sqrt)(?<!root)',s.replace('real_root','')): raise ValueError(s)
    return parse_expr(s,transformations=ST+(rationalize,IM),local_dict={'E':Symbol('E'),'N':Symbol('N'),'S':Symbol('S'),'real_root':real_root,'log':log})
def vals(s):
    o=[]
    for m in re.findall(r'\$([^$]*)\$',s) if '$' in s else [s]:
        for p in re.split(r'=|\\approx|\\equiv|,(?!\})|\\text\{[^}]*\}|\\quad|\\\\(?:\[[^\]]*\])?|&|\\ne|\\le|\\ge|<|>|;|\\to',m):
            try: o.append(L(p))
            except Exception: pass
    for p in re.findall(r'-?\d[\d,]*(?:\.\d+)?',re.sub(r'\$[^$]*\$','',s).replace('{,}',',')):
        try: o.append(Rational(p.strip(',').replace(',','')))
        except Exception: pass
    return o
def same(a,b):
    try:
        d=a-b
        return simplify(d)==0 if d.free_symbols else bool(abs(N(d))<1e-9)
    except Exception: return False
def has(s,vs,where,rowwise=False):
    if rowwise: s=' '.join('$'+x.split('&')[0]+'$' for x in re.split(r'\\\\(?:\[[^\]]*\])?',s))+' '+' '.join(x.split('&')[1] for x in re.split(r'\\\\(?:\[[^\]]*\])?',s) if '&' in x and 'array' not in x)
    o=vals(s)
    for v in vs:
        if isinstance(v,str): assert v in s,(where,'text not printed:',v,s); continue
        v=sympify(v) if not isinstance(v,float) else Rational(str(v)); assert any(same(v,z) for z in o),(where,'value not printed:',v,o,s)
