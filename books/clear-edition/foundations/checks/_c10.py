# Shared by checks/10-*.py: reads the printed .tex, turns the math into sympy (parser from ../../checks/_v2ch56.py)
# and tests every step and every answer against the printed problem.
import os,sys
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'..','..','checks'))
import _v2ch56 as V
from sympy import *
from _v2ch56 import mth,rows,eq,isfac,arg
import re
_L=V.L
def cl(s):
    s=re.sub(r'\\rule\[[^\]]*\]\{[^}]*\}\{[^}]*\}|\\cancel|\\left|\\right|\\displaystyle|\\checkmark|\\pi','',s) if r'\pi' not in s else s.replace(r'\pi','P')
    return re.sub(r'\\frac(\d)(\d)',r'\\frac{\1}{\2}',s.replace(r'\dfrac',r'\frac').replace('[','(').replace(']',')')).strip()
def L(s):
    a=cl(s).split(r'\div')
    return _L(a[0])/_L(a[1]) if len(a)==2 else _L(a[0])
def load(n,d='topics'):
    s=re.sub(r'\\rule\[[^\]]*\]\{[^}]*\}\{[^}]*\}','',open(os.path.join(H,'..',d,n+'.tex')).read()); s=re.sub(r'\\\\\[\d+pt\]',r'\\\\',s); ex=[];pr=[]
    for m in re.finditer(r'\\(exfig|ex|pr)\{',s):
        a,i=arg(s,m.end()-1); b,i=arg(s,i); (pr if m[1]=='pr' else ex).append((a,b))
    return ex,pr
def chain(q,b):
    "every row that begins with = is equal to the problem; other rows a=b must be true sums (word rows are left out)"
    p=L(mth(q)[0]); n=0
    for r in rows(b):
        if r.startswith('='):
            for part in r.split('=')[1:]: assert eq(p,L(part)),(q,part); n+=1
        elif r'\text' in r or r'\begin' in r: continue
        elif '=' in r and not re.search('a.cdot c',r):
            for w in r.split(','):
                v=[L(z) for z in w.split('=')]; assert all(eq(v[0],z) for z in v),(q,w)
    assert n,q
def exact(q,a,fac=False):
    m=mth(a)[0] if '$' in a else a
    assert eq(L(mth(q)[0]),L(m.split('=')[-1])),(q,a)
    if fac: assert isfac(cl(m)),(q,a)
def system(q):
    c=re.findall(r'\\begin\{cases\}(.*?)\\end\{cases\}',q)
    e=c[0].split(r'\\') if c else [m for m in mth(q) if '=' in m]
    return [Eq(*[L(z) for z in w.split('=')]) for w in e]
def rowseq(b):
    "equations printed in the left cells"
    o=[]
    for r in rows(b):
        for w in re.split(r',|\\quad|\\text\{[^}]*\}',re.sub(r'\\begin\{array\}.*\\end\{array\}','',r.replace('{,}',''))):
            if w.count('=')==1 and all(w.split('=')): o.append(w.strip())
    return o
def syscheck(q,b,sol,skip=()):
    "sol solves the printed pair, is the only solution, and makes every printed line true"
    s=system(q); x,y=symbols('x y'); S=solve(s,[x,y],dict=True)
    assert S==[dict(zip((x,y),map(Integer,sol)))],(q,S)
    for w in rowseq(b):
        l,r=w.split('='); assert simplify((L(l)-L(r)).subs(S[0]))==0,(q,w)
