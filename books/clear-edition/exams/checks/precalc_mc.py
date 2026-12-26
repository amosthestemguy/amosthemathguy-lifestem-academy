#!/usr/bin/env python3
# python3 exams/checks/precalc_mc.py FILES : turns lines "@question ;; right ;; wrong ;; wrong ;; wrong ;; reason" into \pr{...\opts...}{letter}. Letters are spread evenly.
import re,sys,random
def vis(s):
    s=re.sub(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}','X'*60,s,flags=re.S);s=re.sub(r'\\d?frac\{([^{}]*)\}\{([^{}]*)\}',lambda m:max(m[1],m[2],key=len),s)
    s=re.sub(r'\\(sin|cos|tan|cot|sec|csc|log|ln|lim)','XXX',s);s=re.sub(r'\\(theta|pi|infty|le|ge|to)\b','X',s);s=re.sub(r'\\[a-zA-Z]+|[{}$^_\\]','',s);return len(s)
def opts(o,width=40):
    v=[vis(x) for x in o]
    return ('\\optl' if max(v)>width or (sum(v)>1.55*width and max(v)>.42*width) else '\\opts')+('v' if len(o)==5 else '')+''.join('{%s}'%x for x in o)
def letters(n,seed,AZ='ABCD'):
    r=random.Random(seed);L=[]
    while len(L)<n:
        b=list(AZ);r.shuffle(b)
        if L and b[0]==L[-1]:b.append(b.pop(0))
        L+=b
    return L[:n]
def place(right,wrong,let,r):
    w=list(wrong);r.shuffle(w);i='ABCDE'.index(let);return w[:i]+[right]+w[i:]
if __name__=='__main__':
    for f in sys.argv[1:]:
        s=open(f).read();L=re.findall(r'(?m)^@(.*)$',s);A=letters(len(L),f);r=random.Random(f+'x');k=0
        def one(m):
            global k
            p=[x.strip() for x in m[1].split(';;')];assert len(p) in(5,6),(f,m[1][:60]);assert len(set(p[1:5]))==4,(f,m[1])
            t=place(p[1],p[2:5],A[k],r);a=A[k]+(f'. {p[5]}' if len(p)==6 and p[5] else '');k+=1
            return '\\pr{%s %s}{%s}'%(p[0],opts(t),a)
        if L:open(f,'w').write(re.sub(r'(?m)^@(.*)$',one,s))
