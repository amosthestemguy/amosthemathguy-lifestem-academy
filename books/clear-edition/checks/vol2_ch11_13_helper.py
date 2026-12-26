"""Helper for the checks of Volume 2, chapters 11 and 13.
load(name): reads the .tex file, checks every numeric '=' chain in the examples, and gives
E(n, value...) / P(n, value...): the computed values must appear in example n / practice answer n."""
from sympy import *
import re, os
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','vol2')
def group(s,i):
    assert s[i]=='{',s[i:i+40]; d=0
    for j in range(i,len(s)):
        if s[j]=='{' and s[j-1]!='\\': d+=1
        if s[j]=='}' and s[j-1]!='\\':
            d-=1
            if d==0: return s[i+1:j],j+1
def norm(s):
    s=s.replace('{,}','').replace('\\dfrac','\\frac').replace('\\fr{','\\frac{').replace('\\tfrac','\\frac').replace('\\$','$$')
    s=re.sub(r'\\frac(\d)(\d)',r'\\frac{\1}{\2}',s)
    s=re.sub(r'\\sqrt(\d)',r'\\sqrt{\1}',s)
    s=re.sub(r'(?<=\d),(?=\d{3}(?!\d))','',s)
    s=re.sub(r'\\[,;!]|\\quad|\\qquad|\s|\\ |~|(?<!\$)\$(?!\$)','',s)
    return s.replace('$$','')
def fmt(v):
    if isinstance(v,str): return norm(v)
    if isinstance(v,MatrixBase):
        return '\\mx{'+'\\\\'.join('&'.join(fmt(v[i,j]) for j in range(v.cols)) for i in range(v.rows))+'}'
    if isinstance(v,float): return repr(v)
    v=nsimplify(v)
    if v.is_Rational and not v.is_Integer: return ('-' if v<0 else '')+'\\frac{%d}{%d}'%(abs(v.p),v.q)
    return norm(latex(v))
def has(v,s):
    v=fmt(v)
    a=r'(?<![\d.])' if v[:1].isdigit() else ''
    b=r'(?!\d|\.\d)' if v[-1:].isdigit() else ''
    return re.search(a+re.escape(v)+b,s)
# ---- numeric evaluation of a LaTeX piece; None if it is not purely numeric ----
def ev(t):
    t=norm(t); t=t.replace('\\left','').replace('\\right','').replace('\\cdot','*').replace('\\times','*').replace('\\div','/')
    t=re.sub(r'\\mathbf\{(\d+)\}',r'\1',t)
    t=re.sub(r'\\text\{[^}]*\}','',t); t=re.sub(r'(\d+(?:\.\d+)?)\\%',r'(\1/100)',t)
    def conv(t):
        out='';i=0
        while i<len(t):
            for k in ('\\frac','\\sqrt','\\mx','\\dtm'):
                if t.startswith(k,i):
                    i+=len(k)
                    if k=='\\frac':
                        if t[i]!='{': return None
                        a,i=group(t,i); b,i=group(t,i); a,b=conv(a),conv(b)
                        if a is None or b is None: return None
                        r='((%s)/(S(1)*(%s)))'%(a,b)
                    elif k=='\\sqrt':
                        if t[i]=='[': return None
                        a,i=group(t,i); a=conv(a)
                        if a is None: return None
                        r='sqrt(%s)'%a
                    else:
                        a,i=group(t,i); R=[[conv(c) for c in row.split('&')] for row in a.split('\\\\')]
                        if any(c is None or c=='' for row in R for c in row): return None
                        r='Matrix([%s])'%','.join('['+','.join(row)+']' for row in R)
                        if k=='\\dtm': r+='.det()'
                        r='('+r+')'
                    if out and (out[-1].isdigit() or out[-1]==')'): r='*'+r
                    out+=r; break
            else:
                c=t[i]
                if c=='^':
                    if t[i+1]=='{': a,i=group(t,i+1)
                    else: a=t[i+1]; i+=2
                    out+='**(%s)'%a; continue
                if c=='!': out='factorial(%s)'%out if out.isdigit() else re.sub(r'(\d+|\([^()]*\))$',r'factorial(\1)',out); i+=1; continue
                if c=='[': c='('
                if c==']': c=')'
                if c not in '0123456789.+-*/()': return None
                if c=='(' and out and (out[-1].isdigit() or out[-1]==')'): out+='*'
                if c.isdigit() and out and out[-1]==')': out+='*'
                out+=c; i+=1
        return out
    r=conv(t)
    if not r or not re.search(r'\d',r): return None
    try: return eval(re.sub(r'(?<![\w.])(\d+)(?![\w.])',r'S(\1)',r))
    except Exception as e: return None
def top_split(s,pat):
    out=[];d=0;cur='';i=0
    while i<len(s):
        if s[i]=='{': d+=1
        if s[i]=='}': d-=1
        m=re.match(pat,s[i:])
        if d==0 and m: out.append(cur); out.append(m.group(0)); cur=''; i+=len(m.group(0)); continue
        cur+=s[i]; i+=1
    return out+[cur]
def chains(name,body):
    n=0
    for line in top_split(body,r'\\\\(\[[^\]]*\])?')[::2]:
        parts=top_split(line,r'&'); 
        pieces=[parts[0]]+re.findall(r'\$([^$]*)\$',' '.join(parts[2::2]))
        for p in pieces:
            for q in top_split(p,r'\\qquad|\\quad|\\;|,(?!\d)|\\text\{[^}]*\}|\\longrightarrow')[::2]:
                if q.strip()=='0=1': continue  # a false statement on purpose: no solution
                c=top_split(q,r'=|\\approx')
                for i in range(1,len(c),2):
                    a,b=ev(c[i-1]),ev(c[i+1])
                    if a is None or b is None: continue
                    n+=1
                    if isinstance(a,MatrixBase) or isinstance(b,MatrixBase): ok=(a==b)
                    elif c[i]=='=': ok=abs(N(a-b))<1e-9
                    else:
                        dp=re.search(r'\.(\d+)',norm(c[i+1])); ok=abs(N(a-b))<=0.5*10**(-len(dp.group(1)) if dp else 0)+1e-9
                    assert ok,(name,q,a,b)
    return n
def load(name):
    s=open(os.path.join(ROOT,name+'.tex')).read(); s=re.sub(r'(?<!\\)%.*','',s)
    ex,pr=[],[]
    for m in re.finditer(r'\\(exfig|ex|pr)\{',s):
        q,j=group(s,m.end()-1); j+=len(s[j:])-len(s[j:].lstrip()); b,j=group(s,j)
        (pr if m.group(1)=='pr' else ex).append((q,b))
    tot=sum(chains(name,b) for q,b in ex)
    used={'E':set(),'P':set()}
    def mk(L,k):
        def f(n,*vals):
            used[k].add(n); t=norm(L[n-1][1])
            for v in vals: assert has(v,t),(name,k,n,fmt(v),t)
        return f
    def done(by_hand_E=(),by_hand_P=()):
        mE=set(range(1,len(ex)+1))-used['E']-set(by_hand_E); mP=set(range(1,len(pr)+1))-used['P']-set(by_hand_P)
        assert not mE and not mP,(name,'not checked',mE,mP)
        print(name,'ok:',len(ex),'examples,',len(pr),'practice,',tot,'step equalities')
    return mk(ex,'E'),mk(pr,'P'),done
def M(*rows): return Matrix(rows)
x,y,z,k=symbols('x y z k')
# ---- statistics, computed from the data ----
def R_(v): return Rational(str(v)) if not isinstance(v,Basic) else v
def mean_(L): return sum(map(R_,L))/S(len(L))
def med(L): L=sorted(map(R_,L)); n=len(L); return L[n//2] if n%2 else (L[n//2-1]+L[n//2])/2
def quart(L): L=sorted(L); n=len(L); return med(L[:n//2]),med(L),med(L[(n+1)//2:])
def dec(v): # exact decimal
    s='%.6f'%float(v); s=s.rstrip('0').rstrip('.'); assert abs(float(s)-float(v))<1e-12; return s
def rnd(v,d=2): return '%.*f'%(d,floor(R_(v)*10**d+S.Half)/10.0**d if v>=0 else -(floor(-v*10**d+S.Half)/10.0**d))
def fences(L):
    a,_,b=quart(L) if len(L)!=2 else (R_(L[0]),0,R_(L[1])); q=b-a; return a-q*Rational(3,2),b+q*Rational(3,2)
