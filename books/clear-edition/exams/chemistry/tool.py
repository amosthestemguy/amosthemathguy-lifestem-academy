#!/usr/bin/env python3
"""exams/chemistry/tool.py fix FILE...  In multiple choice the right answer is typed first and the answer begins with *.
This puts the choices in order (numbers) or mixes them, spreads the right letters evenly and writes the letter.
\\opts and \\optsl have four choices (AP), \\optsv and \\optlv have five (CLEP)."""
import re,sys,random,os,zlib
def grp(s,i):
    while s[i] in ' \n':i+=1
    assert s[i]=='{',s[max(0,i-60):i+40]
    d=0;j=i
    while 1:
        if s[j]=='\\':j+=2;continue
        d+=(s[j]=='{')-(s[j]=='}');j+=1
        if d==0:return s[i+1:j-1],j
def vis(t):
    t=re.sub(r'\\(?:d?frac)\{([^{}]*)\}\{([^{}]*)\}',r'\1/\2',t);t=re.sub(r'\\(?:text|un|ce|cf|cu|std|times|sqrt|rule\S*)\b','',t)
    return re.sub(r'\\[a-zA-Z]+|[{}$^_\\]','',t)
def num(t):
    t=re.sub(r'\\un\{[^}]*\}|\\,|\$|~|\\text\{[^}]*\}|\{,\}','',t).strip()
    m=re.fullmatch(r'([-+]?[\d.]+)(?:\\ten\{([-\d]+)\})?\s*(?:[a-zA-Z%\\ ().]*)',t)
    if m:
        try:return float(m[1])*10**int(m[2] or 0)
        except ValueError:return None
def fix(f):
    t=open(f).read();best=None
    for k in range(300 if re.search(r'\\opt[sl]v',t) else 1):       # five choices: try more than one mix, keep the most even
        out,cnt=mix(t,f,k);d=max(cnt.values())-min(cnt.values())
        if best is None or d<best[0]:best=(d,out,cnt)
        if d<=(1 if sum(cnt.values())%len(cnt) else 0):break
    open(f,'w').write(best[1]);return best[2]
def mix(s,f,seed):
    five=bool(re.search(r'\\opt[sl]v',s));AZ='ABCDE'[:4+five];s=re.sub(r'\\\\(\s*)\[(?![\d.]+(?:pt|em|ex)\])',r'\\\\\1{}[',s);R=random.Random(zlib.crc32(os.path.basename(f).encode())+seed);cnt=dict(zip(AZ,[0]*len(AZ)));out='';p=0
    for m in re.finditer(r'\\(pr|q)\s*(?=\{)',s):
        if m.start()<p:continue
        i=m.end();a=[]
        for _ in range(2 if m[1]=='pr' else 3):
            g,i=grp(s,i);a.append(g)
        k=re.search(r'\\opt(?:sl|sv|lv|s)\s*(?=\{)',a[-2])
        if not k:continue
        N=5 if 'v' in k[0][4:] else 4;assert N==len(AZ),(f,'four and five choices are mixed',a[-2])
        o=[];j=k.end()
        for _ in range(N):g,j=grp(a[-2],j);o.append(g.strip())
        ans=a[-1]
        if ans.startswith('*'):
            assert len(set(o))==N,(f,a[-2])
            n=[num(x) for x in o]
            if None not in n and len(set(n))==N:c=[sorted(range(N),key=lambda q:n[q]),sorted(range(N),key=lambda q:-n[q])]
            else:
                c=[]
                for L in range(N):
                    w=list(range(1,N));R.shuffle(w);w.insert(L,0);c.append(w)
            R.shuffle(c);w=min(c,key=lambda w:cnt[AZ[w.index(0)]]);let=AZ[w.index(0)];o=[o[q] for q in w]
            rest=ans[1:].strip();ans=let+(': '+rest if rest else '')
        else:let=ans[0];assert let in cnt,(f,ans)
        cnt[let]+=1
        long=max(len(vis(x)) for x in o)>(26 if m[1]=='pr' else 40)
        a[-2]=a[-2][:k.start()]+(('\\optlv' if long else '\\optsv') if N==5 else '\\optsl' if long else '\\opts')+''.join('{%s}'%x for x in o)+a[-2][j:];a[-1]=ans
        out+=s[p:m.start()]+'\\'+m[1]+''.join('{%s}'%x for x in a);p=i
    out+=s[p:];return out,cnt
if __name__=='__main__':
    for f in sys.argv[2:]:print(f,fix(f))
