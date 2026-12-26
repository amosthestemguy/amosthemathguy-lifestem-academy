"""Shared tool for the Calculus checks (exams/calculus, and tests.tex of ap-calculus-ab, ap-calculus-bc, clep-calculus).
Every problem is listed once, with a value computed from the problem itself.
  P(question, answer[, v])                    open question
  M(question, right, [wrong x3][, v, why])    four-choice question; T(topic, ...) the same with a topic number for the tests
                                              (a fourth wrong choice is printed only in the CLEP book: five choices, lay(...,five=True))
  W(question, answer, v)                      written question in parts; v must be True (assertions) or 'hand'
answer/right: a sympy value (it is printed from the value, so it cannot disagree), F(value,'unit',decimals), or a string that is read back
from LaTeX and compared with v.  v: sympy value, set, tuple, AD(f) (= any antiderivative of f), True (worked out in Python), a function, or
'hand' (idea or picture answers, solved again by hand).  E(a,b,...): checks for the examples: every argument must be true.
finish('CC-TT') checks; `python3 exams/checks/calculus_CC-TT.py write` writes the practice into the .tex."""
import re,sys,os,random
from sympy import *
from sympy import integrate as Int
import mpmath as mp
import re,sys,os,random
ROOT=os.path.dirname(os.path.abspath(__file__))+'/../../'
x,y,a,b,c,h,k,m,n,t,u,r,s,w,p,C,V,A,P_,B,L_,S_=symbols('x y a b c h k m n t u r s w p C V A P B L S');th=symbols('theta')
e=E;oo_=oo;Q=Rational
D=diff
def E(*q):
    for i,v in enumerate(q):
        if not (v is True or v==True):say('example check',i+1,'of',len(q),'is false in line',sys._getframe(1).f_lineno)
def lim(f,at,d='+-',v=x):
    if d=='+-':
        if at in(oo,-oo):return limit(f,v,at)
        l,g=limit(f,v,at,'-'),limit(f,v,at,'+');return l if simplify(l-g)==0 else None
    return limit(f,v,at,d)
def NI(f,lo,hi,v=x):
    f=sympify(f)
    if len(f.free_symbols)==1:v=list(f.free_symbols)[0]
    g=lambdify(v,f,'mpmath');lo,hi=mp.mpf(N(lo,20)),mp.mpf(N(hi,20));return float(mp.quad(g,mp.linspace(lo,hi,9)))
def rt(f,g0,v=x):return float(nsolve(f,v,g0))
def near(a,b,d=3):return abs(float(a)-float(b))<=.5001*10**-d
def zero(z):
    z=sympify(z)
    if z==0 or simplify(z)==0:return True
    if z.free_symbols:return same(z,0)
    return abs(complex(N(z)))<1e-9
class F:                                            # number with a unit and a number of decimals
    def __init__(s,v,unit='',d=None):s.v,s.u,s.d=v,unit,d
    def __str__(s):
        if s.d is not None:
            q=f'{float(s.v):.{s.d}f}'
            if '.' in q and s.d>3:q=q.rstrip('0')
            i,_,f=q.partition('.');i=re.sub(r'(?<=\d)(?=(\d{3})+$)','{,}',i);q=i+('.'+f if f else '')
        else:q=lt(s.v)
        un=re.sub(r'\^(\d)',r'$^\1$',s.u)
        return f'${q}$'+(('' if un[0] in r'\%' else ' ')+un if un else '')
class AD:
    def __init__(s,f,v=x):s.f,s.x=f,v
def lt(v):
    if isinstance(v,(set,frozenset,FiniteSet)):return r'$ or $'.join(lt(q) for q in sorted(v,key=lambda q:float(N(q)) if not isinstance(q,tuple) else float(N(q[0]))))
    if isinstance(v,tuple):return '('+',\\ '.join(lt(q) for q in v)+')'
    if isinstance(v,float):v=nsimplify(v,rational=True) if v==round(v,4) else v
    v=sympify(v)
    if v.is_Rational and v.q>1 and set(factorint(v.q))<={2,5} and getattr(lt,'dec',False):return str(v.p/v.q)
    if v.is_Integer:return re.sub(r'(?<=\d)(?=(\d{3})+$)','{,}',str(v)) if abs(v)>9999 else str(v)
    q=latex(v,ln_notation=True,inv_trig_style='full',root_notation=True)
    q=re.sub(r'\\left\(([^()]*)\\right\)',r'(\1)',q).replace(r'\left(','(').replace(r'\right)',')').replace(r'{(x)}',' x').replace('{(','(').replace(')}',')') if q.count('\\left')<9 else q
    return q
AUTO=[]
def show(v):
    """what is printed"""
    if isinstance(v,F):return str(v)
    if not isinstance(v,str):o='$'+lt(v)+'$';AUTO.append(o);return o
    if '$' not in v and re.match(r'-?[\d.,]+ [a-z]',v) and not re.search(r'[+=^\\]| - ',v):q_,_,g_=v.partition(' ');return '$'+q_.replace(',','{,}')+'$ '+g_
    if '$' in v or '~' in v:return v
    if re.search(r'(?<![\\a-zA-Z{])(?:[a-zA-Z]{3,}|is|no|at|in|of|an|to|up|or|by|it|if|as)(?![a-zA-Z])',re.sub(r'\\(?:text|mathrm)\{[^}]*\}|dx|dy|dt|du','',v)):return v
    return '$'+v+'$'
class No(Exception):pass
FN={'sin':sin,'cos':cos,'tan':tan,'sec':sec,'csc':csc,'cot':cot,'arcsin':asin,'arccos':acos,'arctan':atan,'ln':log,'log':log,'exp':exp}
SY={q:Symbol(q) for q in 'xyabchkmntuvrswpCVABPLSRQTNDqzgjdf'}
def toks(q):
    q=re.sub(r'\\(?:left|right|big|Big|displaystyle|,|;|!| |quad|bigl|bigr)(?![a-z])','',q);q=re.sub(r'\\[dt]frac','\\\\frac',q).replace('{,}','').replace(r'\$','').replace(r'\%','')
    return re.findall(r'\\[a-zA-Z]+|\d+\.\d+|\.\d+|\d+|\S',q)
class Ps:
    def __init__(s,q):s.t=toks(q);s.i=0
    def pk(s):return s.t[s.i] if s.i<len(s.t) else None
    def nx(s):s.i+=1;return s.t[s.i-1]
    def ex(s,c):
        if s.pk()!=c:raise No(c)
        s.i+=1
    def expr(s,fn=False):
        v=s.term(fn)
        while s.pk() in('+','-'):o=s.nx();w_=s.term(fn);v=v+w_ if o=='+' else v-w_
        return v
    def term(s,fn=False):
        g=1
        while s.pk() in('+','-'):g*=-1 if s.nx()=='-' else 1
        v=s.fac(fn)
        while 1:
            q=s.pk()
            if q in(r'\cdot',r'\times','*'):s.nx();v=v*s.fac(fn)
            elif q=='/':s.nx();v=v/s.fac(fn)
            elif q is None or q in('+','-',')','}',']',',','=','<','>') or (fn and q[1:] in FN) or (q=='|' and s.bar):break
            elif q[0]=='\\' and q[1:] not in FN and q not in(r'\frac',r'\sqrt',r'\pi',r'\theta'):raise No(q)
            else:v=v*s.fac(fn)
        return g*v
    bar=0
    def grp(s):
        if s.pk()=='{':
            s.nx();b_=s.bar;s.bar=0;v=s.expr();s.bar=b_;s.ex('}');return v
        q=s.nx()
        if q[0].isdigit() and len(q)>1:s.i-=1;s.t[s.i]=q[1:];return Integer(q[0])
        s.i-=1;return s.atom()
    def fac(s,fn=False):
        v=s.atom(fn)
        while s.pk()=='^':s.nx();v=v**s.grp()
        if s.pk()=='!':s.nx();v=factorial(v)
        return v
    def atom(s,fn=False):
        if s.pk() is None:raise No('end')
        q=s.nx()
        if re.match(r'[\d.]',q):return Rational(q)
        if q in '([':
            b_=s.bar;s.bar=0;v=s.expr();s.bar=b_;s.ex(')' if q=='(' else ']');return v
        if q=='{':s.i-=1;return s.grp()
        if q=='|':s.bar+=1;v=s.expr();s.bar-=1;s.ex('|');return Abs(v)
        if q==r'\frac':A_=s.grp();return A_/s.grp()
        if q==r'\sqrt':
            d=2
            if s.pk()=='[':s.nx();d=s.expr();s.ex(']')
            return s.grp()**(Integer(1)/d)
        if q==r'\pi':return pi
        if q==r'\theta':return th
        if q==r'\infty':return oo
        if q=='e':return exp(1)
        if q[0]=='\\' and q[1:] in FN:
            f=FN[q[1:]];pw=1;bs=None
            if s.pk()=='_':s.nx();bs=s.grp()
            if s.pk()=='^':s.nx();pw=s.grp()
            if pw==-1:f={sin:asin,cos:acos,tan:atan}[f];pw=1
            if s.pk() in('(','|','{'):v=s.atom()
            else:v=s.term(True)
            v=f(v)/(log(bs) if bs else 1);return v**pw
        if q in SY:return SY[q]
        raise No(q)
def one(q):
    q=q.strip().rstrip('.')
    if re.search(r'<|>|\\le|\\ge|\\ne|\\int|\\sum|\\text|infty\)|,.*\]|\[.*,|\\pm|\\cup|\\ldots',q):raise No(q)
    m_=re.fullmatch(r'\((.*)\)',q)
    if m_ and re.sub(r'\{,\}','',m_[1]).count(',') in(1,2) and '=' not in q:return tuple(one(z_) for z_ in re.split(r'(?<!\{),(?!\})',m_[1]))
    q=q.split('=')[-1]
    z_=Ps(q);v=z_.expr()
    if z_.pk() is not None:raise No(q)
    return v
def val(q):
    q0=re.sub(r'\\displaystyle|\\tall|\\Tall','',q)
    if '~' in q0:q0=q0.split('~')[0]
    if '$' in q0:
        if re.search(r'[a-zA-Z]{2}',re.sub(r'\$[^$]*\$','',q0).replace(' or ',' ').replace(' and ',' ')) and not re.match(r'\s*\$[^$]*\$\s[a-z]',q0):raise No(q)
        ps=re.findall(r'\$([^$]*)\$',q0)
        if not re.search(r'\$ (?:or|and) \$|, \$',q0):ps=ps[:1]
    else:ps=[q0]
    v=[one(z_) for z_ in ps];return v[0] if len(v)==1 else frozenset(v)
def same(u_,v_,tol=1e-9):
    if isinstance(u_,(set,frozenset,FiniteSet)) or isinstance(v_,(set,frozenset,FiniteSet)):
        return isinstance(u_,(set,frozenset,FiniteSet)) and isinstance(v_,(set,frozenset,FiniteSet)) and len(u_)==len(v_) and all(any(same(q,z_,tol) for z_ in v_) for q in u_)
    if isinstance(u_,tuple) or isinstance(v_,tuple):return isinstance(u_,tuple) and isinstance(v_,tuple) and len(u_)==len(v_) and all(same(q,z_,tol) for q,z_ in zip(u_,v_))
    u_,v_=sympify(u_),sympify(v_)
    if u_ in(oo,-oo) or v_ in(oo,-oo):return u_==v_
    d=u_-v_
    if d==0:return True
    if d.free_symbols:
        R=random.Random(5);ok=0
        for _ in range(12):
            z_=d.subs({q:Rational(R.randint(15,95),R.choice([97,41,29])) for q in d.free_symbols})
            try:z_=complex(N(z_))
            except Exception:continue
            if z_!=z_ or abs(z_.imag)>1e-9:continue
            if abs(z_)>1e-8:return False
            ok+=1
            if ok>3:break
        if ok==0:raise No('no test point '+str(d))
        return True
    return abs(complex(N(d)))<=tol
L=[];bad=0
def say(*q):
    global bad;bad+=1;print('PROBLEM',*q)
def tolr(q):
    m_=[len(z_) for z_ in re.findall(r'\d\.(\d+)',q)];return .5001*10**-max(m_) if m_ else 1e-9
def chk(q,s_,v,wrong=()):
    if v is None:return say('no check for',q,'|',s_)
    if isinstance(v,(bool,type(true),type(false))):
        if not v:say('false:',q)
    elif isinstance(v,str):
        if v!='hand':say('v is a string',q)
    elif isinstance(v,AD):
        good=lambda z_:same(D(val(z_).subs(C,0).replace(Abs,lambda q_:q_),v.x),v.f)
        try:
            if not good(s_):say('derivative of',s_,'is not the integrand:',q)
            for z_ in wrong:
                if good(z_):say('a wrong choice is right',q,z_)
        except No as ee:say('cannot read',ee,q)
        return
    elif callable(v) and not isinstance(v,Basic):
        if not v(s_):say('false:',q)
        for z_ in wrong:
            if v(z_):say('a wrong choice is right:',q,z_)
        return
    else:
        try:u_=val(s_)
        except No as ee:return say('cannot read',q,'|',s_,'|',ee)
        try:
            if not same(u_,v,tolr(s_)):return say('answer',s_,'but computed',v if not isinstance(v,Basic) or v.free_symbols else (v,N(v)),':',q)
        except No as ee:return say('no test',ee,q)
    vs=[]
    for z_ in (s_,)+tuple(wrong):
        try:vs.append(None if '=' in z_ or re.search('[a-zA-Z]',re.sub(r'\$[^$]*\$','',z_)) else val(z_))
        except Exception:vs.append(None)
    for i in range(len(vs)):
        for j in range(i):
            try:
                if vs[i] is not None and vs[j] is not None and same(vs[i],vs[j]):say('two equal choices',q,i,j)
            except No:pass
def pv(a_,v):
    if isinstance(a_,F):return show(a_),(a_.v if v is None else v)
    if not isinstance(a_,str):return show(a_),(a_ if v is None else v)
    return show(a_),v
def mvt(q):                                            # put the strut next to the tall formula, not at the end
    m=re.search(r'\\[tT]all$',q)
    if not m:return q
    b=q[:m.start()]
    for g_ in re.finditer(r'\$[^$]*\$',b):
        if re.search(r'\\(dfrac|fr\b|fr\d|fr.|D?dydx|Dydx|Ddx|dint|displaystyle|lm)',g_[0]):return b[:g_.end()]+m[0]+'{}'+b[g_.end():]
    return q
def M(q,right,wrong,v=None,why='',topic='',grp=''):
    right,v=pv(right,v);wrong=[show(z_) for z_ in wrong];assert len(wrong) in(3,4),q
    if len(set(z_.replace('$','').replace('{,}',',') for z_ in [right]+wrong))<1+len(wrong):say('two choices printed the same',q,right,wrong)
    chk(q,right,v,wrong);L.append((mvt(q),right,wrong,why,topic))
def P(q,ans,v=None,topic=''):
    ans,v=pv(ans,v);chk(q,ans,v);L.append((mvt(q),ans,None,'',topic))
def T(topic,q,right,wrong,v=None,why=''):M(q,right,wrong,v,why,topic)
def W(q,ans,v,topic=''):
    if not (v is True or v=='hand' or v==True):say('written question',q[:60])
    L.append((mvt(q),ans,0,'',topic))
def top(z_):                                         # \frac at the outer level becomes \dfrac
    o='';d=0;i=0
    while i<len(z_):
        if z_[i]=='{':d+=1
        if z_[i]=='}':d-=1
        if z_.startswith(r'\frac',i) and d==0 and not o.endswith('^'):o+=r'\dfrac';i+=5;continue
        o+=z_[i];i+=1
    return o
def width(z_):
    z_=re.sub(r'\\begin\{tikz.*?\\end\{tikzpicture\}','',z_,flags=re.S);z_=re.sub(r'\\frac\{([^{}]*)\}\{([^{}]*)\}',lambda m_:max(m_[1],m_[2],key=len),z_);z_=re.sub(r'\\(?:sin|cos|tan|sec|csc|cot|ln)','www',z_);z_=re.sub(r'\\(?:arcsin|arctan)','wwwwww',z_)
    return len(re.sub(r'\\[a-zA-Z]+|[{}$^_\\]','',z_))
ONE=0
def alone(items):                                      # True for each question that needs a question before it: the review pages must not take it
    o=[];end=-1
    for i,q in enumerate(items):
        m_=re.search(r'Problems?\s*(\d+)\s*(?:to|and)\s*(\d+)',q[0])
        if m_:end=max(end,int(m_[2])-1)
        o.append(i<=end or bool(re.search(r'(last|previous|next) (problem|question)|[Qq]uestions? \d|[Pp]roblems? \d|table above|same',q[0])))
    return o
def lay(items,seed,cmd,cols=2,five=False):
    AZ='ABCDE' if five else 'ABCD';R=random.Random(seed);nm=sum(1 for q in items if q[2]);l_=[]
    while len(l_)<nm:
        b4=list(AZ);R.shuffle(b4)
        if l_ and l_[-1]==b4[0]:continue
        l_+=b4
    AL=alone(items);o=[];g=0;W_=38 if cols==2 else 92
    for q,s_,w_,why,tp in items:
        if not w_:an=s_;Q_=q
        else:
            z_=l_[g];g+=1;w_=w_[:len(AZ)-1];assert len(w_)==len(AZ)-1,q;nums=[]
            try:nums=[float(N(val(u_))) for u_ in [s_]+w_]
            except Exception:pass
            if any('ll of these' in u_ or 'one of these' in u_ or 'I and II' in u_ or 'I only' in u_ for u_ in [s_]+w_):raise SystemExit('fix order: '+q)
            R.shuffle(w_);w_.insert(AZ.index(z_),s_);mw=max(map(width,w_))
            Q_=q+(' \\optl' if mw>W_ or (mw>19 and re.search('[a-z]{3}',re.sub(r'\$[^$]*\$','',w_[0]))) else ' \\opts')+('v' if five else '')+''.join('{%s}'%top(u_) for u_ in w_);an=z_+('. '+why if why else '')
        Q_=Q_.replace(r'\par ',r'\\ ')
        if cmd=='pr' and (AL[len(o)] or ' \\optl' in Q_):Q_=r'\nofigure '+Q_
        o.append(f'\\q{{{tp}}}{{{Q_}}}{{{an}}}' if cmd=='q' else f'\\pr{{{Q_}}}{{{an}}}')
    return o
def put(file,new):
    f=ROOT+file
    if sys.argv[1:]==['write']:open(f,'w').write(new)
    elif not os.path.exists(f) or open(f).read()!=new:say(file,'is not the same as this list')
def finish(name,seed=None):
    seed=seed or int(name.replace('-','')[:4]);f=f'exams/calculus/{name}.tex';o='\n'.join(lay(L,seed,'pr'))
    z_=open(ROOT+f).read();blk='\\begin{practice}\n'+o+'\n\\end{practice}'
    put(f,re.sub(r'\\begin\{practice\}.*?\\end\{practice\}|%PRACTICE',lambda m_:blk,z_,flags=re.S))
    nq=len(re.findall(r'\\ex(?:fig)?\{',z_));nm=sum(1 for q in L if q[2])
    print(name,nq,'examples,',len(L),'problems,',nm,'four-choice,',f'{bad} PROBLEMS' if bad else 'all right');sys.exit(bool(bad))
# series: does it converge? abs: does the series of absolute values converge?
n_=Symbol('n',integer=True,positive=True)
def con(f,a=1):
    f=sympify(f);s=[z for z in f.free_symbols if z.name=='n'];f=f.subs(s[0],n_) if s else f
    return bool(Sum(f,(n_,a,oo)).is_convergent())
def su(f,a=1):
    f=sympify(f);s=[z for z in f.free_symbols if z.name=='n'];return simplify(Sum(f.subs(s[0],n_),(n_,a,oo)).doit())
