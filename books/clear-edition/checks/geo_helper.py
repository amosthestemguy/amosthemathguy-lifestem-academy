"""Reads a topic file, turns its answers and worked steps into numbers, and compares them with values computed in the check file.
T=Topic('vol3/18-112.tex'); T.ex(1, value, ...); T.pr(1, value, ...); T.done()"""
import re,os
from sympy import sympify,N
def grab(s,i):
    d=0
    for j in range(i,len(s)):
        if s[j]=='\\':continue
        if s[j]=='{' and s[j-1]!='\\':d+=1
        if s[j]=='}' and s[j-1]!='\\':
            d-=1
            if d==0:return s[i+1:j],j+1
def args(s,cmd,n):
    out=[]
    for m in re.finditer(re.escape(cmd)+r'\{',s):
        i=m.end()-1;a=[]
        for _ in range(n):
            while s[i]!='{':i+=1
            x,i=grab(s,i);a.append(x)
        out.append((m.start(),a))
    return out
def num(s):
    """a LaTeX expression with no letters except pi -> number, or None"""
    s=re.sub(r'\\rule\[[^]]*\]\{[^}]*\}\{[^}]*\}','',s)
    s=re.sub(r'\\text\{[^{}]*\}(\^\{?\d\}?)?','',s);s=s.replace('^\\circ','').replace('\\%','/100').replace('{,}','').replace('$','')
    s=re.sub(r'\\[,;! ]|\\q?quad|\\left|\\right|\\displaystyle|~','',s);s=re.sub(r'(\d),(\d{3})',r'\1\2',s);s=s.replace('\\cdot','*').replace('\\times','*').strip(' .')
    for _ in range(4):
        s=re.sub(r'\\[dt]?frac(\d)(\d)',r'((\1)/(\2))',s)
        s=re.sub(r'\\sqrt\[3\]\{([^{}]*)\}',r'cbrt(\1)',s);s=re.sub(r'\\sqrt\{([^{}]*)\}',r'sqrt(\1)',s);s=re.sub(r'\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}',r'((\1)/(\2))',s)
    s=re.sub(r'\\sqrt(\d)',r'sqrt(\1)',s)
    s=s.replace('\\pi','pi').replace('^','**').replace('{','(').replace('}',')').replace('[','(').replace(']',')')
    if '\\' in s or not s:return None
    if re.search('[A-Za-z]',re.sub('sqrt|cbrt|pi','',s)):return None
    s=re.sub(r'(\d|\)|pi)\s*(?=(sqrt|cbrt|pi|\())',r'\1*',s);s=re.sub(r'(pi|\))\s*(?=\d)',r'\1*',s)
    try:v=sympify(s)
    except Exception:return None
    return v if getattr(v,'is_number',False) else None
def pieces(s):
    return [x for x in re.split(r'\\\\|&|\\approx|=|\\longrightarrow|\\quad|\\Rightarrow|;|,\\;|\\text\{ (?:and|or) \}|<|>|\\ ',s)]
class Topic:
    def __init__(t,f):
        s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..',f),encoding='utf-8').read()
        e=[(p,a[0],a[1]) for p,a in args(s,'\\ex',2)]+[(p,a[0],a[1]) for p,a in args(s,'\\exfig',3)]
        t.E=[x[1:] for x in sorted(e)];t.P=[a for _,a in args(s,'\\pr',2)];t.f=f;t.e=set();t.p=set();t.n=0
        for q,b in t.E:   # every chain a = b = c of numbers must be true
            for line in [y for x in b.split('\\\\') for y in re.split(r'\\q?quad|\\Rightarrow|,\\;',x.split('&')[0])]:
                c=re.split(r'(=|\\approx)',line);prev=None
                for i in range(0,len(c),2):
                    v=num(c[i])
                    if v is not None and prev is not None:
                        if c[i-1]=='=':assert abs(N(v-prev))<1e-9,(f,line)
                        else:assert abs(N(v-prev))<.06*max(1,abs(N(v))/100),(f,line)
                        t.n+=1
                    prev=v
    def has(t,s,v,w):
        if isinstance(v,str):assert v in s,(t.f,w,v,s);return
        g=[num(x) for x in pieces(s)];assert any(x is not None and abs(N(x-v))<(2e-3 if getattr(v,'is_Float',False) else 1e-9) for x in g),(t.f,w,v,s,g)
    def ex(t,k,*v):
        t.e.add(k)
        for x in v:t.has(t.E[k-1][1],x,'ex%d'%k)
    def pr(t,k,*v):
        t.p.add(k)
        for x in v:t.has(t.P[k-1][1],x,'pr%d'%k)
    def done(t,byhand_ex=(),byhand_pr=()):
        assert t.e|set(byhand_ex)==set(range(1,len(t.E)+1)),(t.f,'examples not checked',set(range(1,len(t.E)+1))-t.e)
        assert t.p|set(byhand_pr)==set(range(1,len(t.P)+1)),(t.f,'practice not checked',set(range(1,len(t.P)+1))-t.p)
        print(t.f,len(t.E),'examples',len(t.P),'practice, all checked;',t.n,'equalities')
