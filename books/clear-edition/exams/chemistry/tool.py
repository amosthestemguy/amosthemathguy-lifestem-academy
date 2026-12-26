#!/usr/bin/env python3
"""exams/chemistry/tool.py fix FILE...  In multiple choice the right answer is typed first and the answer begins with *.
This puts the choices in order (numbers) or mixes them, spreads the right letters evenly and writes the letter."""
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
    s=open(f).read();s=re.sub(r'\\\\(\s*)\[(?![\d.]+(?:pt|em|ex)\])',r'\\\\\1{}[',s);R=random.Random(zlib.crc32(os.path.basename(f).encode()));cnt=dict(zip('ABCD',[0]*4));out='';p=0
    for m in re.finditer(r'\\(pr|q)\s*(?=\{)',s):
        if m.start()<p:continue
        i=m.end();a=[]
        for _ in range(2 if m[1]=='pr' else 3):
            g,i=grp(s,i);a.append(g)
        k=re.search(r'\\opts(l?)\s*(?=\{)',a[-2])
        if not k:continue
        o=[];j=k.end()
        for _ in range(4):g,j=grp(a[-2],j);o.append(g.strip())
        ans=a[-1]
        if ans.startswith('*'):
            assert len(set(o))==4,(f,a[-2])
            n=[num(x) for x in o]
            if None not in n and len(set(n))==4:c=[sorted(range(4),key=lambda q:n[q]),sorted(range(4),key=lambda q:-n[q])]
            else:
                c=[]
                for L in range(4):
                    w=[1,2,3];R.shuffle(w);w.insert(L,0);c.append(w)
            R.shuffle(c);w=min(c,key=lambda w:cnt['ABCD'[w.index(0)]]);let='ABCD'[w.index(0)];o=[o[q] for q in w]
            rest=ans[1:].strip();ans=let+(': '+rest if rest else '')
        else:let=ans[0];assert let in cnt,(f,ans)
        cnt[let]+=1
        long=max(len(vis(x)) for x in o)>(26 if m[1]=='pr' else 40)
        a[-2]=a[-2][:k.start()]+('\\optsl' if long else '\\opts')+''.join('{%s}'%x for x in o)+a[-2][j:];a[-1]=ans
        out+=s[p:m.start()]+'\\'+m[1]+''.join('{%s}'%x for x in a);p=i
    out+=s[p:];open(f,'w').write(out);return cnt
if __name__=='__main__':
    for f in sys.argv[2:]:print(f,fix(f))
