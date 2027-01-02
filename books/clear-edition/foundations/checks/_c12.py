# Shared by 12-01..12-13 and m12. T(name) reads the .tex file; E/P/W compare the numbers printed there with values the check works out itself.
import re,os
from fractions import Fraction as F
from math import isqrt
H=os.path.dirname(os.path.abspath(__file__))
def grp(s,i):
    d=0
    for j in range(i,len(s)):
        d+=(s[j]=='{')-(s[j]=='}')
        if d==0: return s[i+1:j],j+1
def args(s,cmd,k):
    out=[]
    for m in re.finditer(r'\\'+cmd+r'(?=\{)',s):
        i=m.end();a=[]
        for _ in range(k): g,i=grp(s,i);a.append(g)
        out.append(a)
    return out
def nopic(s): return re.sub(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}','',s,flags=re.S)
def nums(s):
    s=nopic(s).replace('{,}','').replace('{:}',':');s=re.sub(r'(?<=\d),(?=\d{3})','',s)
    s=re.sub(r'\\rule\[.*?\]\{.*?\}\{.*?\}|\$\^[23]\$|\^\{?[23]\}?|\\hspace\{.*?\}','',s)
    s=re.sub(r'\\d?frac\{?(\d+)\}?\{?(\d+)\}?',r' \1/\2 ',s)
    return [F(x) for x in re.findall(r'\d+/\d+|\d+\.\d+|\d+',s)]
UN=r'(?:cm|km|mm|mL|ha|kg|min|liters|tiles|turns|faces|boxes|balls|squares|triangles|m|g|L|h)(?:\$\^[23]\$)?(?:/s)?'
def val(t):
    t=re.sub(r'\\text\{ ?'+UN+r'\}|\^\\circ|\\text\{C\}|\\,|\\ |\\left|\\right|\{,\}','',t.replace(r'^\circ',''))
    t=re.sub(r'\\rule\[.*?\]\{.*?\}\{.*?\}','',t).strip()
    t=re.sub(r'\\d?frac\{([^{}]*)\}\{([^{}]*)\}',r'((\1)/(\2))',t);t=re.sub(r'\\d?frac(\d)(\d)',r'((\1)/(\2))',t)
    t=re.sub(r'\\sqrt\{?(\d+)\}?',lambda m:str(isqrt(int(m[1]))) if isqrt(int(m[1]))**2==int(m[1]) else 'x',t)
    t=t.replace(r'\times','*').replace(r'\div','/').replace('^','**').replace(r'\pi','p')
    t=re.sub(r'(?<=[\d)p])\s*(?=[(p])|(?<=[p)])\s*(?=\d)','*',t)
    if not t or re.search(r'[^\d.()+\-*/p\s]',t): return None
    t=re.sub(r'\d+\.\d+|\d+',lambda m:f"F('{m[0]}')",t)
    try: return [eval(t,{'F':F,'p':F(x)}) for x in(3,5,7)] # pi kept as a symbol: the two sides must agree for three values of p
    except (SyntaxError,TypeError): return None
class T:
    def __init__(s,name):
        t=open(f'{H}/../'+('missions/12.tex' if name=='m12' else f'topics/{name}.tex')).read()
        s.name=name;L=[(m.start(),m[1]) for m in re.finditer(r'\\(exfig|ex)(?=\{)',t)]
        s.ex=[args(t[i:],c,2)[0] for i,c in L];s.pr=args(t,'pr',2);w=args(t,'world',4);s.w=w[0] if w else None;s.seenE=set();s.seenP=set();s.n=0
        for q,b in s.ex:
            for r in re.split(r'\\\\(?!\w)',b):
                m=r.split('&')[0];u=set(re.findall(r'\\text\{ ?('+UN+r')\}',m))
                if len(u)>1 or r'\approx' in m or ':' in m: continue
                v=[x for x in map(val,m.split('=')) if x]
                for a,c in zip(v,v[1:]): assert a==c,(name,m);s.n+=1
    def E(s,i,*v): # the values worked out here are printed in the working of example i, the last one in its last rows
        N=nums(re.sub(r'\\text\{(?!'+' ?'+UN+r'\})[^{}]*?\}',lambda m:m[0],s.ex[i-1][1]))
        for x in v: assert F(str(x)) in N,(s.name,'ex',i,x,N)
        s.seenE.add(i)
    def P(s,i,*v): # the numbers in answer i are exactly these
        N=nums(re.sub(r'\([a-c]\)','',s.pr[i-1][1]));assert N==[F(str(x)) for x in v],(s.name,'pr',i,v,N);s.seenP.add(i)
    def S(s,i,t): assert t in s.pr[i-1][1],(s.name,i,t,s.pr[i-1][1]);s.seenP.add(i)
    def W(s,*v):
        N=nums(s.w[3])
        for x in v: assert F(str(x)) in N,(s.name,'world',x,N)
    def end(s):
        assert s.seenE==set(range(1,len(s.ex)+1)),(s.name,'examples left',set(range(1,len(s.ex)+1))-s.seenE)
        assert s.seenP==set(range(1,len(s.pr)+1)),(s.name,'practice left',set(range(1,len(s.pr)+1))-s.seenP)
        print(s.name,'ok:',len(s.ex),'examples,',len(s.pr),'practice,',s.n,'printed equalities')
p7=F(22,7);p3=F('3.14')
def hm(a,b): # minutes from a to b, next day if needed
    f=lambda t:int(t[:-3])*60+int(t[-2:]);return (f(b)-f(a))%1440
def clk(a,m): t=(int(a[:-3])*60+int(a[-2:])+m)%1440;return f'{t//60:02d}:{t%60:02d}'
def root(x): x=F(x);r=F(isqrt(x.numerator),isqrt(x.denominator));assert r*r==x;return r
def shoe(p): return abs(sum(F(a[0])*b[1]-F(b[0])*a[1] for a,b in zip(p,p[1:]+p[:1])))/2
