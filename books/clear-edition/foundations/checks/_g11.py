# Helper for the chapter 11 checks. T(path) reads one file. ex(n,...) / world(...): each computed value must be printed there.
# ans([...]): every practice answer, in order. A number or list is compared with ALL numbers printed (units removed); a string must appear.
import re,os
from fractions import Fraction as F
from math import *
H=os.path.dirname(os.path.abspath(__file__))
def arg(s,i):
    while s[i]!='{': i+=1
    d=0
    for j in range(i,len(s)):
        d+=(s[j]=='{')-(s[j]=='}')
        if d==0: return s[i+1:j],j+1
def groups(s,cmd,n):
    r=[]
    for m in re.finditer(r'\\%s\{'%cmd,s):
        i=m.end()-1; g=[]
        for _ in range(n): a,i=arg(s,i); g.append(a)
        r.append((m.start(),g))
    return r
def nums(a):
    a=a.replace('{,}',',').replace('$^2$','').replace('$^3$','').replace('^2','').replace('^3','')
    a=re.sub(r'(?<=\d),(?=\d{3})','',a); r=[]
    for m in re.finditer(r'(-?)\\[dt]?frac(\d)(\d)|(-?)\\[dt]?frac\{?(\d+)\}?\{?(\d+)\}?|(-?\d+(?:\.\d+)?)',a):
        if m[2]: r.append(F(int(m[2]),int(m[3])))
        elif m[5]: r.append(F(int(m[5]),int(m[6])))
        else: r.append(F(m[7]))
    return r
def f(x): return F(str(round(x,6))) if isinstance(x,float) else F(x)
def has(txt,v,w):
    if isinstance(v,str): assert v in txt,(w,v)
    else: assert f(v) in nums(txt) or f(v) in [abs(n) for n in nums(txt)],(w,v,nums(txt))
class T:
    def __init__(s,path):
        s.path=path; t=open(os.path.join(H,'..',path+'.tex')).read()
        s.exs=[g for _,g in sorted(groups(t,'ex',2)+groups(t,'exfig',3)+groups(t,'exsteps',2),key=lambda z:z[0])]
        s.pr=[g for _,g in groups(t,'pr',2)]; s.w=groups(t,'world',4); s.seen=set()
    def ex(s,n,*v):
        s.seen.add(n)
        for x in v: has(' '.join(s.exs[n-1][1:2]),x,(s.path,'ex',n))
    def world(s,*v):
        for x in v: has(s.w[0][1][3],x,(s.path,'world'))
    def ans(s,want):
        assert len(want)==len(s.pr),(s.path,len(want),len(s.pr))
        for i,((q,a),w) in enumerate(zip(s.pr,want),1):
            if isinstance(w,str): assert w in a,(s.path,i,a,w)
            else:
                w=list(w) if isinstance(w,(list,tuple)) else [w]
                assert nums(a)==[f(x) for x in w],(s.path,i,a,[str(f(x)) for x in w])
        assert s.seen==set(range(1,len(s.exs)+1)),(s.path,'examples not checked',set(range(1,len(s.exs)+1))-s.seen)
        print(s.path,len(s.exs),'examples and',len(s.pr),'answers ok')
def kind(a): return 'acute' if a<90 else 'right' if a==90 else 'obtuse' if a<180 else 'reflex'
def solve(g,lo=-1000,hi=1000):          # whole-number or half-number root of g(x)=0
    r=[F(k,2) for k in range(2*lo,2*hi) if g(F(k,2))==0]; assert len(r)==1,r; return r[0]
def sss(a,b,c):                          # angles opposite a, b, c in degrees
    A=degrees(acos((b*b+c*c-a*a)/(2*b*c))); B=degrees(acos((a*a+c*c-b*b)/(2*a*c))); return A,B,180-A-B
