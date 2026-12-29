# Files, stories and materials for the AP books: the CLEP books, the SAT and the ACT.
# Usage: python3 courses.py WORK_FOLDER [--topics | --files]    (needs pypdf and pandoc, and the finished books in books/clear-edition/out/)
# First run with --topics, then books/clear-edition/slides/exams.py for the decks, then again with --files.
# Writes exam-topics.json, exam-rows.json (courses, topics, materials) and up2/ (private files). The stories go to up2/text/science.json.
import sys,re,json,pathlib,subprocess,shutil
from pypdf import PdfReader,PdfWriter
H=pathlib.Path(sys.argv[1]).resolve();UP=H/'up2';W=pathlib.Path(__file__).resolve().parents[2]/'books/clear-edition'
# id: book, course title, area, place in the list
C={'pc':('ap-precalculus','AP Precalculus','Mathematics'),'ab':('ap-calculus-ab','AP Calculus AB','Mathematics'),'bc':('ap-calculus-bc','AP Calculus BC','Mathematics'),'st':('ap-statistics','AP Statistics','Mathematics'),
 'bio':('ap-biology','AP Biology','Science'),'chem':('ap-chemistry','AP Chemistry','Science'),'env':('ap-environmental-science','AP Environmental Science','Science'),'ph1':('ap-physics-1','AP Physics 1','Science'),'ph2':('ap-physics-2','AP Physics 2','Science'),'pcm':('ap-physics-c-mechanics','AP Physics C: Mechanics','Science'),'pce':('ap-physics-c-em','AP Physics C: Electricity and Magnetism','Science'),
 'cpre':('clep-precalculus','CLEP Precalculus','Mathematics'),'ccal':('clep-calculus','CLEP Calculus','Mathematics'),'calg':('clep-college-algebra','CLEP College Algebra','Mathematics'),'cmat':('clep-college-mathematics','CLEP College Mathematics','Mathematics'),
 'cbio':('clep-biology','CLEP Biology','Science'),'cche':('clep-chemistry','CLEP Chemistry','Science'),'cnat':('clep-natural-sciences','CLEP Natural Sciences','Science'),
 'sat':('sat','SAT','Test prep'),'act':('act','ACT','Test prep')}
def clean(x):
    x=re.sub(r'\\mbox \{(.*?)\}',r'\1',x)
    for a,b in(('\\%','%'),('\\&','&'),("'",'’'),('\\times','×'),('\\textdegree','°'),('\\textit ',''),('\\emph ',''),('\\leq','≤'),('\\le','≤'),('\\ldots','…'),('\\pi','π'),('e^x','eˣ'),('\\ln','ln'),('\\~n','ñ'),('\\ ',' '),('\\hspace  {0pt}','')):x=x.replace(a,b)
    x=re.sub(r'[${}]','',x);return re.sub(r'\s+',' ',x).strip()
norm=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
T=[];M={};CACHE=H/'exam-books.json'
if len(sys.argv)<3 and CACHE.exists(): # only the stories and rows: use what the last full run found
    T,M=json.loads(CACHE.read_text());M={c:{**m,'rev':{int(k):v for k,v in m['rev'].items()}} for c,m in M.items()}
for c,(n,name,area) in () if M else C.items():
    L=[]
    for l in open(W/f'out/{n}.toc'):
        k=re.match(r'\\contentsline \{(section|subsection)\}\{(?:(.*?)\\hskip 1em\\relax )?(.*)\}\{(\d+)\}\{',l)
        if k:L.append((k[1],(k[2] or '').strip(),clean(k[3]),int(k[4])))
    P=sorted({x[3] for x in L});end=lambda p:next((q for q in P if q>p),p+1)-1
    rd=PdfReader(W/f'out/{n}.pdf');q=M[c]=dict(rd=rd,rev={},tests=[]);ch=sec=None;ts=[]
    secs=[(x,p) for k,no,x,p in L if k=='section'];until=lambda p:next((b for _,b in secs if b>p),p+1)-1
    for k,no,x,p in L:
        if k=='section':
            ch=int(no.split()[1]) if no.startswith('Chapter') else None;sec=x
            if x=='Answers':q['ans']=(p,until(p))
            elif x.startswith('Formula'):q['form']=(x,p,until(p))
            elif x.startswith('Practice Test'):q['tests'].append((x,p,until(p)))
        elif ch is not None and no:
            a,b=map(int,no.split('.'));src=f'exams/gen/{n}/{a:02}-{b:02}.tex';assert (W/src).exists(),src
            ts.append(dict(id=f'{c}-{no}',course=c,label=no,ch=ch,ct=sec,title=x,a=p,b=end(p),src=src,book=name,area=area))
        elif ch is not None:q['rev'].setdefault(ch,[p,p])[1]=end(p)
    tx=[norm(p.extract_text() or '') for p in rd.pages]
    sc={o:sum(norm(t['label'])+norm(t['title'])[:12] in tx[t['a']+o][:300] for t in ts) for o in range(16)};q['off']=max(sc,key=sc.get);print(c,len(ts),'topics; pages found',sc[q['off']],'offset',q['off'],q['tests'],q.get('form'),q.get('ans'));T+=ts
bad=[t['title'] for t in T if '\\' in t['title']];assert not bad,bad
CACHE.write_text(json.dumps([T,{c:{k:v for k,v in m.items() if k!='rd'} for c,m in M.items()}]))
json.dump(T,open(H/'exam-topics.json','w'),ensure_ascii=False,indent=0)
if '--topics' in sys.argv:sys.exit()
def cut(c,a,b,out,title):
    w=PdfWriter()
    for i in range(a,b+1):w.add_page(M[c]['rd'].pages[i+M[c]['off']])
    w.compress_identical_objects(remove_duplicates=True,remove_unreferenced=True);w.add_metadata({'/Title':title,'/Author':'Amos Tarfa'});out.parent.mkdir(parents=True,exist_ok=True);w.write(out)
if '--files' in sys.argv:
    (UP/'slides').mkdir(parents=True,exist_ok=True)
    for t in T:cut(t['course'],t['a'],t['b'],UP/f"book/{t['id']}.pdf",f"{t['label']} {t['title']} · {t['book']}");deck=H/f"slides/{t['id']}.pdf";deck.exists() and shutil.copy(deck,UP/'slides')
    for c,(_,name,_) in C.items():
        for ch,(a,b) in M[c]['rev'].items():cut(c,a,b,UP/f'book/{c}-chapter-{ch}-review.pdf',f'Chapter {ch} review · {name}')
        cut(c,*M[c]['ans'],UP/f'book/{c}-answers.pdf',f'Answers · {name}')
        if 'form' in M[c]:cut(c,*M[c]['form'][1:],UP/f'book/{c}-formulas.pdf',f"{M[c]['form'][0]} · {name}")
        for i,(x,a,b) in enumerate(M[c]['tests'],1):cut(c,a,b,UP/f'book/{c}-E{i}.pdf',f'{x} · {name}')
# ---- stories
def args(t,i,n):
    o=[]
    for _ in range(n):
        while t[i] in ' \n%\t':i+=1
        assert t[i]=='{',t[i-20:i+20];d=0;j=i
        while True:
            if t[j]=='\\':j+=2;continue
            d+=(t[j]=='{')-(t[j]=='}')
            if d==0:break
            j+=1
        o.append(t[i+1:j]);i=j+1
    return o
def cmd(t,name,n):
    x=re.search(r'\\'+name+r'\s*(?=\{)',t);return args(t,x.end(),n) if x else None
J={};parts=[];put=[]
for t in T:
    s=(W/t['src']).read_text();n=cmd(s,'storynote',2) or cmd(s,'note',2);w=cmd(s,'world',4)
    for f,x in ([('story',n[0]),('used',n[1])] if n else [])+([('place',w[0]),('ask',w[2]),('solve',w[3])] if w else []):J.setdefault(t['id'],{});put.append((t['id'],f));parts.append(x)
def ce(m): # chemical formulas to plain LaTeX
    x=m[1];x=re.sub(r'\s*<=>\s*',r' \\rightleftharpoons ',x);x=re.sub(r'\s*->\s*',r' \\rightarrow ',x)
    def one(w):
        if w.startswith('\\'):return w
        w=re.sub(r'\^\{?([\d]*[+-]|\d+)\}?',r'^{\1}',w);w=re.sub(r'(?<=[A-Za-z\)])(\d+)(?![+\d]*\})',r'_{\1}',w);w=re.sub(r'(?<=[A-Za-z\)\}])([+-])$',r'^{\1}',w);return re.sub(r'[A-Za-z]+',lambda k:r'\mathrm{'+k[0]+'}',w)
    return r'\ensuremath{'+' '.join(one(w) for w in x.split(' '))+'}'
MAC=r'''\newcommand{\inb}[1]{_{\text{#1}}}\newcommand{\un}[1]{\ensuremath{\,\mathrm{#1}}}\newcommand{\ten}[1]{\ensuremath{\times10^{#1}}}\newcommand{\dd}{d}\newcommand{\V}[1]{\ensuremath{\vec{#1}}}\newcommand{\fr}[2]{\frac{#1}{#2}}\newcommand{\degc}{\ensuremath{^\circ\mathrm{C}}}\newcommand{\oh}{\ensuremath{\Omega}}\newcommand{\lm}[2]{\lim_{#1\to #2}}\newcommand{\dint}{\int}\newcommand{\Bigv}{\Big|}\newcommand{\dydx}{\frac{dy}{dx}}\newcommand{\sm}[1][1]{\sum_{n=#1}^{\infty}}\newcommand{\ph}{\hat{p}}\newcommand{\xb}{\bar{x}}\newcommand{\cf}[2]{\frac{#1}{#2}}\newcommand{\cu}[1]{\,\mathrm{#1}}\newcommand{\std}{^{\circ}}\newcommand{\emf}{\mathcal{E}}\newcommand{\ez}{\varepsilon_0}\newcommand{\calc}{}
'''
src=MAC+'\n\n'.join(f'\\section{{Q{i}Q}}\n\n'+re.sub(r'\\ensuremath\{((?:[^{}]|\{[^{}]*\})*)\}',lambda k:k[0],re.sub(r'\\ce\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}',ce,p)) for i,p in enumerate(parts))
for a,b in[(r'\\degree\b(\{\})?',r'^\\circ'),(r'\\naira\b(\{\})?\s*','₦'),(r'\\pounds\b(\{\})?\s*','£'),(r'\\leavevmode','')]:src=re.sub(a,b,src)
def noens(p): # \ensuremath: drop it inside maths, turn it into $...$ outside
    o='';i=0;m=False
    while i<len(p):
        if p[i]=='\\' and p.startswith('\\ensuremath{',i):
            d=0;j=i+11
            while True:
                d+=(p[j]=='{')-(p[j]=='}');j+=1
                if d==0:break
            x=noens(p[i+12:j-1]) if m else '$'+p[i+12:j-1]+'$';o+=x;i=j;continue
        if p[i]=='\\':o+=p[i:i+2];i+=2;continue
        if p[i]=='$':m=not m
        o+=p[i];i+=1
    return o
a,b=src[:len(MAC)],src[len(MAC):];src=a+re.sub(r'(?<!\\)\$\$','',noens(b))
# In groups; a group pandoc cannot read is split until the one bad piece is found and shown.
body=re.split(r'\\section\{Q\d+Q\}\s*',src[len(MAC):])[1:];assert len(body)==len(parts)
def conv(L):
    if not L:return []
    o=subprocess.run(['pandoc','-f','latex','-t','html','--mathml','--wrap=none'],input=MAC+'\n\n'.join(f'\\section{{Q{i}Q}}\n\n'+body[i] for i in L),capture_output=True,text=True)
    b=re.split(r'<h1[^>]*>Q\d+Q</h1>\s*',o.stdout)[1:] if not o.returncode else []
    if len(b)==len(L) and not o.stderr:return b
    if len(L)==1:print('cannot read',put[L[0]],body[L[0]][:300],o.stderr[:200]);return b or ['']
    return conv(L[:len(L)//2])+conv(L[len(L)//2:])
from concurrent.futures import ThreadPoolExecutor
n=len(parts)
with ThreadPoolExecutor(4) as p:bits=sum(p.map(conv,[list(range(i,min(i+60,n))) for i in range(0,n,60)]),[])
def tidy(b):
    b=re.sub(r'<annotation[^>]*>.*?</annotation>','',b.strip(),flags=re.S);b=re.sub(r'</?semantics>| xmlns="[^"]*"| display="inline"','',b)
    while (k:=re.sub(r'<mn>([\d,]+)</mn><mo>,</mo><mn>(\d{3})</mn>',r'<mn>\1,\2</mn>',b))!=b:b=k
    return b
for (i,f),b in zip(put,bits):b=tidy(b);J[i][f]=re.sub('</?p>','',b) if f=='place' else b
print('leftover LaTeX or empty:',[(i,f,b[:300]) for (i,f),b in zip(put,bits) if '\\' in tidy(b) or not re.sub('<[^>]+>','',b).strip()][:12]);J={k:v for k,v in J.items() if 'story' in v}
own=sorted(set(re.findall(r'\\[a-zA-Z]+',''.join(parts))));print(len(J),'stories; commands:',' '.join(own))
(UP/'text').mkdir(parents=True,exist_ok=True);(UP/'text/science.json').write_text(json.dumps(J,ensure_ascii=False,separators=(',',':')))
rows=[];tops=[];P='portal:book/';pos=1000
def out(i,r):rows.extend(dict(topic_id=i,kind=k,title=n,url=u,pos=p,live=True) for p,(k,n,u) in enumerate(r))
for c,(_,name,area) in C.items():
    ts=[t for t in T if t['course']==c];fm=[('tool',M[c]['form'][0],P+f'{c}-formulas.pdf')] if 'form' in M[c] else []
    for t in ts:
        i=t['id'];pos+=1;tops.append(dict(id=i,course=c,label=t['label'],chapter=t['ch'],chapter_label=f"Chapter {t['ch']}",chapter_title=t['ct'],pos=pos,title=t['title'],page=t['a']))
        r=[('book',f"Textbook section {t['label']}",P+f'{i}.pdf'),*([('slides','Slide deck (PDF)',f'portal:slides/{i}.pdf')] if (UP/f'slides/{i}.pdf').exists() else [])]
        if t is [y for y in ts if y['ch']==t['ch']][-1] and t['ch'] in M[c]['rev']:r.append(('review',f"Chapter {t['ch']}: exam practice and mixed review",P+f"{c}-chapter-{t['ch']}-review.pdf"))
        out(i,r+[('answers','Answers to the textbook practice',P+f'{c}-answers.pdf')]+fm)
    for k,(x,a,b) in enumerate(M[c]['tests'],1):
        i=f'{c}-E{k}';pos+=1;tops.append(dict(id=i,course=c,label=f'E{k}',chapter=max(t['ch'] for t in ts)+1,chapter_label='Exams',chapter_title='Full practice tests',pos=pos,title=x,page=a));out(i,[('book','Practice test',P+f'{i}.pdf'),('answers','Answers',P+f'{c}-answers.pdf')]+fm)
have={f'portal:{f.relative_to(UP)}' for f in UP.rglob('*.pdf')};print(len(tops),'topics',len(rows),'materials; files missing:',sorted({r['url'] for r in rows}-have)[:5])
json.dump(dict(courses=[dict(id=c,title=name,area=area,pos=20+n) for n,(c,(_,name,area)) in enumerate(C.items())],topics=tops,materials=rows),open(H/'exam-rows.json','w'),ensure_ascii=False)
