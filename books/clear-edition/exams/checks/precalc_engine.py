# Engine for the Precalculus question bank. A question is a function that computes its own answer, called with several sets of numbers.
import re,sys,os,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pc import *
from precalc_mc import opts,letters,place
BANK=[]
def path(t):return ('vol'+t if t[0] in '23' else 'exams/precalculus/'+t[1:])+'.tex'
def q(topic,calc,*params,ty=0,book=''):      # calc: 'n' no calculator, 'c' calculator needed, '' either.  ty: may be a typed-number question
    def d(f):BANK.append(dict(f=f,id=f'{topic}#{sum(b["topic"]==path(topic) for b in BANK)}',topic=path(topic),calc=calc,params=[p if isinstance(p,tuple) else (p,) for p in params],ty=ty,book=book));return f
    return d
def tex(o):                                  # option -> LaTeX. '!' marks plain words, a string is math, sympy is printed
    if isinstance(o,str):return o[1:] if o[0]=='!' else f'${o}$'
    if isinstance(o,float):return f'${o:g}$'
    s=latex(sympify(o)).replace('- \\frac','-\\frac').replace('- ','-').replace(' + ','+').replace(' \\pi','\\pi');return f'${s}$'
def m(o):return tex(o)[1:-1]
def pl(c,v='x'):                             # coefficients -> polynomial
    n=len(c)-1;s=''
    for i,a in enumerate(c):
        a=sympify(a);e=n-i
        if a==0:continue
        t='' if abs(a)==1 and e else m(abs(a));s+=('-' if a<0 else '+' if s else '')+t+('' if e==0 else v if e==1 else f'{v}^{{{e}}}')
    return s or '0'
def ev(c,z):
    r=0
    for a in c:r=r*z+a
    return r
def df(p,q_):return rf'\dfrac{{{p}}}{{{q_}}}'
def fr(p,q_):return rf'\frac{{{p}}}{{{q_}}}'
def sg(a):return f'+{m(a)}' if a>=0 else m(a)          # signed number
def sh(a,v='x'):return v if a==0 else f'{v}{sg(-a)}'   # x-a
def G(plots,o=''):return rf'\newline\pgx[{o}]{{{plots}}}'
def P(f,o='',):return rf'\addplot[navy,thick,samples=121,{o}]{{{f}}};'
def same(p,q_):
    if isinstance(p,str) or isinstance(q_,str):return tex(p)==tex(q_)
    return simplify(sympify(p)-sympify(q_))==0
def make(b,k,five=False):                    # five=True: four wrong choices, for the CLEP book
    stem,right,wrong,why=b['f'](*b['params'][k]);w=[]
    for o in wrong:
        if not same(o,right) and not any(same(o,z) for z in w):w.append(o)
    assert len(w)>=3,(b['id'],b['params'][k],right,wrong)
    if 'dfrac' in stem.split('\\pgx')[0].split('\\ptab')[0]:stem+=r'\rule[-11pt]{0pt}{0pt}'
    if not five:return stem,right,w[:3],why
    from precalc_fifth import FIFTH
    for o in FIFTH.get(b['id'],lambda *a:[])(*b['params'][k])+w[3:]:
        if not same(o,right) and not any(same(o,z) for z in w[:3]):return stem,right,w[:3]+[o],why
    raise AssertionError(('no fifth choice',b['id'],b['params'][k]))
