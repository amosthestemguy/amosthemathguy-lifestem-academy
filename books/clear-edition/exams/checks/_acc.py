# Shared by accuplacer_*.py. Q(stem, right, [wrong, wrong, wrong], value, reason, lesson)
# value: a number or sympy expression worked out by code; the right choice must equal it and no wrong choice may.
#        or a function: given the text of one choice, returns True only for a right one; or a list of 4 True/False worked out by code.
import re as _re,sympy as sp
from sympy import *
from sympy.parsing.sympy_parser import parse_expr,standard_transformations,implicit_multiplication_application
R=Rational;x,y,n,t,k,a,b,m,r,w,h,s,p,c,d,z,g=symbols('x y n t k a b m r w h s p c d z g')
def grp(s,i):
    if s[i]!='{':return s[i],i+1
    dd=0
    for j in range(i,len(s)):
        dd+=(s[j]=='{')-(s[j]=='}')
        if dd==0:return s[i+1:j],j+1
def P(q):
    u=q.replace('{,}','').replace('\\$','').replace('\\%','').replace('$','').replace('\\,','').replace('\\;','').replace('\\ ','').replace('\\left','').replace('\\right','').replace('\\dfrac','\\frac').replace('\\cdot','*').replace('\\times','*').replace('\\pi','(pi)').replace('\\degree','').replace('^\\circ','')
    u=_re.sub(r'(?<=\d),(?=\d{3})','',u)
    u=_re.sub(r' ?\\text\{[^}]*\}','',u);u=_re.sub(r'(?<=[\d}]) +(?:square|cubic)?\s*(?:cm|m|km|ft|in|mi|kg|g|L|mL|miles|hours|hour|minutes|days|people|students|cups|feet|inches|units|dollars|per|pounds|boxes|pages|liters|meters|tiles|bags|weeks|sq|mph|yards|years|ounces|cents|pieces|servings|jars|gallons|buses|shelves|seconds|rows|tickets)\b.*$','',u)
    mixed=_re.fullmatch(r'\s*(-?)(\d+)\\frac\{(\d+)\}\{(\d+)\}\s*',u) or _re.fullmatch(r'\s*(-?)(\d+)\\frac(\d)(\d)\s*',u)
    if mixed:
        v=int(mixed[2])+R(int(mixed[3]),int(mixed[4]));return -v if mixed[1] else v
    if _re.search(r'[A-Za-z]{3,} [a-z]| or | and |[<>]|\\[gl]e',u):return None
    if '=' in u:u=u.split('=')[-1]
    while '\\frac' in u:
        i=u.index('\\frac');A,j=grp(u,i+5);B,j=grp(u,j);u=u[:i]+f'(({A})/({B}))'+u[j:]
    while '\\sqrt' in u:
        i=u.index('\\sqrt');j=i+5;o='2'
        if u[j]=='[':e=u.index(']',j);o=u[j+1:e];j=e+1
        A,j=grp(u,j);u=u[:i]+f'(({A})**(1/({o})))'+u[j:]
    u=_re.sub(r'\\(sin|cos|tan|ln|log)',r'\1 ',u)
    u=u.replace('^','**').replace('{','(').replace('}',')')
    try:return parse_expr(u.strip(),transformations=standard_transformations+(implicit_multiplication_application,),local_dict={'x':x,'y':y,'n':n,'t':t,'k':k,'a':a,'b':b,'m':m,'r':r,'w':w,'h':h,'s':s,'p':p,'c':c,'d':d,'pi':pi,'z':z,'g':g})
    except Exception as e:return None
def same(u,v):
    if u is None or isinstance(u,tuple) and not isinstance(v,(tuple,Tuple)):return False
    if isinstance(v,(tuple,Tuple)) or isinstance(u,(tuple,Tuple)):
        return isinstance(u,(tuple,Tuple)) and len(u)==len(v) and all(same(i,j) for i,j in zip(u,v))
    u=nsimplify(u,rational=True) if sympify(u).is_Float else sympify(u);v=nsimplify(v,rational=True) if sympify(v).is_Float else sympify(v)
    d=simplify(u-v)
    if d==0:return True
    f=sorted(d.free_symbols,key=str);return all(abs(N(d.subs({q:1.37+.61*i+.23*jj for jj,q in enumerate(f)})))<1e-9 for i in range(4))
def check(D,name):
    bad=0
    for i,(q,o,w,v,*rest) in enumerate(D,1):
        C=[o]+w;assert len(set(C))==4,(name,i,'repeat')
        if isinstance(v,list):res=v
        elif callable(v) and not isinstance(v,Basic):res=[bool(v(z_)) for z_ in C]
        else:
            if P(o) is None:print(name,i,'cannot read',o);bad+=1;continue
            res=[same(P(z_),v) for z_ in C]
        if [bool(z_) for z_ in res]!=[True,False,False,False]:print('WRONG',name,i,q[:70],C,v,res);bad+=1
    return bad
