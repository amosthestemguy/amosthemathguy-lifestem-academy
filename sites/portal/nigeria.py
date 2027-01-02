# Files, stories and materials for the three Nigerian books: Primary 1 to 6 (p-), Primary 1 to JSS 3 (j-) and SS 1 to SS 3 (s-).
# Usage: python3 nigeria.py WORK_FOLDER PRIMARY_JSS_BOOK_FOLDER SS_BOOK_FOLDER   (needs pypdf and pandoc, and the finished books in each folder's out/)
# WORK_FOLDER needs text/history.json from history.py, and slides/ from books/clear-edition/slides/nigeria.py, which reads topics.json from here.
# Writes topics.json, rows.json (courses, topics and materials for the database), up/ (new files for the private bucket) and up/text/history.json.
import sys,re,json,pathlib,subprocess,shutil
from pypdf import PdfReader
import materials as m
H,W,N=[pathlib.Path(a).resolve() for a in sys.argv[1:4]];UP=H/'up'
B={'p':(W,'primary1-6','p6','Primary 1 to 6'),'j':(W,'primary1-jss3','jss','Primary 1 to JSS 3'),'s':(N,'ss1-ss3','ss','SS 1 to SS 3')}
SUB={'p6':'Primary 1 to 6: Mathematics for the Common Entrance','jss':'Primary 1 to JSS 3: Mathematics for the BECE','ss':'SS 1 to SS 3: Mathematics for WASSCE, SSCE and UTME'}
def clean(x):
    x=re.sub(r'\\mbox \{(.*?)\}',r'\1',x).replace('\\%','%').replace('\\&','&').replace("'",'’').replace('$','').replace('\\times','×').replace('\\textdegree','°');assert '\\' not in x,x
    return x.strip()
norm=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
T=[];M={}
for c,(cwd,n,_,_) in B.items():
    L=[]
    for l in open(cwd/f'out/{n}.toc'):
        k=re.match(r'\\contentsline \{(section|subsection)\}\{(?:(.*?)\\hskip 1em\\relax )?(.*)\}\{(\d+)\}\{',l)
        if k:L.append((k[1],(k[2] or '').strip(),clean(k[3]),int(k[4])))
    P=sorted({x[3] for x in L});end=lambda p:next((q for q in P if q>p),p+1)-1
    rd=PdfReader(cwd/f'out/{n}.pdf');q=M[c]=dict(rd=rd,rev={},papers=[]);ch=sec=None;ts=[]
    for k,no,x,p in L:
        if k=='section':
            ch=int(no.split()[1]) if no.startswith('Chapter') else None;sec=x
            if x=='Answers':q['ans']=(p,next(b for kk,_,_,b in L if kk=='section' and b>p)-1)
        elif ch is not None and no:
            a,b=map(int,no.split('.'))
            src=f'primary/gen/{a:02}-{b:02}.tex' if c=='p' else f'ss/topics0/{b-1:02}.tex' if c=='s' and a==0 else f'ss/topics/{a:02}-{b:02}.tex' if c=='s' else m._src1(no)
            assert (cwd/src).exists(),src
            ts.append(dict(id=f'{c}-{no}',course=c,label=no,ch=ch,cl=f'Chapter {ch}',ct=sec,title=x,a=p,b=end(p),src=src))
        elif ch is not None:q['rev'].setdefault(ch,[p,p])[1]=end(p)
        elif 'Paper' in sec or 'Examinations' in sec:q['papers'].append((x,p,end(p)))
    tx=[norm(p.extract_text() or '') for p in rd.pages] # find how far the PDF's pages are ahead of the printed numbers
    sc={o:sum(norm(t['label'])+norm(t['title'])[:14] in tx[t['a']+o][:260] for t in ts) for o in range(16)};q['off']=max(sc,key=sc.get);assert sc[q['off']]==len(ts),(c,sc);T+=ts
assert [sum(t['course']==c for t in T) for c in 'pjs']==[108,145,90]
# practice papers: (label, title, first page, last page, answers first, answers last)
PAP={c:[] for c in B}
for c in B:
    cur=None
    for x,a,b in M[c]['papers']:
        if x.startswith('Answers'):
            PAP[c].append((*cur,a,b));cur=None
        else:
            t=re.sub(r'(Practice Examination \d|Style).*',r'\1',x);cur=(t,cur[1] if cur else a,b)
    assert cur is None
assert [len(PAP[c]) for c in B]==[5,3,4]
json.dump(T,open(H/'topics.json','w'),ensure_ascii=False,indent=0)
if '--topics' in sys.argv:sys.exit()
# ---- the private files
OFF={c:M[c]['off'] for c in B}
def cut(c,a,b,out,title):
    from pypdf import PdfWriter
    w=PdfWriter()
    for i in range(a,b+1):w.add_page(M[c]['rd'].pages[i+OFF[c]])
    w.compress_identical_objects(remove_duplicates=True,remove_unreferenced=True);w.add_metadata({'/Title':title,'/Author':'Amos Tarfa & the Counting to Calculus Team'});out.parent.mkdir(parents=True,exist_ok=True);w.write(out)
if '--files' in sys.argv:
    for t in T:
        cut(t['course'],t['a'],t['b'],UP/f"book/{t['id']}.pdf",f"{t['label']} {t['title']} · {B[t['course']][3]}");(UP/'slides').mkdir(exist_ok=True);shutil.copy(H/f"slides/{t['id']}.pdf",UP/'slides')
    for c in B:
        for ch,(a,b) in M[c]['rev'].items():cut(c,a,b,UP/f'book/{c}-chapter-{ch}-review.pdf',f'Chapter {ch} review · {B[c][3]}')
        cut(c,*M[c]['ans'],UP/f'book/{c}-answers.pdf',f'Answers · {B[c][3]}')
        for i,(t,a,b,x,y) in enumerate(PAP[c],1):cut(c,a,b,UP/f'book/{c}-E{i}.pdf',f'{t} · {B[c][3]}');cut(c,x,y,UP/f'book/{c}-E{i}-answers.pdf',f'Answers: {t} · {B[c][3]}')
# ---- stories. Topics without their own story in the book borrow the one of the matching Volume 1 lesson.
SAME=dict(x.split(':') for x in '''1.2:0.3 1.3:0.2 1.4:1.1 1.5:1.1 1.6:1.9 2.1:1.2 2.3:1.2 2.4:1.2 2.5:1.13 3.1:0.5 3.2:0.5 3.3:1.3 3.5:0.6 3.6:1.3 3.7:1.13 3.8:1.13 3.9:1.5 4.1:1.4 4.2:1.11 4.5:1.12 4.6:1.12 4.8:1.14
5.1:0.7 5.2:0.7 5.3:4.9 5.4:4.1 5.5:4.4 5.6:4.6 5.7:4.2 5.9:4.10 5.10:4.7 6.1:5.1 6.2:5.2 6.4:5.4 6.5:5.9 7.1:7.1 7.2:7.2 7.3:7.4 7.4:7.7 8.1:6.1 8.2:6.6 8.4:6.7 8.5:6.9 8.7:6.8 9.2:7.8 9.3:7.3 9.5:7.10
10.2:3.4 10.3:3.3 10.4:3.2 10.6:3.5 10.7:4.8 10.8:3.7 10.10:3.9 11.1:2.1 11.3:2.4 12.2:6.4 12.3:0.8 13.2:12.4 13.4:12.5 13.5:12.4 13.7:12.6 13.8:12.10 13.9:12.11 13.10:12.9
14.1:11.7 14.3:11.3 14.4:11.1 14.5:11.1 14.6:11.2 14.7:11.4 14.8:11.5 14.11:11.7 15.2:14.2 15.4:14.2 15.5:14.3 15.6:1.8'''.split())
REV=dict(zip(range(1,16),'0.4 1.3 2.2 3.5 4.4 5.3 6.2 7.1 8.2 9.7 10.4 11.4 12.6 13.2 14.3'.split())) # SS review chapter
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
J0=json.load(open(H/'text/history.json'));J0={k:v for k,v in J0.items() if k[1]!='-'};J={};S={};parts=[];put=[]
def add(id,**k):
    J.setdefault(id,{})
    for f,x in k.items():
        if x is not None:put.append((id,f));parts.append(x)
for t in T:
    c,i=t['course'],t['id'];cwd=B[c][0];s=(cwd/t['src']).read_text()
    if c=='j':
        J[i]=J0[t['label']]
        if t['label'] in m.summary:S[i]=t['label']
        continue
    note=cmd(s,'storynote',2);st=cmd(s,'story',2);w=cmd(s,'world',4)
    if c=='s' and t['ch']==0:k=REV[int(t['label'].split('.')[1])];J[i]=J0[k];S[i]=k if k in m.summary else None;continue
    if st:v,k=re.match(r'vol(\d)/\d+-(\d+)',st[0]).groups();h=(cwd/f'history/{st[0]}.note.tex').read_text();note=args(h,h.index('{',h.index('\\note')),2);S[i]=f'v{v}-{int(k)}' if v!='1' else None
    add(i,place=w[0],ask=w[2],solve=w[3])
    if note:add(i,story=note[0],used=note[1])
    else:k=SAME[t['label']];J[i]|=dict(story=J0[k]['story'],used=J0[k]['used']);S[i]=k if k in m.summary else None
FIX=[(r'\\tal\{(\d)\}\{(\d)\}',r'(\1 bundles of 5 and \2 more)'),(r'\\degree\b(\{\})?',r'^\\circ'),(r'\\naira\b(\{\})?\s*','₦'),(r'\\pounds\b(\{\})?\s*','£'),(r'\\inb\b(\{\})?',r'\\text{ in.}'),(r'\\textasciicircum(\{\})?','^'),(r'\\cms\b(\{\})?',r'\\text{ cm}^2'),(r'\\ms\b(\{\})?',r'\\text{ m}^2'),(r'\\mc\b(\{\})?',r'\\text{ m}^3'),(r'\\cmc\b(\{\})?',r'\\text{ cm}^3')]
src='\n\n'.join(f'\\section{{Q{i}Q}}\n\n{p}' for i,p in enumerate(parts))
for a,b in FIX:src=re.sub(a,b,src)
own=sorted(set(re.findall(r'\\[a-zA-Z]+',src)));print('LaTeX commands in the stories:',' '.join(own))
o=subprocess.run(['pandoc','-f','latex','-t','html','--mathml','--wrap=none'],input=src,capture_output=True,text=True,check=True);print(o.stderr[:900])
bits=re.split(r'<h1[^>]*>Q\d+Q</h1>\s*',o.stdout)[1:];assert len(bits)==len(parts)
def tidy(b):
    b=re.sub(r'<annotation[^>]*>.*?</annotation>','',b.strip(),flags=re.S);b=re.sub(r'</?semantics>| xmlns="[^"]*"| display="inline"','',b)
    while (c:=re.sub(r'<mn>([\d,]+)</mn><mo>,</mo><mn>(\d{3})</mn>',r'<mn>\1,\2</mn>',b))!=b:b=c
    return b
for (i,f),b in zip(put,bits):b=tidy(b);J[i][f]=re.sub('</?p>','',b) if f=='place' else b;assert re.sub('<[^>]+>','',b).strip(),(i,f)
print('leftover LaTeX:',[(i,f,b[:200]) for (i,f),b in zip(put,bits) if '\\' in tidy(b)][:6]);assert all(set(v)>={'story','used','place','ask','solve'} for v in J.values()),[k for k,v in J.items() if len(v)<5]
full=json.load(open(H/'text/history.json'));full.update({k:v for k,v in J.items() if k[0]!='j'}) # the JSS lessons use the Volume 1 stories, so the site looks them up there
(UP/'text').mkdir(parents=True,exist_ok=True);(UP/'text/history.json').write_text(json.dumps(full,ensure_ascii=False,separators=(',',':')));print(len(full),'stories',(UP/'text/history.json').stat().st_size)
# ---- materials. A Volume 1 video in materials.py goes to the matching Primary and SS lessons too.
VID={'1.1':'p-1.4 p-1.5','1.2':'p-2.3 p-2.4','1.3':'p-3.3 p-3.4 p-3.6 s-0.2','1.4':'p-4.3 p-4.4 p-4.5','1.5':'p-3.9','1.6':'p-10.5 s-0.4','10.4':'s-0.11 s-4.3'}
extra={}
for k,v in m.M.items():
    assert k in VID,f'Say in VID which Primary and SS lessons use the video of {k}'
    for i in ['j-'+k,*VID[k].split()]:extra.setdefault(i,[]).extend(v)
ids={t['id'] for t in T};assert set(extra)<=ids
rows=[];tops=[];P='portal:'
def out(i,r):rows.extend(dict(topic_id=i,kind=k,title=n,url=u,pos=p,live=True) for p,(k,n,u) in enumerate(r))
def top(i,c,lab,ch,cl,ct,x,pg):tops.append(dict(id=i,course=B[c][2],label=lab,chapter=ch,chapter_label=cl,chapter_title=ct,pos=382+len(tops),title=x,page=pg))
for c in B:
    ts=[t for t in T if t['course']==c]
    for t in ts:
        i=t['id'];top(i,c,t['label'],t['ch'],t['cl'],t['ct'],t['title'],t['a']);r=[('book',f"Textbook section {t['label']}",P+f'book/{i}.pdf')]
        if S.get(i):r.append(('summary','Full history page from the Handbook',P+f'summary/{S[i]}.pdf'))
        r.append(('slides','Slide deck (PDF)',P+f'slides/{i}.pdf'));r+=extra.get(i,[])
        if c=='j':r+=[(x['kind'],x['title'],x['url']) for x in map(lambda y:dict(zip(('id','kind','title','url'),y)),m.rows) if x['id']==t['label'] and x['kind'] in('notes','examples','practice')]
        if t is [y for y in ts if y['ch']==t['ch']][-1] and t['ch'] in M[c]['rev']:r.append(('review',f"Chapter {t['ch']} review"+(', further maths and exam practice' if c=='s' else ''),P+f"book/{c}-chapter-{t['ch']}-review.pdf"))
        r.append(('answers','Answers to the textbook practice',P+f'book/{c}-answers.pdf'));out(i,r)
    n=max(t['ch'] for t in ts)+1
    for k,(x,a,b,_,_) in enumerate(PAP[c],1):
        i=f'{c}-E{k}';top(i,c,f'E{k}',n,'Exams',{'p':'Common Entrance practice papers','j':'Common Entrance and BECE practice papers','s':'WAEC, NECO and JAMB practice papers'}[c],x,a);out(i,[('book','Practice paper',P+f'book/{i}.pdf'),('answers','Answers',P+f'book/{i}-answers.pdf')])
have={f'portal:{f.relative_to(UP)}' for f in UP.rglob('*.pdf')};miss={r['url'] for r in rows if r['url'].startswith(P) and '/summary/' not in r['url'].replace(':','/')}-have
print(len(tops),'topics',len(rows),'materials; files missing:',sorted(miss)[:5]);print(PAP)
json.dump(dict(courses=[dict(id=B[c][2],title=SUB[B[c][2]],area='Mathematics',pos=4+n) for n,c in enumerate(B)],topics=tops,materials=rows,summaries=sorted({r['url'][7:] for r in rows if r['kind']=='summary'})),open(H/'rows.json','w'),ensure_ascii=False)
