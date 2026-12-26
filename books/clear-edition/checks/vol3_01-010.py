# Solves every example and practice inequality from the .tex file itself, then compares with the printed interval answer. Also checks the test values.
from sympy import *
import re,pathlib
x=symbols('x',real=True)
def tex(s):
    s=re.sub(r'\\left|\\right|\\,|\\!|\\;','',s); s=re.sub(r'\\[dt]?frac(\d)([\dx])',r'((\1)/(\2))',s)
    while re.search(r'\\[dt]?frac\{',s): s=re.sub(r'\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}',r'((\1)/(\2))',s,count=1)
    s=re.sub(r'\^(\d)',r'**\1',s); s=re.sub(r'(\d)(?=[x(])',r'\1*',s); s=re.sub(r'\*\*(\d)\*(?=\()',r'**\1*',s); s=re.sub(r'(?<=[x)])(?=\()',r'*',s); return re.sub(r'(?<=\))(?=x)','*',s)
def solve_(p):
    for t,op in ((r'\geq',Ge),(r'\leq',Le),('>',Gt),('<',Lt)):
        if t in p: l,r=p.split(t); return solveset(op(sympify(tex(l),{'x':x}),sympify(tex(r),{'x':x})),x,S.Reals)
def ans(a):
    U=EmptySet
    for l,p,q,r in re.findall(r'([\[(])((?:[^,()\[\]]|\(\([^)]*\)/\(\d\)\))+),((?:[^,()\[\]]|\(\([^)]*\)/\(\d\)\))+)([\])])',tex(a)):
        c=lambda s:oo if s=='\\infty' else -oo if s=='-\\infty' else sympify(s)
        U=U|Interval(c(p),c(q),l=='(',r==')')
    return U
t=pathlib.Path(__file__).resolve().parent.parent.joinpath('vol3',pathlib.Path(__file__).stem[5:]+'.tex').read_text(); n=m=0
for p,b in re.findall(r'\\exfig\{Solve \$(.*?)\$\.\}\{(.*?)\}\{\n',t,re.S):
    want=solve_(p); rows=b.strip().split('\\\\\n'); assert want==ans(rows[-1].split('&')[0]) and want!=EmptySet,(p,want,rows[-1]); n+=1
for p,a in re.findall(r'Solve: \$(.*?)\$\}\{\$(.*?)\$\}',t): assert solve_(p)==ans(a),(p,solve_(p),a); m+=1
assert (n,m)==(11,13)
R=Rational; e=lambda f,*c:[f.subs(x,k) for k in c]
assert e((x**2-4)/(x+1),-3,R(-3,2),0,3)==[R(-5,2),R(7,2),-4,R(5,4)] and e(x/(x**2-x-6),-3,-1,1,4)==[R(-1,2),R(1,4),R(-1,6),R(2,3)] and e((x+5)/(x-4),-6,5)==[R(1,10),10]
assert e((5-2*x)/(x-1),0,2,3)==[-5,1,R(-1,2)] and e((5-x)/(x-2),0,3,6)==[R(-5,2),2,R(-1,4)] and e((5-x)/((x-1)*(x+3)),-4,0,2,6)==[R(9,5),R(-5,3),R(3,5),R(-1,45)]
assert {-3}==set(solve(x+3)) and {1}==set(solve(x-1))  # practice 1 and 2
# added examples
s_=lambda c:solveset(c,x,S.Reals); o=Interval.open
assert s_((x-2)/(x+5)<=0)==Interval.Lopen(-5,2) and s_((x+2)/x**2>0)==Union(o(-2,0),o(0,oo)) and s_(6/x<3)==Union(o(-oo,0),o(2,oo)) and e((6-3*x)/x,-1,1,3)==[-9,3,-1]
