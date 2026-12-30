# Files and rows for the Nursery 1 and 2 lessons (Nigeria). python3 nursery.py WORK_FOLDER
# Needs books/clear-edition/out/nursery.pdf (nursery/build.sh) and the decks n-1.pdf ... n-14.pdf in WORK_FOLDER/slides. Adds to WORK_FOLDER/up3 and writes nursery-rows.json.
import sys,re,json,shutil,pathlib
from pypdf import PdfReader,PdfWriter
H=pathlib.Path(sys.argv[1]).resolve();UP=H/'up3';B=pathlib.Path(__file__).resolve().parents[2]/'books/clear-edition';rd=PdfReader(B/'out/nursery.pdf');assert len(rd.pages)==30
for d in('book','slides'):(UP/d).mkdir(parents=True,exist_ok=True)
def cut(a,b,n,t):
    w=PdfWriter()
    for i in range(a,b+1):w.add_page(rd.pages[i-1])
    w.compress_identical_objects(remove_duplicates=True,remove_unreferenced=True);w.add_metadata({'/Title':t,'/Author':'Amos Tarfa'});w.write(UP/f'book/{n}.pdf')
tops=[];rows=[]
for i in range(1,15):
    t=re.search(r'\\topic\{[\d.]+\}\{(.*?)\}\n',(B/f'nursery/topics/01-{i:02}.tex').read_text())[1].replace('\\naira','₦');id=f'n-{i}'
    for p in(2*i-1,2*i):assert re.search(rf'\b1\.{i}\b',rd.pages[p].extract_text()[:120]),(id,p+1)
    cut(2*i,2*i+1,id,f'{t} · Nursery 1 and 2');shutil.copy(H/f'slides/{id}.pdf',UP/'slides')
    tops.append(dict(id=id,course='nursery',label=f'1.{i}',chapter=1,chapter_label='Chapter 1',chapter_title='First Numbers in Nursery',pos=920+i,title=t,page=2*i))
    rows+=[dict(topic_id=id,kind=k,title=n,url='portal:'+u,pos=p,live=True) for p,(k,n,u) in enumerate([('book','Lesson pages',f'book/{id}.pdf'),('slides','Slide deck (PDF)',f'slides/{id}.pdf'),('answers','Answers to the practice','book/n-answers.pdf')])]
assert 'Answers' in rd.pages[29].extract_text()[:120];cut(30,30,'n-answers','Answers · Nursery 1 and 2')
json.dump(dict(courses=[dict(id='nursery',title='Nursery 1 and 2',area='Mathematics',pos=8)],topics=tops,materials=rows),open(H/'nursery-rows.json','w'),ensure_ascii=False);print(len(tops),len(rows))
