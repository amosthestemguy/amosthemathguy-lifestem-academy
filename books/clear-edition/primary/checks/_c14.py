# Helper for chapters 1 to 4: T(topic) reads the built topic; E(n,...) / P(n,...) / W(...) assert that the values computed
# in the check file are the ones printed in example n / the answer of practice problem n / the world problem's solution.
import re,os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','topics')
def _args(s,i):
    o=[]
    while 1:
        while i<len(s) and s[i] in ' \n\t':i+=1
        if i>=len(s) or s[i]!='{':return o,i
        d=0;j=i
        while 1:
            if s[j]=='\\':j+=2;continue
            d+=(s[j]=='{')-(s[j]=='}');j+=1
            if d==0:break
        o.append(s[i+1:j-1]);i=j
def _n(x):
    x=re.sub(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}',' ',x,flags=re.S)
    x=x.replace('\\rlap{,}','').replace('{,}',',').replace('\\underline','').replace('\\naira','');x=re.sub(r'(?<=\d),(?=\d{3}(?!\d))','',x);return re.sub(r'[ ~]+',' ',x.replace('\n',' '))
class T:
    def __init__(s,t):
        x=open(f'{D}/{t}.tex').read();g=lambda c:[_args(x,m.end())[0] for m in re.finditer(r'\\(?:%s)(?=\{)'%c,x)]
        s.ex=g('exfig|ex');s.pr=g('pr');s.w=g('world')[0];s.name=t;s.eu=set();s.pu=set();s.wu=0
    def _in(s,v,hay,where):
        h=_n(hay);v=v if isinstance(v,(tuple,list)) else (v,)
        for a in v:
            a=_n(str(a));ok=re.search(r'(?<![\d.])'+re.escape(a)+r'(?![\d])',h) if a[:1].isdigit() else a in h
            assert ok,f'{s.name} {where}: {a!r} not printed in {h[:300]!r}'
    def E(s,n,*v):
        s.eu.add(n)
        for a in v:s._in(a,' '.join(s.ex[n-1][:2]),f'example {n}')
    def P(s,n,*v):
        s.pu.add(n)
        for a in v:s._in(a,s.pr[n-1][1],f'practice {n}')
    def W(s,*v):
        s.wu=1
        for a in v:s._in(a,s.w[3],'world')
    def done(s):
        a=set(range(1,len(s.ex)+1))-s.eu;b=set(range(1,len(s.pr)+1))-s.pu
        assert not a and not b and s.wu,f'{s.name}: not checked: examples {a}, practice {b}, world {s.wu}'
