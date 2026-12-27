"""python3 kdp/wb/build.py BOOK [NN ...]   BOOK = primary1-6 primary1-jss3 ss1-ss3 ctc-volume-1 vol2 vol3
With chapter numbers: out/wb-BOOK-NN.pdf, to look at. Without: the whole workbook, out/kdp-wb-BOOK.pdf. Stops on any failed answer check."""
import sys, os, re, glob, subprocess, importlib.util
H=os.path.dirname(os.path.abspath(__file__)); os.chdir(H+'/../..'); sys.path[:0]=[H,'kdp']
import api
from books import B
SRC={'primary1-6':'primary','primary1-jss3':'foundations','ctc-volume-1':'foundations','ss1-ss3':'ss','vol2':'vol2','vol3':'vol3'}
def lessons(src):
    """[(key, file)] of every lesson, in book order"""
    g={'foundations':glob.glob('vol1/[01][0-9]-[0-8]*.tex')+glob.glob('foundations/topics/*.tex'),'primary':glob.glob('primary/topics/[0-9]*.tex'),'ss':glob.glob('ss/topics0/[0-9]*.tex')+glob.glob('ss/topics/[0-9]*.tex'),'vol2':glob.glob('vol2/[0-9]*.tex'),'vol3':glob.glob('vol3/[0-9]*.tex')}[src]
    L=[]
    for f in g:
        k=os.path.basename(f)[:-4]
        if 'topics0' in f: k='00-'+k
        if re.search(r'(-(99|999|90)|z)$',k) or not re.search(r'\\topic\{',open(f).read()): continue
        L.append((k,f))
    return sorted(L)
def args(s,i,n):
    o=[]
    while len(o)<n:
        while i<len(s) and s[i] in ' \n\t%': i+=1
        if i>=len(s) or s[i]!='{': break
        d=0; j=i
        while True:
            if s[j]=='\\': j+=2; continue
            d+=(s[j]=='{')-(s[j]=='}')
            if d==0: break
            j+=1
        o.append(s[i+1:j]); i=j+1
    return o
norm=lambda q: re.sub(r'\\[;,!: ]|\\d?frac|\\displaystyle|[\s${}.]','',re.sub(r'\\(dfrac|tfrac)',r'\\frac',q)).lower()
def textbook(src):
    seen=set()
    for _,f in lessons(src):
        s=open(f).read()
        for m in re.finditer(r'\\(?:pr|ex|exfig)\s*(?=\{)',s):
            a=args(s,m.end(),1)
            if a: seen.add(norm(re.sub(r'^\s*(Solve|Simplify|Find|Factor|Evaluate|Multiply|Divide|Add|Subtract)[:.]?\s*','',a[0])))
    return seen
def load(src,chs):
    api.TOPICS.clear()
    for f in sorted(glob.glob(f'{H}/{src}/[0-9]*.py')):
        if chs and os.path.basename(f)[:2] not in chs: continue
        exec(compile(open(f).read(),f,'exec'),{'__name__':'wb'})
    return {t['key']:t for t in api.TOPICS}
def title(f): s=open(f).read(); m=re.search(r'\\topic\s*(?=\{)',s); return args(s,m.end(),2)
def chapter(src):
    c={}
    for _k,f in lessons(src):
        s=open(f).read(); m=re.search(r'\\chap(?:\[(\w+)\])?\s*(?=\{)',s)
        if m: a=args(s,m.end(),2); c[_k]=((m[1]+' ' if m[1] else '')+'Chapter '+a[0],a[1])
    if src=='ss': c.setdefault('00-00',('Chapter 0','Review: Primary 1 to JSS 3'))
    return c
MIN={'primary':8}
def problems_with(src,L,D,seen):
    bad=[]; own={}
    for k,f in L:
        if k not in D: bad.append(f'{k}: no sheet'); continue
        t=D[k]
        if len(t['P'])<MIN.get(src,10): bad.append(f"{k}: only {len(t['P'])} practice problems")
        if len(t['M'])!=1 or not 1<=len(t['W'])<=2 or len(t['X'])!=3 or not t['R'] or not t['F']: bad.append(f'{k}: needs R, F, one M, one or two W, three X')
        if t['F'] and sum(s[0].count(r'\blk')+s[1].count(r'\blk') for s in t['F'][1])!=len(t['F'][2]): bad.append(f'{k}: blanks in F do not match the list')
        for q,_,_ in t['P']+t['W']+t['X']:
            n=norm(re.sub(r'^\s*(Solve|Simplify|Find|Factor|Evaluate|Multiply|Divide|Add|Subtract)[:.]?\s*','',q))
            if len(n)>4 and n in seen: bad.append(f'{k}: already in the textbook: {q[:70]}')
            if len(n)>4 and n in own: bad.append(f'{k}: same as in {own[n]}: {q[:70]}')
            own[n]=k
    return bad
FOOT={'foundations':'lesson','primary':'lesson'}
def sheet(t,num,ttl,back,src):
    o=[]; w=o.append; ans=[]; n=0
    w(r'\wbtopic{%s}{%s}{}'%(num,ttl)); 
    if src=='primary' or t['big']: w(r'\begingroup\large')
    w(r'\wbremember{%s}'%t['R']); q,st,bl=t['F']; w(r'\wbfinish{%s}{%s}'%(q,r'\\'.join(f'{a} & {b}' for a,b in st))); 
    def rows(items,cols,cut=None):
        nonlocal n; wd=round(1/cols-.03,3)
        for r in range(0,len(items),cols):
            if cut is not None and r//cols==cut: w(r'\newpage')
            w(r'\wbrow{'+r'\hfill '.join(r'\wbq{%s}{%s}'%(wd,x[0]) for x in items[r:r+cols])+(r'\hfill\null' if len(items[r:r+cols])<cols else '')+'}')
            for x in items[r:r+cols]: n+=1; ans.append((str(n),x[1]))
    w(r'\wbhead{YOUR TURN}'); rows(t['P'],t['cols'],t['split'])
    w(r'\wbhead{FIND THE MISTAKE}'); rows(t['M'],1)
    w(r'\wbhead{USE IT}'); rows(t['W'],t['wcols'] if len(t['W'])>1 else 1)
    if back: w(r'\wbhead{LOOK BACK}'); rows([(q+r'\enspace{\sffamily\scriptsize(%s)}'%k,a) for k,q,a in back],len(back))
    w(r'\wbscore{%d}{%s}'%(n,r'If you missed more than 3, study %s %s in the textbook. Then try those problems again.'%('lesson',num)))
    if src=='primary' or t['big']: w(r'\endgroup')
    w(r'\clearpage\typeout{SHEET %s \the\ReadonlyShipoutCounter}'%t['key'])
    a=r'\watopic{%s}{%s}'%(num,ttl)+r'\wa{Example}{%s}'%('; '.join(bl))+''.join(r'\wa{%s}{%s}'%z for z in ans)
    return '\n'.join(o),a,n
def main():
    book=sys.argv[1]; chs=sys.argv[2:]; src=SRC[book]; L=[l for l in lessons(src) if not chs or l[0][:2] in chs]; D=load(src,chs); seen=textbook(src); bad=problems_with(src,L,D,seen)
    L=[l for l in L if l[0] in D]; C=chapter(src); body=[]; an=[]; tot=0; back={i:[] for i in range(len(L)+13)}; num={}
    for i,(k,f) in enumerate(L):
        num[k],_=title(f)
        for d,x in zip((1,4,12),D[k]['X']): back[i+d].append((num[k],x[0],x[1]))
    cur=None
    for i,(k,f) in enumerate(L):
        c=k
        if c in C: body.append(r'\wbchap{%s}{%s}'%C[c]); an.append(r'\wachap{%s: %s}'%C[c]); cur=c
        s,a,n=sheet(D[k],*title(f),back[i],src); body.append(s); an.append(a); tot+=n
    left=[x for i in range(len(L),len(L)+13) for x in back[i]]
    if left and not chs:
        body.append(r'\wbchap{Final Review}{Problems from the last lessons}\wbtopic{}{Final Review}{}'); an.append(r'\wachap{Final Review}')
        for r in range(0,len(left),2):
            if r and r%10==0: body.append(r'\newpage')
            body.append(r'\wbrow{'+r'\hfill '.join(r'\wbq{.47}{%s\enspace{\sffamily\scriptsize(%s)}}'%(q,k) for k,q,a in left[r:r+2])+'}')
        an+=[r'\wa{%d}{%s}'%(i+1,x[2]) for i,x in enumerate(left)]; tot+=len(left)
    ed='us' if book=='ctc-volume-1' or src in('vol2','vol3') else 'ng'; b=B[book]
    pk={'foundations':'foundations/foundations','primary':'primary/primary','ss':'ss/ss','vol2':'foundations/foundations','vol3':'foundations/foundations'}[src]
    front='' if chs else r'\input{kdp/wb/front}'
    tex=(r'\PassOptionsToPackage{gray}{xcolor}\documentclass[%s,twoside]{article}\newcommand{\edition}{%s}\newcommand{\wbbrand}{%s}\def\wbtitle{%s}\def\wbbig{%s}\def\wbtag{%s}\def\wbnotice{%s}\usepackage{%s}\usepackage{kdp/wb/wb}%s\begin{document}%s'%('12pt' if src=='primary' else '11pt',ed,b['brand'],b['title'],b['big'],b['tag'],b.get('note',''),pk,'' if chs else r'\hypersetup{draft}',front)
      +'\n'.join(body)+r'\clearpage\renewcommand{\chapname}{}\renewcommand{\topicname}{Answers}\phantomsection\addcontentsline{toc}{section}{Answers}{\sffamily\bfseries\LARGE Answers\par}\vspace{3pt}{\hrule height 1.4pt}\vspace{6pt}{\small\raggedright\begin{multicols}{2}'+'\n'.join(an)+r'\end{multicols}}'+('' if chs else r'\input{foundations/back/license}' if re.search(r'\\(icon|emo)\b','\n'.join(body)) else '')+('' if chs else r'\clearpage\ifodd\value{page}\else\thispagestyle{empty}\null\clearpage\fi')+r'\end{document}')
    n='kdp-wb-'+book if not chs else f'wb-{book}-'+'-'.join(chs); 
    if src=='primary' or ed=='ng': tex=spell(tex)
    open(f'out/{n}.tex','w').write(tex)
    for _ in range(1 if chs else 3): subprocess.run(['pdflatex','-interaction=nonstopmode','-file-line-error','-output-directory=out',f'out/{n}.tex'],stdout=open(f'out/{n}.txt','w'))
    open(f'out/{n}.count','w').write(str(tot))
    log=open(f'out/{n}.txt',errors='replace').read(); p=0; pg=[]
    for k,q in re.findall(r'SHEET (\S+) (\d+)',log):
        q=int(q); 
        if pg or chs: 
            used=q-(p if p%2==0 else p+1)
            if used>2 and (chs or p): pg.append(f'{k}: {used} pages, must be 2')
        p=q
    print(book,chs or 'all',len(L),'sheets,',tot,'problems,',sum(z[2] for t in D.values() for s in 'PMWX' for z in t[s]),'checked by hand,',(re.findall(r'Output written.*\((\d+) pages',log) or ['NO PDF'])[0],'pages')
    for l in bad+pg+sorted(set(re.findall(r'^(?:[^ \n]+:\d+:.*|!.*)$',log,re.M)))[:15]+sorted(set(re.findall(r'Overfull .hbox \((?:[3-9]|\d{2,})[.\d]*pt.*',log)))[:15]: print('  FIX',l)
def spell(s):
    for a,b in (('color of','colour of'),('favorite','favourite'),('centimeter','centimetre'),('kilometer','kilometre'),('millimeter','millimetre'),(' meter',' metre'),(' liter',' litre'),('neighbor','neighbour')): s=s.replace(a,b)
    s=re.sub(r'\b([Mm]illi)liter',r'\1litre',s); s=re.sub(r'\b(Kilo|Centi|Milli)meter',r'\1metre',s); s=re.sub(r'\b(M)eters\b',r'\1etres',s); s=re.sub(r'\bL(iters?)\b',lambda m:'Litre'+('s' if m[1][-1]=='s' else ''),s)
    s=re.sub(r'(?<![\\{=.])\b([Cc])enter(s?)\b(?!\})',r'\1entre\2',s)
    s=re.sub(r'\b([Tt])ravel(er|ed|ing)',r'\1ravell\2',s); s=re.sub(r'\b([Cc])orn\b',lambda m:'maize' if m[1]=='c' else 'Maize',s)
    s=re.sub(r'([Ee]lectric(?:ity)?|water|gas|parking|taxi|light|pressure) metre',r'\1 meter',s); s=re.sub(r'\b([Aa]) metre (read|show|count)',r'\1 meter \2',s)
    return s
if __name__=='__main__': main()
