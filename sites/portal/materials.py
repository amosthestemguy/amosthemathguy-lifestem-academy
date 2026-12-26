# The portal's materials list. Edit M, run `python3 sites/portal/materials.py`, and run the SQL it prints on the Supabase project.
# Add a line here each time a lesson, Short, worksheet or tool is finished. A video goes in when it is public on YouTube.
import re,pathlib
R=pathlib.Path(__file__).resolve().parents[2]
SHEETS='https://toolsformasteringmath.vercel.app/sheets/'
YT='https://www.youtube.com/watch?v='
M={ # topic: [(kind, title, address)]. Kinds: video, short, tool, link
'1.4':[('tool','Prime Number Explorer','/files/prime-number-explorer.html')],
'10.4':[('video','Factoring Quadratics When a = 1',YT+'ENzTjP0bq3c')]}
DECKS={'1.1':'003','1.2':'004','1.3':'005','1.4':'006','1.5':'007','1.6':'008','10.4':'001'} # topic: folder number in lessons/
# topic: worksheet skills (lesson, skill) on Tools for Mastering Mathematics
W={'0.1':[(1,1)],'0.3':[(4,1)],'0.8':[(3,1),(3,6)],'0.9':[(3,7)],
'1.1':[(1,2)],'1.2':[(1,4)],'1.3':[(1,5),(1,6)],'1.4':[(1,13),(1,14)],'1.5':[(1,11)],'1.6':[(10,3)],'1.7':[(10,3)],'1.9':[(1,3)],'1.10':[(1,17)],'1.11':[(1,7)],'1.12':[(1,14)],'1.13':[(1,16)],'1.14':[(4,6)],
'2.1':[(1,8)],'2.2':[(1,10)],'2.3':[(1,10)],'2.4':[(1,10)],'3.2':[(10,2)],'3.3':[(10,1)],'3.4':[(10,1)],'3.6':[(10,4),(10,9)],'3.7':[(10,16)],'3.8':[(4,4),(4,5)],'3.11':[(11,8)],
'4.1':[(2,3)],'4.2':[(2,4)],'4.3':[(2,4)],'4.4':[(2,6),(2,7)],'4.5':[(2,12)],'4.6':[(2,11)],'4.7':[(2,8)],'4.8':[(2,21)],'4.9':[(2,13)],'4.10':[(2,5)],
'5.1':[(2,14)],'5.2':[(2,15)],'5.3':[(2,16)],'5.4':[(2,16)],'5.5':[(2,9)],'5.6':[(2,21)],'5.7':[(9,8)],'5.9':[(1,12)],'5.10':[(1,9)],
'6.1':[(5,1),(5,6)],'6.4':[(2,25)],'6.5':[(2,25)],'6.6':[(5,2),(5,4)],'6.7':[(5,5),(5,6)],'6.8':[(5,7)],'6.9':[(7,6)],'6.10':[(12,17),(12,18)],'6.11':[(12,22)],
'7.1':[(2,10)],'7.2':[(2,20)],'7.3':[(2,22)],'7.4':[(2,23)],'7.5':[(7,1),(7,2)],'7.7':[(2,29),(2,30)],'7.8':[(2,24)],'7.9':[(7,4)],'7.10':[(7,5),(7,9)],'7.11':[(7,9)],
'8.1':[(12,2)],'8.2':[(12,6)],'8.3':[(12,44)],'8.4':[(12,44)],'8.5':[(11,13)],
'9.1':[(9,2)],'9.2':[(9,4)],'9.3':[(9,6),(9,7)],'9.4':[(6,1)],'9.5':[(6,2),(6,3)],'9.6':[(6,6),(6,7)],
'10.8':[(10,11)],'10.9':[(10,11)],'10.10':[(10,12)],'12.2':[(3,2),(3,5)],'14.5':[(1,15)]}
import json
T=json.load(open(R/'sites/library/topics.json')); q=lambda s:"'"+s.replace("'","''")+"'"
toc=[];c=t=None
for l in open(R/'books/clear-edition/out/ctc-volume-1.toc'):
    m=re.match(r'\\contentsline \{(section|subsection)\}\{(.*?)\\hskip 1em\\relax (.*)\}\{(\d+)\}\{',l)
    if not m: continue
    k,n,x,p=m.groups();x=x.replace('\\%','%').replace('\\&','&').replace("'",'’')
    if k=='section': c,t=(int(n.split()[1]),x) if n.startswith('Chapter') else (None,None)
    elif c is not None and re.fullmatch(r'\d+\.\d+',n): toc.append((n,c,t,len(toc)+1,x,int(p)))
assert len(toc)==145; ids={a[0] for a in toc}
# printed pages of each topic, each chapter's review pages, and the answers
starts=[(int(p),k) for k,p in re.findall(r'\\contentsline \{(section|subsection)\}\{.*\}\{(\d+)\}\{section',open(R/'books/clear-edition/out/ctc-volume-1.toc').read())]
allp=sorted({p for p,_ in starts}); after=lambda p:next(x for x in allp if x>p)-1
secs=sorted(p for p,k in starts if k=='section')
pages={a[0]:(a[5],after(a[5])) for a in toc}; reviews={}
for c in range(15):
    last=max(pages[a[0]][1] for a in toc if a[1]==c); reviews[c]=(last+1,next(x for x in secs if x>last)-1)
answers=(531,545)
# full history pages in the Handbook: {topic: PDF page number}. The 48 core topics have their own entry; others point to an entry of Volume 2 or 3.
hb=open(R/'books/clear-edition/out/handbook.toc').read().split('{part}')[1:]
entry=[{k:int(p) for k,p in re.findall(r'\{subsection\}\{([\d.]+)\\hskip 1em\\relax .*\}\{(\d+)\}\{section',v)} for v in hb]
summary=dict(entry[0]); assert len(summary)==48 and set(summary)<=ids
for f in (R/'books/clear-edition/foundations/topics').glob('*.tex'):
    x=re.search(r'\\story\{vol(\d)/\d+-(\d+)\}',f.read_text())
    if x: c,n=f.stem.split('-'); summary[f'{int(c)}.{int(n)}']=entry[int(x[1])-1][str(int(x[2]))]
names={a[0]:a[4] for a in toc}
rows=[]
P='portal:'
for a,c,_,_,name,_ in toc:
    r=[('book',f'Textbook section {a}',P+f'book/{a}.pdf')]
    if a in summary: r.append(('summary','Full history page from the Handbook',P+f'summary/{a}.pdf'))
    if a in DECKS: r+=[('slides','Slide deck (PDF)',P+f'slides/{a}.pdf'),('slides','Slide deck (PowerPoint)',P+f'slides/{a}.pptx')]
    r+=M.get(a,[])
    for L,s in W.get(a,[]):
        f=f'L{L:02d}-S{s:02d}'; nm=T[L-1]['skills'][s-1]
        for k,w in(('notes','Notes'),('examples','Worked examples'),('practice','Practice')):
            assert (R/f'sites/toolsformasteringmath/sheets/L{L:02d}/{f}-{k}.pdf').exists(),f; r.append((k,f'{w}: {nm}',f'{SHEETS}L{L:02d}/{f}-{k}.pdf'))
    if a==[t[0] for t in toc if t[1]==c][-1]: r.append(('review',f'Chapter {c} review',P+f'book/chapter-{c}-review.pdf'))
    r.append(('answers','Answers to the textbook practice',P+'book/answers.pdf'))
    for i,(k,n,u) in enumerate(r):
        if u[0]=='/': assert (R/'sites/portal'/u[1:]).exists(),u
        rows.append((a,k,n,u,i))
assert set(M)|set(W)|set(DECKS)<=ids
if __name__=='__main__':
    print('insert into portal_topics(id,chapter,chapter_title,pos,title,page) values\n'+',\n'.join(f"({q(a)},{b},{q(d)},{e},{q(f)},{g})" for a,b,d,e,f,g in toc)+'\non conflict(id) do update set title=excluded.title,page=excluded.page,chapter_title=excluded.chapter_title;')
    rows.sort(key=lambda r:([int(x) for x in r[0].split('.')],r[4]))
    print('insert into portal_materials(topic_id,kind,title,url,pos,live) values\n'+',\n'.join(f"({q(a)},{q(k)},{q(n)},{q(u)},{i},true)" for a,k,n,u,i in rows)+'\non conflict(topic_id,url) do update set title=excluded.title,kind=excluded.kind,pos=excluded.pos,live=excluded.live;')
