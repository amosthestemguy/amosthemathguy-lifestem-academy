"""A second, separate check: read the printed problem and the printed answer back into sympy and test one against the other."""
import sys,re,random,collections
sys.path.insert(0,'themes')
from fresh import G
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr,standard_transformations,implicit_multiplication_application,convert_xor
x,y,t=sp.symbols('x y t',real=True);i_=sp.I
def grp(s,k):
    d=0;j=k
    while 1:
        d+=(s[j]=='{')-(s[j]=='}');j+=1
        if d==0:return s[k+1:j-1],j
def conv(s):
    s=s.replace(r'\left','').replace(r'\right','').replace(r'\dfrac',r'\frac').replace(r'\tfrac',r'\frac').replace(r'\cdot','*').replace(r'\times','*').replace(r'\div','/').replace('{,}','').replace(r'\displaystyle','').replace(r'\,','').replace('\\ ','')
    s=re.sub(r'\|([^|]*)\|',r'(Abs(\1))',s)
    while r'\frac{' in s:
        k=s.rindex(r'\frac{');a,j=grp(s,k+5);b,j=grp(s,j);
        s=s[:k]+f'((({a})/({b})))'+s[j:]
    while r'\sqrt' in s:
        k=s.rindex(r'\sqrt');j=k+5;n='2'
        if s[j]=='[':e=s.index(']',j);n=s[j+1:e];j=e+1
        a,j=grp(s,j);s=s[:k]+f'(({a})**(Rational(1,{n})))'+s[j:]
    s=re.sub(r'\\log_\{(\d+)\}\s*\(([^()]*)\)',r'(log(\2)/log(\1))',s);s=re.sub(r'\\log_\{(\d+)\}\s*x',r'(log(x)/log(\1))',s)
    s=re.sub(r'\^\{([^{}]*)\}',r'^(\1)',s);s=re.sub(r'\\ln\s*(\d+)',r'log(\1)',s);s=re.sub(r'\\ln\s*x',r'log(x)',s)
    s=re.sub(r'\\(sin|cos)\s*(\d*x)',r'\1(\2)',s);s=s.replace(r'\ln','log').replace(r'\sin','sin').replace(r'\cos','cos').replace(r'\pi','pi').replace(r'\infty','oo')
    s=s.replace('{','(').replace('}',')');s=re.sub(r'\be\^',' E^',s);s=re.sub(r'(?<=[\dx)])e\^','*E^',s)
    s=re.sub(r'(?<=[\w)])(?=(sin|cos|log|Abs)\()',lambda m:'*',s) if 0 else re.sub(r'([\dx)])(sin|cos|log|Abs)\(',r'\1*\2(',s)
    s=re.sub(r'(?<![a-z])x\(',r'x*(',s);s=re.sub(r'xy',r'x*y',s)
    if '\\' in s:raise ValueError(s)
    return parse_expr(s,transformations=standard_transformations+(implicit_multiplication_application,convert_xor),local_dict=dict(x=x,y=y,t=t,i=sp.I,C=sp.Integer(0),Rational=sp.Rational))
M=lambda s:re.findall(r'\$([^$]*)\$',s)
def zero(e):
    e=sp.sympify(e)
    if e.free_symbols: 
        for v in (sp.Rational(7,10),sp.Rational(23,10),sp.Rational(31,10)):
            w=complex(e.subs({x:v,y:v+1,t:v}).evalf())
            if abs(w)>1e-6*max(1,1):return False
        return True
    return abs(complex(e.evalf()))<1e-6
def check(q,a):
    m=M(q);am=M(a)
    if q.startswith('Solve') and 'system' not in q and len(m)==1 and '=' in m[0] and 'dy' not in m[0]and not re.search(r'[<>]|\\[lg]e',m[0]) and 'x' in m[0] and 'circ' not in m[0]:
        l,r=map(conv,m[0].split('='));vs=[]
        for w in am:
            w=w.split('=')[1]
            vs+=[conv(w.replace(r'\pm','')),conv('-'+w.replace(r'\pm',''))] if r'\pm' in w else [conv(w)]
        tol=.06 if 'decimal' in q else 1e-6
        return all(abs(complex((l-r).subs(x,v).evalf()))<(tol*max(1,abs(complex(sp.diff(l-r,x).subs(x,v).evalf()))) ) for v in vs)
    if q.startswith('Solve') and re.search(r'[<>]|\\[lg]e',m[0]) and len(m)==1 and 'circ' not in m[0]:
        def tru(s,v):
            p=re.split(r'(<|>|\\le(?![a-z])|\\ge(?![a-z]))',s);u=[conv(k).subs(x,v) for k in p[::2]];return all({'<':u[i]<u[i+1],'>':u[i]>u[i+1],r'\le':u[i]<=u[i+1],r'\ge':u[i]>=u[i+1]}[p[2*i+1]] for i in range(len(u)-1))
        for k in range(-120,121):
            v=sp.Rational(k,4)
            try:e=tru(m[0],v)
            except Exception:continue
            if sp.zoo in sp.preorder_traversal(sp.S(0)):pass
            if bool(e)!=any(bool(tru(w,v)) for w in am):return False
        return True
    if 'system' in q and len(m)==2 and am:
        E=[[conv(u) for u in w.split('=')] for w in m];return all(zero((l-r).subs({x:conv(w.strip('()').split(',')[0]),y:conv(w.strip('()').split(',')[1])})) for w in am for l,r in E)
    if re.match(r'(Factor|Expand|Multiply|Simplify|Rational|Write as one fr|Divide:|Write in the form|Add|Subtract)',q) and len(m)==1 and len(am)==1:
        s=m[0];s=s if '=' not in s else None
        if s and '!' not in s and 'theta' not in s:return zero(conv(s)-conv(am[0]))
    if q.startswith('Differentiate') : return zero(sp.diff(conv(m[0].split('=')[1]),x)-conv(am[0].split('=')[1]))
    if q.startswith("Find $y''"): return zero(sp.diff(conv(m[1].split('=')[1]),x,2)-conv(am[0].split('=')[1]))
    k=re.match(r'\$\\displaystyle\\lim_\{x\\to\s*(-?\d+|\\infty)\}(.*)\$$',q)
    if k: return zero(sp.limit(conv(k[2]),x,sp.oo if 'inf' in k[1] else int(k[1]))-conv(a.strip('$')))
    k=re.match(r'\$\\displaystyle\s*\\int\s*(.*?)\\,dx\$$',q)
    if k and not k[1].startswith('_'):return zero(sp.diff(conv(a.strip('$')),x)-conv(k[1]))
    k=re.match(r'\$\\displaystyle\\int_\{(-?\d+)\}\^\{(-?\d+|\\infty)\}(.*)\\,dx\$$',q)
    if k:return zero(sp.integrate(conv(k[3]),(x,int(k[1]),sp.oo if 'inf' in k[2] else int(k[2])))-conv(a.strip('$')))
    if re.fullmatch(r'\$[^$x]*\$',q) and 'matrix' not in q and '_{' not in q and 'square' not in q:
        s=m[0];s=re.sub(r'(?<![\d}])(\d+)\\frac',r'(\1+0)+0*1\\frac',s) if 0 else s
        if not re.search(r'\d\\frac',s) and 'log' not in s:return zero(conv(s)-conv(a.strip('$')))
    return None
if __name__=='__main__':
    c=collections.Counter();done=set();F={}
    for k,f in G.items():
        if f not in F.values() or f.__name__=='<lambda>':F[k]=f
    for k,f in F.items():
        for i in range(14):
            q,a=f(random.Random(f'{k}{i}')) or (None,None)
            if not q or not a:continue
            try:w=check(q,a)
            except Exception as e:
                c['err']+=1
                if k not in done:done.add(k);print('??',k,q,'|',a,type(e).__name__,str(e)[:80])
                continue
            c[str(w)]+=1
            if w is False:print('BAD',k,q,'|',a)
            if w:c['makers:'+k]=1
    print({k:v for k,v in c.items() if 'mak' not in k},sum('mak' in k for k in c),'makers re-solved of',len(F))
