# Reads the topic file itself and re-solves it with sympy: every "Solve $...$" problem, every step line, every "Check:" line.
import os
from sympy import *
import re
HERE=os.path.dirname(os.path.abspath(__file__))
def brace(s,i):
    d=0
    for j in range(i,len(s)):
        if s[j]=='\\' and s[j+1] in '{}': continue
        d+=(s[j]=='{')-(s[j]=='}')
        if d==0: return s[i+1:j],j+1
def args(s,i,n):
    out=[]
    for _ in range(n):
        while s[i] in ' \n': i+=1
        a,i=brace(s,i); out.append(a)
    return out
def items(name):
    t=re.sub(r' ?\\rule\[-11pt\]\{0pt\}\{31pt\}','',open(f'{HERE}/../vol2/{name}.tex').read())   # layout struts only
    ex=[args(t,m.end(),2) for m in re.finditer(r'\\ex(?:fig)?(?=\{)',t)]
    pr=[args(t,m.end(),2) for m in re.finditer(r'\\pr(?=\{)',t)]
    assert 8<=len(pr)<=16,(name,len(pr))
    return ex,pr
def expr(s):
    s=re.sub(r'\\rule\[-11pt\]\{0pt\}\{31pt\}','',s)
    s=re.sub(r'\\(left|right|bigl|bigr|Bigl|Bigr|displaystyle|quad|qquad|enspace|tfrac(?=x))|\\[;,:! ]|\$|\{,\}|[ ~&]','',s)
    while (m:=re.search(r'\\[dt]?frac(?=\{)',s)):
        a,j=brace(s,m.end()); b,j=brace(s,j); s=s[:m.start()]+f'(({a})/({b}))'+s[j:]
    s=re.sub(r'\|([^|]+)\|',r'Abs(\1)',s)
    s=s.replace(r'\times','*').replace(r'\div','/').replace(r'\cdot','*').replace(r'\pi','pi').replace(r'\ell','l').replace('^','**').replace('{','(').replace('}',')').replace('[','(').replace(']',')')
    s=re.sub(r'([A-Za-z])_\((\w)\)',r'\1_\2',s)
    tk=re.findall(r'Abs|pi|[A-Za-z]_\w|[A-Za-z]|\d+\.?\d*|\*\*|[-+*/()]',s)
    assert ''.join(tk)==s,('cannot read',s)
    o='';p=''
    env={'Abs':Abs,'pi':pi}
    for k in tk:
        if p and (p==')' or re.match(r'[\w]',p) and p!='Abs') and (k=='(' or re.match(r'\w',k)): o+='*'
        if re.match(r'\d',k): o+=f'Rational("{k}")'
        else:
            o+=k
            if k not in('Abs','pi') and re.match(r'[A-Za-z]',k): env[k]=Symbol(k,real=True)
        p=k
    return eval(o,{'Rational':Rational},env)
def var_of(s): return Symbol(re.search(r'(?<![A-Za-z\\])[a-z](?![A-Za-z])',re.sub(r'\\[a-z]+','',s))[0],real=True)
def eqs(s):
    p=[expr(q) for q in s.split('=')]; return [Eq(a,b) for a,b in zip(p,p[1:])]
def sols(s,v):
    r=set()
    for part in re.split(r'\\text\{ *or *\}|\\pm',s) if '\\pm' not in s else [s.replace('\\pm',''),s.replace('\\pm','-')]:
        E=eqs(part); E=[e for e in E if e!=True] or E   # x = -20/30 = -2/3
        for e in E:
            if e==True: r|={'all'}
            elif e==False: pass
            else:
                u=solveset(e.lhs-e.rhs,v,S.Reals); r|= {'all'} if u==S.Reals else set(map(nsimplify,u))
    return r
def answer(a,v):
    if 'no solution' in a: return set()
    if 'all real' in a: return {'all'}
    return sols(a.replace('$ or $',r'\text{ or }').replace('$',''),v)
def solve_topic(name,skip=()):
    ex,pr=items(name); n=0
    for k,(p,s) in enumerate(ex,1):
        m=re.match(r'Solve \$(.*?)\$',p)
        if not m or ('ex',k) in skip: continue
        v=var_of(m[1]) ; T=sols(m[1],v); last=None
        for row in re.split(r'\\\\(?:\[\d+pt\])?',s):
            L=re.split(r'(?<!\\)&',row)[0].strip()
            for c in re.findall(r'Check: \$(.*?)\$',row):   # side notes too
                for e in eqs(c): assert e==True,(name,k,c)
            if L.startswith(r'\text{LCD}'): continue
            if L.startswith(r'\text{Check'):
                for part in L.split('}',1)[1].split(r'\text{ and }'): 
                    for e in eqs(part): assert e==True,(name,k,L)
            elif '=' in L and 'text{(' not in L:
                if r'\text{all' in L or r'\text{no' in L: continue
                assert sols(L,v)==T,(name,k,L,T); last=L
            elif 'text' in L: assert answer(L,v)==T,(name,k,L); last=L
        assert last,(name,k); n+=1
    for k,(p,a) in enumerate(pr,1):
        m=re.match(r'Solve \$(.*?)\$',p)
        if not m or ('pr',k) in skip: continue
        v=var_of(m[1])
        assert sols(m[1],v)==answer(a,v),(name,'pr',k,p,a); n+=1
    print(name,'examples',len(ex),'practice',len(pr),'solved from the file',n); return ex,pr
def formula_topic(ex,pr,name):
    # "Solve $F$ for $v$": every step must be equivalent to F
    n=0
    def one(p):
        m=re.match(r'Solve \$(.*?)\$ for \$(.*?)\$',p)
        if not m: return None
        v=expr(m[2]); r=solve(eqs(m[1])[0],v,dict=True); assert len(r)==1; return v,r[0][v]
    for p,s in ex:
        o=one(p)
        if not o: continue
        for row in s.split(r'\\'):
            L=re.split(r'(?<!\\)&',row)[0].strip()
            if '=' in L and '\\text' not in L:
                for e in eqs(L):
                    e=e.subs(o[0],o[1]); assert e==True or simplify(e.lhs-e.rhs)==0,(name,p,L)
        assert L.replace(' ','').startswith(re.match(r'.*for \$(.*?)\$',p)[1]+'='),L; n+=1
    for p,a in pr:
        o=one(p)
        if not o: continue
        for e in eqs(a.split(';')[0].replace('$','')): assert simplify(e.lhs-o[0])==0 or simplify(e.lhs-o[1])==0; assert simplify(e.rhs-o[1])==0,(name,p,a)
        n+=1
    print(name,'examples',len(ex),'practice',len(pr),'formulas solved from the file',n)

X,Y=Symbol('x',real=True),Symbol('y',real=True)
def left(s): return [re.split(r'(?<!\\)&',r)[0].strip() for r in re.split(r'\\\\(?:\[\d+pt\])?',s) if r.strip()]
def norm(e):   # a line as a tuple (a,b,c) for ax+by+c=0, scaled
    if isinstance(e,str): e=eqs(e.replace('$','').replace('.',''))[0]
    p=Poly(expand(e.lhs-e.rhs),X,Y); a,b,c=p.coeff_monomial(X),p.coeff_monomial(Y),p.coeff_monomial(1)
    assert p.total_degree()==1; k=a if a!=0 else b; return (a/k,b/k,c/k)
def thru(p,q=None,m=None):   # line from two points, or a point and a slope
    p=[Rational(str(v)) for v in p]
    if q is not None: a,b=Rational(str(q[1]))-p[1],p[0]-Rational(str(q[0]))
    else: a,b=nsimplify(m),-1
    a,b,c=a,b,-(a*p[0]+b*p[1]); k=a if a!=0 else b; return (a/k,b/k,c/k)
def slope(e): a,b,c=norm(e); return zoo if b==0 else -a/b
def pts(s): return [tuple(Rational(v.replace(' ','')) for v in m) for m in re.findall(r'\((-?[\d.]+),\s*(-?[\d.]+)\)',s)]
def line_steps(s):   # every step that is an equation in x and y must be the same line; returns that line
    L=[l for l in left(s) if '=' in l and re.search(r'(?<![a-z\\])x',l) and 'y' in l and 'text' not in l and '_' not in l and 'mx' not in l and '(x,y)' not in l]
    N=[norm(l) for l in L]; assert N and all(n==N[-1] for n in N),(L,N); return N[-1]
