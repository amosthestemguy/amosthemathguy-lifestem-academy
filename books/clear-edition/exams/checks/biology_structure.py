#!/usr/bin/env python3
# python3 exams/checks/biology_structure.py : counts for every topic, Exam Practice and test: 4 different choices, one letter, letters spread, enough examples and problems.
import re,glob,os,collections
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../..')
src=open('exams/biology/tool.py').read();ns={};exec(src[src.index('def args'):src.index('def num(')],ns);args=ns['args']
tot=collections.Counter();Q={}
def look(p):
    s=open(p).read();n=mc=0;L=collections.Counter()
    for m in re.finditer(r'\\(pr|q)(?=\{)',s):
        a,_=args(s,m.end(),3 if m[1]=='q' else 2);q,A=a[-2],a[-1];n+=1
        if '\\opts' in q:
            c5='\\optsv' in q;want='clep-biology' in p;assert c5==want,(p,q);nc=5 if c5 else 4;o,_=args(q,q.index('\\opts')+5+c5,nc);assert len({x.strip() for x in o})==nc,(p,q);assert re.match(r'[ABCDE](\.|$)'if c5 else r'[ABCD](\.|$)',A),(p,A);L[A[0]]+=1;mc+=1
            k=re.sub(r'\W+','',q[:q.index('\\opts')])
        else:k=re.sub(r'\W+','',q);assert A.strip(),(p,q)
        if k in Q and len(k)>25:print('same words twice:',Q[k],p,q[:90])
        Q[k]=p
    if mc>=8:assert max(L.values())<=mc*.4,(p,L)
    return n,mc,s
for p in sorted(glob.glob('exams/biology/[01]*.tex')):
    n,mc,s=look(p);ex=len(re.findall(r'\\(?:ex|bx|exfig|bfig)\b',s));w=len(re.findall(r'\\world\b',s));h=len(re.findall(r'\\storynote\b',s));d=len(re.findall(r'\\defn\b',s))
    if not(10<=ex<=14 and 20<=n<=24 and mc>=8 and w==1 and h==1 and 2<=d<=6):print('LOOK',p,'examples',ex,'problems',n,'mc',mc,'world',w,'story',h,'definitions',d)
    tot['topics']+=1;tot['examples']+=ex;tot['problems']+=n;tot['mc']+=mc
print(dict(tot))
for b,k,want in(('clep',10,(20,20)),('ap',8,(22,20))):
    for c in range(1,k+1):assert look(f'exams/books/{b}-biology/{c:02d}-99.tex')[:2]==want,(b,c)
    n,mc,s=look(f'exams/books/{b}-biology/tests.tex');print(b,'tests',n,'questions',mc,'multiple choice')
    for i,part in enumerate(re.split(r'\\startexam',s)[1:]):print('   part',i+1,len(re.findall(r'\\q\{',part)))
    T=[l.split('\t') for l in open(f'exams/books/{b}-biology/contents.tsv')];top=[x[0].strip() for x in T if x[0]!='#' and '-99' not in x[0]]
    ns_=[0,0]
    for t in top:n,mc,_=(lambda r:r)(look.__wrapped__(t) if hasattr(look,'__wrapped__') else (len(re.findall(r'\\pr\{',open(t).read())),len(re.findall(r'\\optsv?\{',open(t).read())),0));ns_[0]+=n;ns_[1]+=mc
    print(b,len(top),'topics,',ns_[0],'topic problems')
for p in glob.glob('exams/books/ap-biology/*.tex'):
    for m in re.finditer(r'\\sco\{(\d)\}\{',s:=open(p).read()):
        a,_=args(s,m.end()-1,1);k=a[0].count('\\pt1')
        if k!=int(m[1]):print('POINTS',p,m[1],k,a[0][:70])
