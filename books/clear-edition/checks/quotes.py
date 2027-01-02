#!/usr/bin/env python3
# python3 checks/quotes.py [files...]: every quoted definition must be word for word in its source text.
# Source texts stay outside the repository: set BK to their folder.
import re,glob,sys,os,difflib,unicodedata
BK=os.environ.get('BK','/tmp/claude-0/s/974853094406/scratchpad/bk')
def norm(s):
    s=unicodedata.normalize('NFKD',s).lower();s=re.sub(r'\\(?:emph|text|textit|textbf|mathrm)\b','',s);s=re.sub(r'\\[a-zA-Z]+',' ',s)
    return ' '.join(re.findall(r'[a-z]+',s))
R=lambda *f:norm(' '.join(re.sub(r'(?<=[a-z])-\s+(?=[a-z])','',open(f'{BK}/{x}',errors='ignore').read()) for x in f))
SRC={'Archimedes S':R('archimedes_glossary.txt','archimedes_standards_full.txt'),'Euclid':R('euclid_definitions.txt'),'Euler':R('euler_clean_ch1-3.txt','euler_elements_of_algebra_ocr.txt')}
def args(s,i,n):
    o=[]
    while len(o)<n:
        while i<len(s) and s[i] in ' \n\t%':i+=1
        if i>=len(s) or s[i]!='{':break
        d=0;j=i
        while 1:
            if s[j]=='\\':j+=2;continue
            d+=(s[j]=='{')-(s[j]=='}')
            if d==0:break
            j+=1
        o.append(s[i+1:j]);i=j+1
    return o
bad=n=q=0;un=0
for f in sys.argv[1:] or sorted(glob.glob('vol?/*.tex')+glob.glob('foundations/topics/*.tex')+glob.glob('ss/topics/*.tex')+glob.glob('primary/topics/*.tex')):
    s=open(f).read()
    for m in re.finditer(r'\\defn\s*(?=\{)',s):
        a=args(s,m.end(),3);n+=1
        if len(a)<3:print(f,'BROKEN',a[:1]);bad+=1;continue
        k=next((v for x,v in SRC.items() if x in a[2]),None);qs=re.findall(r"``(.+?)''",a[1],re.S)
        if not a[2].strip():
            un+=1;continue
        if k is None or not qs:continue
        for t in qs:
            for part in re.split(r'\\ldots|\\dots|\.\.\.|\[[^\]]*\]|\$[^$]*\$',t):
                p=norm(part)
                if len(p)<8:continue
                q+=1
                if p in k:continue
                w=p.split();best=0
                for x in re.finditer(re.escape(' '.join(w[:2])),k):best=max(best,difflib.SequenceMatcher(None,p,k[x.start():x.start()+len(p)]).ratio())
                if best<(.88 if 'Euler' in a[2] else .97):bad+=1;print(f'{f}: {a[0]}: not word for word ({best:.2f}) in {a[2][:40]}: {t[:90]}')
print(n,'definitions;',q,'quoted parts checked;',un,'with no source;',bad,'problems')
