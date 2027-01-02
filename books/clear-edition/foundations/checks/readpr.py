# helper for the checks of chapters 2 to 6: reads the printed \pr answers and compares them with computed values
import re,os
from fractions import Fraction as F
H=os.path.dirname(os.path.abspath(__file__))
def _arg(s,i):
    while s[i]!='{': i+=1
    d=0
    for j in range(i,len(s)):
        d+=(s[j]=='{')-(s[j]=='}')
        if d==0: return s[i+1:j],j+1
def prs(path):
    s=open(os.path.join(H,'..',path+'.tex')).read(); r=[]
    for m in re.finditer(r'\\pr\{',s):
        q,j=_arg(s,m.start()+3); a,_=_arg(s,j); r.append((q,a))
    return r
def nums(a):
    a=a.replace('{,}',',')
    r=[]
    for m in re.finditer(r'(-?)(\d*)\\[dt]?frac\{(\d+)\}\{(\d+)\}|(-?\d[\d,]*(?:\.\d+)?)',a):
        if m[3]: r.append((-1 if m[1] else 1)*(int(m[2] or 0)+F(int(m[3]),int(m[4]))))
        else: r.append(F(m[5].rstrip(',').replace(',','')))
    return r
def check(path,want):
    p=prs(path); assert len(p)==len(want),(path,len(p),len(want))
    for i,((q,a),w) in enumerate(zip(p,want),1):
        if isinstance(w,str): assert w in a,(path,i,a,w)
        else:
            w=[w] if not isinstance(w,(tuple,list)) else list(w)
            assert nums(a)==[F(str(x)) for x in w],(path,i,a,w)
    print(path,len(p),'answers ok')
