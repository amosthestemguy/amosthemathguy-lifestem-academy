# reads a topic file, so that every computed value is compared with what is printed
import re,sys
from fractions import Fraction as F
from math import pi,sqrt,hypot,isclose
def args(s,i,n):
    o=[]
    while len(o)<n:
        while i<len(s) and s[i] in ' \n\t%': i+=1
        if i>=len(s) or s[i]!='{': break
        d=0; j=i
        while 1:
            if s[j]=='\\': j+=2; continue
            d+=(s[j]=='{')-(s[j]=='}')
            if d==0: break
            j+=1
        o.append(s[i+1:j]); i=j+1
    return o
def nums(t):
    t=t.replace('{,}',''); t=re.sub(r'(?<=\d),(?=\d{3}(?!\d))','',t); t=t.replace('\\naira',' ').replace('{}','')
    X=r'\\[dt]?frac(?:\{(\d+)\}|(\d))(?:\{(\d+)\}|(\d))'
    fr=[F(int(a or b),int(c or d)) for a,b,c,d in re.findall(X,t)]
    mix=[int(w)+F(int(a or b),int(c or d)) for w,a,b,c,d in re.findall(r'(\d+)'+X,t)]
    u=re.sub(X,' ',t)
    return [float(x) for x in re.findall(r'(?<![\d.])\d+(?:\.\d+)?',u)], fr+mix
class T:
    def __init__(s,n):
        s.n=n; t=open(sys.path[0]+f'/../topics/{n}.tex').read(); s.t=t
        s.ex=[args(t,m.end(),3 if m[1] else 2) for m in re.finditer(r'\\ex(fig)?(?=\{)',t)]
        s.pr=[args(t,m.end(),2) for m in re.finditer(r'\\pr(?=\{)',t)]; s.w=[args(t,m.end(),4) for m in re.finditer(r'\\world(?=\{)',t)]
        s.e=set(); s.p=set(); s.wd=0
        assert len(s.w)==1 and 10<=len(s.ex)<=14 and 12<=len(s.pr)<=16,(len(s.w),len(s.ex),len(s.pr))
        assert sum(len(a)==3 for a in s.ex)>=6,'pictures'; assert sum('\\pp{' in a[0] for a in s.pr)>=2,'practice pictures'
        b=re.findall(r'\b(?:easy|simple|simply|just)\b',t,re.I); assert not b,b
        assert not re.search(r'metre|litre|centre\b|colour|trapezium(?! )',re.sub(r'\\words\{.*|%.*','',t)),'spelling'
    def has(s,txt,vals,w):
        N,Q=nums(txt)
        for v in vals:
            if isinstance(v,str): assert v in txt,(w,v,txt)
            elif isinstance(v,F) and v.denominator>1 and any(q==v for q in Q): pass
            else: assert any(isclose(float(v),x,abs_tol=1e-9) for x in N),(w,v,txt)
    def E(s,n,*v): s.has(s.ex[n-1][1],v,f'example {n}'); s.e.add(n)
    def P(s,n,*v): s.has(s.pr[n-1][1],v,f'practice {n}'); s.p.add(n)
    def W(s,*v): s.has(s.w[0][3],v,'world'); s.wd=1
    def done(s):
        assert s.wd and s.e==set(range(1,len(s.ex)+1)) and s.p==set(range(1,len(s.pr)+1)),(s.n,'not checked',set(range(1,len(s.ex)+1))-s.e,set(range(1,len(s.pr)+1))-s.p)
        print(s.n,'ok',len(s.ex),'examples',len(s.pr),'practice')
