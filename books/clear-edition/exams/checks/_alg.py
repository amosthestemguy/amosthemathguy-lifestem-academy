"""Shared tool for the College Algebra checks (exams/algebra, exams/books/clep-college-algebra/tests.tex).
Every problem is listed once with a value v computed from the problem itself.
  M(question, right, [wrong, wrong, wrong], v, why)   four-choice question (four wrong choices: a five-choice question, as on the CLEP exam)     P(question, answer, v)   open question
v is a sympy value, set, tuple or list (the printed answer is read back from LaTeX and compared, and the wrong choices must differ),
or True (an assertion worked out in Python), or 'hand' (an idea or picture answer, solved again by hand).
finish(FILE): checks the values and that the .tex holds exactly these problems.  `python3 exams/checks/NAME.py write` writes them into the .tex."""
import re,sys,os,random
from sympy import *
from sympy.parsing.sympy_parser import parse_expr,standard_transformations,implicit_multiplication_application,convert_xor,split_symbols
import re,sys,os,random   # again: sympy has names re and N
ROOT=os.path.dirname(os.path.abspath(__file__))+'/../../'
x,y,a,b,c,h,k,m,n,t,z,p,r=symbols('x y a b c h k m n t z p r')
LD=dict(x=x,y=y,a=a,b=b,c=c,h=h,k=k,m=m,n=n,t=t,z=z,p=p,r=r,i=I,e=E,pi=pi,sqrt=sqrt,root=root,Abs=Abs,ln=log,LG=lambda b,u:log(u,b),fac=factorial,Integer=Integer,Symbol=Symbol,Float=Float,Rational=Rational,Function=Function)
class No(Exception):pass
def grp(s,i):
    while s[i]==' ':i+=1
    if s[i]!='{':
        if s[i]=='\\':
            mm=re.match(r'\\[a-z]+',s[i:]);return mm[0],i+mm.end()
        return s[i],i+1
    d=0;j=i
    while 1:
        d+=(s[j]=='{')-(s[j]=='}');j+=1
        if d==0:return s[i+1:j-1],j
def tx(s):
    o='';i=0
    s=re.sub(r'\\[dt]frac','\\\\frac',s);s=re.sub(r'\\left|\\right|\\[,;! ]|\\displaystyle','',s).replace('{,}','').replace(r'\cdot','*').replace(r'\times','*').replace(r'\$','').replace(r'\%','').replace(r'\pi',' pi ')
    while i<len(s):
        if s.startswith(r'\frac',i):
            A,j=grp(s,i+5);B,j=grp(s,j);o+=f'(({tx(A)})/({tx(B)}))';i=j
        elif s.startswith(r'\sqrt',i):
            j=i+5;N='2'
            if s[j]=='[':q=s.index(']',j);N=s[j+1:q];j=q+1
            A,j=grp(s,j);o+=f'*root({tx(A)},{N})' if o and (o[-1].isalnum() or o[-1]==')') else f'root({tx(A)},{N})';i=j
        elif s.startswith(r'\log_',i):
            B,j=grp(s,i+5);rest=s[j:].strip()
            if rest[:1] not in '({':
                mm=re.match(r'\\frac|[0-9a-z^]+',rest)
                if mm[0]=='\\frac':A,q=grp(rest,5);C,q=grp(rest,q);A=f'\\frac{{{A}}}{{{C}}}'
                else:A=mm[0];q=mm.end()
            else:
                d=0;q=0
                while 1:
                    d+=(rest[q]in'({')-(rest[q]in')}');q+=1
                    if d==0:break
                A=rest[1:q-1]
            o+=f'LG({tx(B)},{tx(A)})';s=rest;i=q
        elif s.startswith(r'\ln',i):o+=' ln ';i+=3
        elif s[i]=='^':A,j=grp(s,i+1);o+=f'**({tx(A)})';i=j
        elif s[i] in '{}':o+=' ';i+=1
        elif s[i]=='|':
            q=s.index('|',i+1);o+=f'Abs({tx(s[i+1:q])})';i=q+1
        elif s[i]=='\\':raise No(s)
        else:o+=s[i];i+=1
    return o
def one(s):
    s=s.strip();s=re.sub(r'^(?:[a-zA-Z]|f\^\{-1\}\(x\)|\(?[fgh]\\?[a-z]* ?[fgh]?\)?\(x\)|\(x,y\)|\|z\|)\s*=(?!=)','',s).strip()
    if re.search(r'[<>=]|\\le|\\ge|\\ne|\\cup|\[(?!\d\])|infty',re.sub(r'\\left','',s)):raise No(s)
    if r'\pm' in s:return FiniteSet(one(s.replace(r'\pm','+',1).lstrip('+')),one(s.replace(r'\pm','-')))
    m=re.fullmatch(r'\((.*)\)',re.sub(r'\\left|\\right','',s))
    if m and ',' in m[1].replace('{,}','') and m[1].replace('{,}','').count(',')==1:return tuple(one(u) for u in m[1].replace('{,}','@').replace(',','#').replace('@','{,}').split('#'))
    T=standard_transformations+(split_symbols,implicit_multiplication_application,convert_xor)
    try:return parse_expr(tx(s),local_dict=LD,transformations=T)
    except No:raise
    except Exception as e:raise No(f'{s}: {tx(s)}: {e}')
def val(s):
    """Read a printed answer. '$3$ or $-2$' gives a set, '(1, 2)' a tuple."""
    if re.search(r'[a-zA-Z]',re.sub(r'\$[^$]*\$','',s).replace(' or ',' ').replace(' and ',' ')):raise No(s)
    ps=[u.strip().strip('$').strip() for u in re.split(r' or | and ',s)]
    v=[one(u.replace(',','{,}') if re.fullmatch(r'[\\$\d,.]+',u) else u) for u in ps]
    if len(v)==1:return v[0]
    f=[]
    for u in v:f+=list(u) if isinstance(u,FiniteSet) else [u]
    return FiniteSet(*f) if not any(isinstance(u,tuple) for u in f) else frozenset(f)
def same(u,v):
    if isinstance(v,(set,frozenset)) and not any(isinstance(q,tuple) for q in v):v=FiniteSet(*v)
    if isinstance(u,(frozenset,set)) or isinstance(v,(frozenset,set)):return isinstance(u,(set,frozenset)) and isinstance(v,(set,frozenset)) and len(u)==len(v) and all(any(same(q,w) for w in v) for q in u)
    if isinstance(u,FiniteSet) or isinstance(v,FiniteSet):return isinstance(u,FiniteSet) and isinstance(v,FiniteSet) and len(u)==len(v) and all(any(same(q,w) for w in v) for q in u)
    if isinstance(u,tuple) or isinstance(v,tuple):return isinstance(u,tuple) and isinstance(v,tuple) and len(u)==len(v) and all(same(q,w) for q,w in zip(u,v))
    d=sympify(u)-sympify(v)
    if d==0:return True
    if d.free_symbols:
        R=random.Random(5)
        for _ in range(4):
            q=d.subs({s:Rational(R.randint(20,90),R.randint(7,19)) for s in d.free_symbols})
            if abs(complex(N(q)))>1e-9:return False
        return True
    return abs(complex(N(d)))<1e-9
L=[];bad=0
def say(*q):
    global bad;bad+=1;print('PROBLEM',*q)
def chk(q,s,v,wrong=()):
    if isinstance(v,(bool,type(true),type(false))):
        if not v:say('false:',q)
    elif v=='hand':pass
    elif v=='hand, equal choices':return
    elif callable(v) and not isinstance(v,Basic):
        if not v(s):say('false:',q)
        for w in wrong:
            if v(w):say('a wrong choice is right:',q,w)
        return
    else:
        try:u=val(s)
        except No as e:return say('cannot read',q,'|',s,'|',e)
        if not same(u,v):return say('answer',s,'but computed',v,':',q)
    vs=[]
    for w in (s,)+tuple(wrong):
        try:vs.append(val(w))
        except No:vs.append(None)
    for i in range(len(vs)):
        for j in range(i):
            lhs=[re.match(r'\$?([a-z])=',q) for q in ((s,)+tuple(wrong))]
            if lhs[i] and lhs[j] and lhs[i][1]!=lhs[j][1]:continue
            if vs[i] is not None and vs[j] is not None and same(vs[i],vs[j]):say('two equal choices',q,i,j)
def M(q,right,wrong,v,why='',topic=''):
    assert len(wrong) in(3,4) and len(set([right]+wrong))==1+len(wrong),q
    chk(q,right,v,wrong);L.append((q,right,wrong,why,topic))
def P(q,ans,v,topic=''):chk(q,ans,v);L.append((q,ans,None,'',topic))
def T(topic,q,right,wrong,v,why=''):M(q,right,wrong,v,why,topic)
def lay(items,seed,cmd):
    R=random.Random(seed);W=[q[2] for q in items if q[2]];nm=len(W);lt=[];AZ='ABCDE'[:1+len(W[0])] if W else '';assert all(len(w)==len(W[0]) for w in W)
    while len(lt)<nm:
        b4=list(AZ);R.shuffle(b4)
        if lt and lt[-1]==b4[0]:continue
        lt+=b4
    o=[];g=0
    for q,s,w,why,tp in items:
        if w is None:an=s;Q=q
        else:
            l=lt[g];g+=1;w=w[:];R.shuffle(w);w.insert(AZ.index(l),s)
            Q=q+('\\rule[-11pt]{0pt}{0pt}' if 'dfrac' in q[-45:] or 'cases' in q[-60:] else '\\rule[-5pt]{0pt}{0pt}')+(' \\optsv' if len(AZ)==5 else ' \\opts')+''.join('{%s}'%u for u in w);an=l+(('. ' if cmd=='q' else ': ')+why if why else '')
        o.append(f'\\q{{{tp}}}{{{Q}}}{{{an}}}' if cmd=='q' else f'\\pr{{{Q}}}{{{an}}}')
    return o
def bars(s):
    """|-4| prints with a gap after the minus sign: write |{-}4| for an opening bar."""
    o=''
    for w in re.split(r'(\$|&|\\\\)',s):
        q=0;r=''
        for i,u in enumerate(w):
            r+=u
            if u=='|':
                q+=1
                if q%2 and w[i+1:i+2]=='-':r+='{-}'
            elif u=='-' and r.endswith('|{-}-'):r=r[:-1]
        o+=r
    return o
def finish(file,seed=1,cols=2):
    """Practice block of a topic file, or a whole Exam Practice file."""
    f=ROOT+file;o='\n'.join(lay(L,seed,'pr'));env='' if cols==2 else f'[{cols}]'
    gap='\\renewcommand{\\optgap}{\\hspace{.6em}}' if re.search('/(04|07|09|10)-99',file) else ''   # full pages: choices closer together
    blk=f'\\begin{{practice}}{env}{gap}\n{o}\n\\end{{practice}}'
    if file.endswith('-99.tex'):new='\\topic{}{Exam Practice}\n\n\\key{20 questions, 30 minutes, with your calculator. Do the ones you know first. The answers are at the back.}\n'+blk+'\n'
    else:
        s=open(f).read();new=re.sub(r'\\begin\{practice\}.*?\\end\{practice\}|%PRACTICE',lambda m:blk,s,flags=re.S)
    new=bars(new)
    if sys.argv[1:]==['write']:open(f,'w').write(new)
    elif open(f).read()!=new:say(file,'is not the same as this list')
    nm=[q for q in L if q[2]];print(file,len(L),'problems,',len(nm),'five-choice,' if nm and len(nm[0][2])==4 else 'four-choice,',bad,'problems found' if bad else 'mistakes: all right');sys.exit(bool(bad))
