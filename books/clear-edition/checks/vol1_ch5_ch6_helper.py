# Reads a topic file and compares its printed answers with values COMPUTED in the check file.
import re,os
from fractions import Fraction as Fr
from decimal import Decimal as D, ROUND_HALF_UP
from math import isqrt,gcd
def F(x): return Fr(str(x))
def rnd(x,p):                       # round half up, p = '0.01' ...
    x=Fr(x); q=D(x.numerator)/D(x.denominator); return Fr(D(q).quantize(D(p),ROUND_HALF_UP))
def sq(x):                          # exact square root of a rational, or an error
    x=Fr(x); r=Fr(isqrt(x.numerator),isqrt(x.denominator)); assert r*r==x,x; return r
def rat(*a):                        # simplest whole-number ratio
    a=[Fr(v) for v in a]; m=1
    for v in a: m=m*v.denominator//gcd(m,v.denominator)
    a=[int(v*m) for v in a]; g=gcd(*a); return ':'.join(str(v//g) for v in a)
def groups(t,i,n):
    out=[]
    for _ in range(n):
        while t[i]!='{': i+=1
        d=0;j=i
        while True:
            if t[j]=='\\': j+=2; continue
            d+=(t[j]=='{')-(t[j]=='}')
            if d==0: break
            j+=1
        out.append(t[i+1:j]); i=j+1
    return out
def load(topic):
    t=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','vol1',topic+'.tex')).read()
    ex=[];pr=[]
    for m in re.finditer(r'\\(exfig|ex|pr)\{',t):
        g=groups(t,m.start(),2); (pr if m[1]=='pr' else ex).append(g)
    return ex,pr
def nums(s):
    s=s.replace('{,}','').replace('\\,',' ').replace('\\phantom','').replace(r'\%','%')
    s=re.sub(r'(?<=\d),(?=\d{3}\b)','',s); out=set()
    for m in re.finditer(r'(-?)(\d*)\s*\\d?frac\{(\d+)\}\{(\d+)\}',s):
        out.add((-1 if m[1] else 1)*(int(m[2] or 0)+Fr(int(m[3]),int(m[4]))))
    s=re.sub(r'\\d?frac\{\d+\}\{\d+\}',' ',s)
    for m in re.finditer(r'-?\d*\.?\d+',s): out.add(Fr(m[0]))
    return out
def ok(v,s):
    if isinstance(v,(tuple,list)): return all(ok(x,s) for x in v)
    if isinstance(v,str): return v in s.replace('{,}',',')
    return Fr(v) in nums(s)
def check(topic,E,P):
    ex,pr=load(topic); assert (len(ex),len(pr))==(len(E),len(P)),(topic,len(ex),len(E),len(pr),len(P))
    for kind,got,want in(('example',ex,E),('practice',pr,P)):
        for i,((q,a),v) in enumerate(zip(got,want),1):
            left=a if kind=='practice' else ' '.join(r.split(' & ')[0] for r in re.split(r'\\\\(?=\n)',a))
            assert ok(v,left),(topic,kind,i,q,v,left)
    print(topic,'ok:',len(E),'examples,',len(P),'practice')
