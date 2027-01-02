"""Shared by checks/vol2_04-*.py. Reads the .tex file, takes the equations out of each PROBLEM, solves them,
and compares with the printed solution, the printed answer and the printed picture."""
import re,os,itertools
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr,standard_transformations as st,implicit_multiplication_application as im
x,y=sp.symbols('x y'); R=sp.Rational
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','vol2')
def args(s,i,n):
    out=[]
    for _ in range(n):
        while s[i] in ' \n%': i+=1
        assert s[i]=='{',s[i-20:i+20]; d=0; j=i
        while True:
            if s[j] in '{}' and s[j-1]!='\\':
                d+=1 if s[j]=='{' else -1
                if d==0: break
            j+=1
        out.append(s[i+1:j]); i=j+1
    return out
def load(name):
    """-> examples [(problem, steps, picture or '')], practice [(problem, answer)], both 1-based (index 0 is None)"""
    s=open(os.path.join(ROOT,name+'.tex')).read(); ex=[None]; pr=[None]
    for m in re.finditer(r'\\(exfig|ex|pr)(?=\{)',s):
        k=m[1]; a=args(s,m.end(),{'exfig':3,'ex':2,'pr':2}[k])
        (pr if k=='pr' else ex).append(tuple(a) if k!='ex' else (a[0],a[1],''))
    return ex,pr
def plain(t):
    t=re.sub(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}','',t,flags=re.S)
    t=re.sub(r'\\\\\[\d+pt\]',r'\\\\',t).replace(r'\left','').replace(r'\right','').replace('{,}','')
    t=re.sub(r'\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}',r'((\1)/(\2))',t); t=re.sub(r'\\[dt]?frac(\d)(\d)',r'((\1)/(\2))',t)
    return t
def E(s): return parse_expr(s,local_dict=dict(x=x,y=y),transformations=st+(im,))
def rels(t):
    """every linear relation in x, y written in $...$ (chains such as 0<=x<=3 give two)"""
    t=plain(t).replace(r'\begin{cases}','').replace(r'\end{cases}',''); out=[]
    for seg in re.findall(r'\$(.*?)\$',t,flags=re.S):
        seg=seg.replace(r'\;',' ').replace(r'\geq','>=').replace(r'\leq','<=').replace(r'\ge','>=').replace(r'\le','<=')
        seg=re.sub(r'\(\s*-?[\w()/]+\s*,\s*-?[\w()/]+\s*\)','',seg)
        for p in re.split(r'\\\\|,',seg):
            q=re.split(r'(<=|>=|<|>|=)',p)
            if len(q)<3 or not re.search('[xy]',p) or re.search('[PCbckm]',p): continue
            for i in range(0,len(q)-2,2): out.append((E(q[i])-E(q[i+2]),q[i+1]))
    return out
def pts(t):
    return [(E(a),E(b)) for a,b in re.findall(r'\((-?[\d]+|-?\(\(-?\d+\)/\(\d+\)\)),\s*(-?[\d]+|-?\(\(-?\d+\)/\(\d+\)\))\)',plain(t))]
def ok(r,p):
    v=r[0].subs({x:p[0],y:p[1]}); return {'=':v==0,'<':v<0,'>':v>0,'<=':v<=0,'>=':v>=0}[r[1]]
def solve(rs): # two linear equations -> point, 'no solution', 'infinitely many'
    s=sp.linsolve([r[0] for r in rs],[x,y])
    if s==sp.EmptySet: return 'no solution'
    s=next(iter(s)); return 'infinitely many' if any(v.free_symbols for v in s) else tuple(s)
def corners(rs):
    c=set()
    for a,b in itertools.combinations(rs,2):
        s=sp.linsolve([a[0],b[0]],[x,y])
        if s!=sp.EmptySet:
            p=tuple(next(iter(s)))
            if not any(v.free_symbols for v in p) and all(ok((r[0],r[1].replace('<=','<').replace('>=','>')+'='),p) for r in rs): c.add(p)
    return c
def figure(pic):
    """-> lines [(p,q,dashed)], shaded overlap polygon or None"""
    P=lambda s:[(float(a),float(b)) for a,b in re.findall(r'\((-?[\d.]+),(-?[\d.]+)\)',s)]
    L=[(*P(c),'dashed' in o) for o,c in re.findall(r'\\addplot\[([^\]]*very thick[^\]]*)\] coordinates\{([^}]*)\}',pic)]
    f=re.findall(r'\\fill\[navy,opacity=\.28\] (.*?)--cycle',pic); return L,(P(f[0]) if f else None)
def picture(rs,pic,marks=()):
    """each boundary is drawn, dashed exactly for < and >; the shaded polygon is inside every half-plane and touches what it should"""
    L,F=figure(pic); assert len(L)==len(rs),(len(L),rs)
    left=list(L)
    for e,op in rs:
        g=sp.lambdify((x,y),e); n=abs(e.coeff(x))+abs(e.coeff(y))
        m=[l for l in left if abs(g(*l[0]))<.01*n and abs(g(*l[1]))<.01*n and (op=='=' or l[2]==(op in'<>'))]; assert m,(e,op,L); left.remove(m[0])
    if any(op!='=' for _,op in rs):
        c=corner_box(rs,pic)
        if F is None: assert len(c)<3,'region missing'
        else:
            for p in F:
                for e,op in rs:
                    v=float(e.subs({x:p[0],y:p[1]})); assert (v<=.01 if op[0]=='<' else v>=-.01),(p,e,op)
            assert len(c)==len(F) and all(min(abs(a-p[0])+abs(b-p[1]) for p in F)<.01 for a,b in c),(c,F)
    for a,b in re.findall(r'mark=\*.*?coordinates\{\((-?[\d.]+),(-?[\d.]+)\)\}',pic): 
        lab=re.search(r'coordinates\{\(%s,%s\)\} node\[.*?\]\{\$\((.*?),(.*?)\)\$\}'%(re.escape(a),re.escape(b)),pic); assert lab and (lab[1],lab[2])==(a,b)
def corner_box(rs,pic):
    g=lambda k:R(re.search(k+r'=(-?\d+)',pic)[1])
    return corners([r for r in rs if r[1]!='=']+[(x-g('xmin'),'>='),(x-g('xmax'),'<='),(y-g('ymin'),'>='),(y-g('ymax'),'<=')])
def value(rs,obj,mode): # best value of obj and the corners where it happens
    f={p:obj.subs({x:p[0],y:p[1]}) for p in corners(rs)}; b=(max if mode=='max' else min)(f.values()); return b,{p for p in f if f[p]==b}
