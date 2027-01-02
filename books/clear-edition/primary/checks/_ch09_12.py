# Reads a topic: the numbers printed in every example, world box and answer are compared with numbers computed in the check file.
import re,os
from fractions import Fraction as F
H=os.path.dirname(os.path.abspath(__file__))
def args(s,i,n):
    o=[]
    while len(o)<n:
        while s[i] in ' \n\t':i+=1
        d=0;j=i
        while 1:
            if s[j]=='\\':j+=2;continue
            d+=(s[j]=='{')-(s[j]=='}')
            if d==0:break
            j+=1
        o.append(s[i+1:j]);i=j+1
    return o
def nums(s):
    s=s.replace('{,}','').replace('\\naira','').replace('\\,','');s=re.sub(r'\\d?frac\{(\d+)\}\{(\d+)\}',r' \1/\2 ',s)
    return [F(x) for x in re.findall(r'(?<![\w)}.])-\d+(?:\.\d+)?(?:/\d+)?|\d+(?:\.\d+)?(?:/\d+)?',s)]
class T:
    def __init__(t,n):
        s=open(f'{H}/../topics/{n}.tex').read();t.n=n
        t.e=[args(s,m.end()-1,2) for m in re.finditer(r'\\ex(?:fig)?\{',s)];t.p=[args(s,m.end()-1,2) for m in re.finditer(r'\\pr\{',s)]
        m=re.search(r'\\world\{',s);t.w=args(s,m.end()-1,4);t.E=set();t.P=set()
    def ex(t,k,*v):
        a=nums(t.e[k-1][1]);t.E.add(k)
        for x in v:
            if isinstance(x,str):assert x in t.e[k-1][1],(t.n,'ex',k,x,t.e[k-1])
            else:assert F(str(x)) in a,(t.n,'ex',k,x,t.e[k-1])
    def pr(t,k,*v):# the answer must hold exactly these numbers, in this order; strings must appear in it
        s=t.p[k-1][1];t.P.add(k);w=[F(str(x)) for x in v if not isinstance(x,str)]
        assert nums(s)==w or any(isinstance(x,str) for x in v) and not w,(t.n,'pr',k,v,s)
        for x in v:
            if isinstance(x,str):assert x in s,(t.n,'pr',k,x,s)
    def world(t,*v):
        for x in v:assert (x in t.w[3] if isinstance(x,str) else F(str(x)) in nums(t.w[3])),(t.n,'world',x,t.w[3])
        t.W=1
    def done(t):
        a=set(range(1,len(t.e)+1))-t.E;b=set(range(1,len(t.p)+1))-t.P;assert not a and not b and hasattr(t,'W'),(t.n,'not checked',a,b)
        print(t.n,'ok',len(t.e),'examples',len(t.p),'practice')
def alg(t):# checks for letters: E(k,value,printed) for examples, R for practice; both must be equal as expressions
    from sympy import symbols,expand
    D={c:symbols(c) for c in 'abcdghklmnpqrstuvwxy'}
    def P(z):
        z=re.sub(r'\\times','*',z);z=re.sub(r'\\d?frac\{([^{}]+)\}\{([^{}]+)\}',r'((\1)/(\2))',z).replace('^','**');z=re.sub(r'(?<=[\w)])(?=[a-z(])','*',z)
        return eval(z,{'__builtins__':{}},D)
    def E(k,v,z):
        assert z in t.e[k-1][1] and expand(P(z)-v)==0,(t.n,'ex',k,z,v);t.E.add(k)
    def R(k,v,z):
        assert z in t.p[k-1][1] and expand(P(z)-v)==0,(t.n,'pr',k,z,v,t.p[k-1]);t.P.add(k)
    return D,E,R
