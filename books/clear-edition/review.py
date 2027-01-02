#!/usr/bin/env python3
# python3 review.py us|ng|vol2|vol3|ss|primary : writes review/BOOK/NAME.tex (Look Back, spaced) and review/BOOK/mixNN.tex (chapter Mixed Review)
# Spaced practice: each lesson looks 1, 2, 4, 9, 20 and 45 lessons back. Every problem is one whose answer is already checked; none is used twice.
import re,glob,os,sys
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
BAD=re.compile(r'tikz|axis|tabular|array|includegraphics|\\\\|\\opts|\\begin|picture|figure|diagram|shown|above|below|Example|[Pp]roblem \d|[Pp]rove|[Dd]raw|[Ss]ketch|[Gg]raph|[Cc]onstruct|this |these |those |the same|again|\\newline|table|\\q\b|\\item|\\vspace|number line|\\qm\s*\{?\d|\\qs\{[A-Z]+\}\$?[ ,?]|\\angle\s*\d|\\ell\b',re.S)
BADA=re.compile(r'tikz|axis|tabular|array|\\\\|\\begin|vary|[Ss]ee |graph|picture|sketch|Proof|figure|drawing',re.S)
VERB={'vol2':{41:'Simplify',42:'Multiply',44:'Divide',47:'Factor',48:'Factor',49:'Factor',52:'Simplify',53:'Simplify',54:'Find the LCD:',55:'Simplify',56:'Simplify',61:'Simplify',62:'Simplify',63:'Simplify',64:'Rationalize the denominator:',66:'Simplify',67:'Find the center and radius:',68:'Simplify',82:'Find',40:'Write in scientific notation:'},
'vol3':{25:'Find',30:r'Solve for $0\le x<2\pi$:',36:'Eliminate the parameter:'},'ss':{},'us':{}}
WORD=re.compile(r'[A-Za-z]{3,}')
def verb(book,num,q):
    """Give a problem back its instruction when it leaves its own lesson."""
    q=re.sub(r'\\raggedright(\{\})?\s*|\\rule\[[^]]*\]\{[^}]*\}\{[^}]*\}','',q).strip()
    bare=not WORD.search(re.sub(r'\$[^$]*\$','',q)) and q.startswith('$')
    n=int(num) if num.isdigit() else num
    if book=='vol3' and n==62 and q.startswith('Through'):return 'Write the equation of the line through'+q[7:]
    if book=='vol3' and n==101 and not re.search('origin|about|[Cc]enter',q):return q.rstrip('.')+' about the origin.'
    if re.search(r'\d (?:tons?|lb|oz|kg|m?g|km|m|cm|mm|mi|ft|in\.|yd|L|mL)\b.* to ',q) and not re.match('[A-Z]',q):return 'Change '+q
    if not bare:return q
    if r'\square' in q or 'blank' in q:return 'Fill the box: '+q
    if n in VERB.get(book,{}):return VERB[book][n]+' '+q
    m=re.sub(r'\\[a-zA-Z]+','',q)
    if re.search(r'=|<|>|\\leq|\\geq|\\le\b|\\ge\b',q) and re.search('[a-z]',m):return 'Solve '+q
    if re.search('[a-z]',re.sub(r'\\(?:text|inb)\{[^}]*\}','',m)) and not re.search(r'\\(?:sum|sin|cos|tan|log|ln|mx)',q):return 'Simplify '+q
    return q
def files(book):
    if book.startswith(('exams/','themes/')):
        ch={}
        for f in sorted(glob.glob(book.replace('/','/gen/',1)+'/[0-9]*.tex')):
            if not f.endswith(('-99.tex','-90.tex')):ch.setdefault(os.path.basename(f)[:2],[]).append(f)
        return sorted(ch.items())
    if book in('us','ng'):
        c=[]
        for n in range(15):
            fs=glob.glob(f'vol1/{n:02d}-[0-8]*.tex')+glob.glob(f'foundations/topics/{n:02d}-*.tex');c.append((f'{n:02d}',sorted(fs,key=lambda p:p.split('/')[-1])))
        return c
    d={'vol2':'vol2','vol3':'vol3','ss':'ss/topics','primary':'primary/topics'}[book];ch={}
    for f in sorted([x for x in glob.glob(d+'/[0-9]*.tex') if not x.endswith(('-99.tex','-90.tex')) or book not in('ss','primary')]):ch.setdefault(os.path.basename(f)[:2],[]).append(f)
    return sorted(ch.items())
def pool(f):
    s=re.sub(r'(?m)(?<!\\)%.*$','',open(f).read());m=re.search(r'\\topic\{([^}]*)\}',s);num=m[1] if m else '';bk=globals().get('book','us')
    o=re.search(r'\\def\\srcbook\{(\w+)\}\\def\\srcnum\{(\w+)\}',s);vb,vn=(o[1],o[2]) if o else (bk,num)
    P=[a for m in re.finditer(r'\\pr\s*(?=\{)',s) for a in [args(s,m.end(),2)] if len(a)==2]
    ok=[(verb(vb,vn,re.sub(r'\s+',' ',q.strip())),re.sub(r'\s+',' ',a.strip())) for q,a in P if len(q)<150 and len(a)<60 and not BAD.search(q) and not BADA.search(a)]
    k=len(ok);ok=ok[k//3:]+ok[:k//3][::-1]      # start past the easiest ones
    return num,ok
book=sys.argv[1];C=files(book);out=f'review/{book}';os.makedirs(out,exist_ok=True)
for f in glob.glob(out+'/*.tex'):os.remove(f)
T=[(c,f)+pool(f) for c,fs in C for f in fs];L=[t for t in T if t[2]];pos={t[1]:i for i,t in enumerate(L)}
lim=lambda q:len(re.sub(r'\\[a-zA-Z]+|[{}$]','',q))
def take(t,short=999):
    for i,(q,a) in enumerate(t[3]):
        if lim(q)<=short:return (t[2],)+t[3].pop(i)
nlb=0
for c,f,num,_ in T:
    if f not in pos or pos[f]==0:continue
    i=pos[f];it=[];used=set()
    for d in (1,2,4,9,20,45,3,6,14,30,70,100):
        if len(it)==6:break
        if i-d<0 or d in used:continue
        used.add(d);x=take(L[i-d],95)
        if x:it.append(x)
    # interleave: oldest and newest by turns
    it=[it[j] for j in ([0,3,1,4,2,5] if len(it)==6 else range(len(it)))]
    with open(f'{out}/{os.path.basename(f)}','w') as o:
        for n in (6,4,2):
            if len(it)<n:continue
            v=it[:n];h=n//2
            col=lambda r:''.join(f'\\lbi{{{k+1}}}{{{v[k][0]}}}{{{v[k][1]}}}' for k in r)
            ans=''.join(f'\\ans{{{k+1}}}{{{v[k][2]}}}' for k in range(n))
            o.write(f'\\lbtry{{{col(range(h))}}}{{{col(range(h,n))}}}{{{ans}}}\n')
    nlb+=1
k=0
for ci,(c,fs) in enumerate(C):
    here=[t for t in L if t[0]==c];old=[t for t in L if t[0]<c];it=[];r=0
    want=14 if old else 20
    while len(it)<want and r<6:
        for t in here:
            if len(it)<want:
                x=take(t,110)
                if x:it.append(x)
        r+=1
    step=max(1,len(old)//8)
    for t in old[step//2::step][:8]:
        x=take(t,110)
        if x:it.append(x)
    if len(it)<8:continue
    n=len(it);s=next(q for q in (7,5,11,3,1) if n%q);it=[it[(j*s)%n] for j in range(n)]
    with open(f'{out}/mix{c}.tex','w') as o:
        o.write('\\topic{}{Mixed Review}\n\\key{These problems are mixed on purpose. First decide what kind of problem it is. Then choose the method. If one is hard, go back to the lesson in brackets.}\n\\begin{practice}\n'+''.join(f'\\pr{{{q}\\enspace{{\\footnotesize\\sffamily\\color{{side}}({num})}}}}{{{a}}}\n' for num,q,a in it)+'\\end{practice}\n');k+=1
print(book,':',nlb,'Look Back sets,',k,'chapter reviews; problems left',sum(len(t[3]) for t in L))
