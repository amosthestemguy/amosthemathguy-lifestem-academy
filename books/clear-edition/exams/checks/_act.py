# helpers for the act_*.py checks: read a printed answer as a number and compare
import re
from fractions import Fraction as F
from math import comb,perm,factorial,gcd,lcm
from statistics import mean,median,pstdev
from sympy import *
from sympy.parsing.sympy_parser import parse_expr,standard_transformations,implicit_multiplication_application
from math import comb,gcd,lcm
import re
x,y,z,t,n,k,a,b,c,r,h,w,m,p=symbols('x y z t n k a b c r h w m p',real=True)
i=I;ceil=ceiling
N=[0]
def num(s):
    q=re.match(r'(\d[\d.,{}]*) [A-Za-z/]+(\$.*\$)?\.?$',s)
    if q:s=q[1]
    s=s.split('. ')[0] if '. ' in s else s
    s=re.sub(r'\\text\{[^}]*\}|\\?;|\\,|\\ |\^\\circ|\\degree|\\left|\\right|\\!','',s)
    pc='\\%' in s;s=s.replace('\\%','').replace('\\$','').replace('$','').replace('{,}','').replace('\\cdot','*').replace('\\times','*').replace('\\pi','pi')
    s=re.sub(r'(?<=\d),(?=\d\d\d)','',s)
    for _ in range(4):
        s=re.sub(r'\\d?frac\{([^{}]*)\}\{([^{}]*)\}',r'((\1)/(\2))',s);s=re.sub(r'\\d?frac(\d)(\d)',r'(\1/\2)',s);s=re.sub(r'\\sqrt\{([^{}]*)\}',r'(sqrt(\1))',s);s=re.sub(r'\\sqrt(\d)',r'(sqrt(\1))',s)
        s=re.sub(r'\^\{([^{}]*)\}',r'**(\1)',s)
    s=s.replace('^','**').replace('\\','')
    if re.match(r'\s*[-(]*[\d.(]',s) and re.search(r'[A-Za-z]{2,}',re.sub('sqrt|pi','',s)):s=re.split(r'\s+(?=[A-Za-z])',s.strip())[0]
    if re.search(r'[A-Za-z]{2,}',re.sub('sqrt|pi','',s)) or '=' in s or '<' in s or '>' in s:return None
    try:return parse_expr(s,transformations=standard_transformations+(implicit_multiplication_application,),local_dict=dict(x=x,y=y,z=z,t=t,n=n,k=k,a=a,b=b,c=c,r=r,h=h,w=w,m=m,p=p,i=I))
    except Exception:return None
def same(u,v,tol=0):
    try:
        d=simplify(nsimplify(sympify(u))-nsimplify(sympify(v)))
        if d==0:return True
        return abs(float(d))<=max(tol,1e-9)
    except Exception:return False
def dec(s):
    m=re.search(r'\d*\.(\d+)',s);return .5000001*10**(-len(m[1])) if m else 0
def T(ans,f,wrong=[]):
    A=num(ans) if ans else None;v=f(A);N[0]+=1
    if v is True or v is False or v is S.true or v is S.false or type(v).__name__=='bool_':assert bool(v),(ans,A,'is False');return
    assert A is not None,('cannot read',ans,v)
    assert same(A,v,dec(ans)),(ans,A,v)
    for q in wrong:
        B=num(q);assert B is None or not same(B,v,0),('two right choices',ans,q)
