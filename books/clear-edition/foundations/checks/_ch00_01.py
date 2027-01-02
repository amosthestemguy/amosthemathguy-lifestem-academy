"""Helper for chapters 0 and 1 (00-01 to 00-09, 01-09, 01-11 to 01-14, m00, m01).
start(name): evaluates every arithmetic equality in the file's math, then returns the \\pr answers.
pr(name, [...]): each entry holds the numbers (in order) or the exact text the answer must give."""
import re,os
from fractions import Fraction as F
from datetime import date,timedelta
from math import gcd,lcm,isqrt
D=os.path.dirname(os.path.abspath(__file__))+'/../'
def load(n): return open(D+n+'.tex').read()
def clean(s):
    s=s.replace('{,}',',').replace('{\\naira}','').replace('\\naira','').replace('\\$','').replace('\\pounds','').replace('\\texteuro','')
    s=re.sub(r'\\(?:rule|raisebox)\{[^}]*\}\{[^}]*\}','',s); s=re.sub(r'(?<=\d),(?=\d{3})','',s); return s
def nums(s):
    s=clean(s); s=re.sub(r'(\d+)\\[dt]?frac\{?(\d+)\}?\{?(\d+)\}?',lambda m:str(int(m[1])*int(m[3])+int(m[2]))+'/'+m[3],s)
    s=re.sub(r'\\[dt]?frac\{?(\d+)\}?\{?(\d+)\}?',r' \1/\2',s)
    return [F(t) for t in re.findall(r'\d+/\d+|\d+(?:\.\d+)?',s)]
def ev(t):
    t=re.sub(r'(\d+)\\[dt]?frac\{?(\d)\}?\{?(\d)\}?',r'(\1+F(\2,\3))',t)
    for _ in range(3):
        t=re.sub(r'\\sqrt\[3\]\{([^{}]*)\}',r'cbrt(\1)',t); t=re.sub(r'\\sqrt\{([^{}]*)\}',r'sqrt(\1)',t)
        t=re.sub(r'\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}',r'((\1)*F(1)/(\2))',t); t=re.sub(r'\\[dt]?frac(\d)(\d)',r'F(\1,\2)',t)
    t=t.replace('\\left','').replace('\\right','').replace('\\times','*').replace('\\div','/').replace('^','**')
    t=re.sub(r'\\underline\{(\d+)\}',r'\1',t); t=re.sub(r'\s+','',t).strip('.,;')
    if not re.fullmatch(r'(?:F\(|sqrt|cbrt|[\d.+\-*/(),])+',t) or not re.search(r'\d',t): return None
    t=re.sub(r'(?<![\w.])(\d+(?:\.\d+)?)',r"F('\1')",t)
    def root(v,k):
        v=F(v); r=lambda n:next(i for i in range(n+1) if i**k>=n)
        q=F(r(v.numerator),r(v.denominator)); assert q**k==v; return q
    try: return eval(t,{'F':lambda a,b=1:F(a)/F(b),'sqrt':lambda v:root(v,2),'cbrt':lambda v:root(v,3)})
    except (SyntaxError,TypeError): return None
def start(n):
    s=clean(load(n)); s=re.sub(r'%.*','',s); s=re.sub(r'\\begin\{(array|tikzpicture)\}.*?\\end\{\1\}','',s,flags=re.S)
    s=re.sub(r'Is \$[^$]*\$ true|A student writes.*','',s)      # false on purpose
    k=0
    def rem(m):                                                 # a / b = q remainder r
        nonlocal k; x=[int(v) for v in m.groups()]; assert divmod(x[0],x[1])==(x[2],x[3]),(n,m[0]); k+=1; return ''
    s=re.sub(r'(\d+)\\div ?(\d+)=(\d+)\$? ?(?:\\text\{)? ?remainder ?\}? ?(\d+)',rem,s)
    c=re.findall(r'\$([^$]+)\$',s)+[l.split('&')[0] for l in s.split('\n') if '&' in l]
    for m in c:
        for part in re.split(r'\\q?quad|\\;|\\\\|\\text\{,? ?(?:so|and) ?\}|,\\|, |\\longrightarrow',re.sub(r'\$','',m)):
            for op in re.finditer(r'[^=]+(?:=[^=]+)+',part):
                v=[ev(x) for x in op[0].split('=')]
                v=[x for x in v if x is not None]
                if len(v)>1: assert len(set(v))==1,(n,part,v); k+=1
    return k
def group(s,i):
    d=0;j=i
    while True:
        if s[j]=='{': d+=1
        if s[j]=='}':
            d-=1
            if d==0: return s[i+1:j],j+1
        j+=1
def answers(n):
    s=load(n);o=[]
    for m in re.finditer(r'\\pr\{',s):
        a,j=group(s,m.end()-1);b,_=group(s,j);o.append((a,b))
    return o
def pr(n,exp):
    a=answers(n); assert len(a)==len(exp),(n,len(a),len(exp))
    for (q,b),e in zip(a,exp):
        if isinstance(e,str): assert e.lower() in re.sub(r'\s+',' ',clean(b)).lower(),(n,q,b,e)
        else:
            e=list(e) if isinstance(e,(list,tuple)) else [e]
            assert nums(b)==[F(str(x)) if isinstance(x,float) else F(x) for x in e],(n,q,b,e)
    print(n,'ok:',len(a),'answers,',start(n),'equalities')
O='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
T='x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
def words(n):
    if n<20: return O[n]
    if n<100: return T[n//10]+('-'+O[n%10] if n%10 else '')
    if n<1000: return O[n//100]+' hundred'+(' '+words(n%100) if n%100 else '')
    return words(n//1000)+' thousand'+(' '+words(n%1000) if n%1000 else '')
def rnd(x,p):
    "round half up to the place p (10, 100, F(1,10) ...)"
    q=F(str(x))/p+F(1,2); return (q.numerator//q.denominator)*p
def yn(b): return 'yes' if b else 'no'
def fac(n):
    o={};p=2
    while n>1:
        while n%p==0:o[p]=o.get(p,0)+1;n//=p
        p+=1
    return o
def sq(n): return isqrt(n)**2==n
