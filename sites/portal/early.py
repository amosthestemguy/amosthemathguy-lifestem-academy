# Files and rows for the Early Years lessons (Pre-K and Kindergarten). python3 early.py WORK_FOLDER
# Needs books/clear-edition/out/early.pdf and the decks e-1.pdf ... e-11.pdf in WORK_FOLDER/slides. Adds to WORK_FOLDER/up2 and writes early-rows.json.
import sys,re,json,shutil,pathlib
from pypdf import PdfReader,PdfWriter
H=pathlib.Path(sys.argv[1]).resolve();UP=H/'up2';B=pathlib.Path(__file__).resolve().parents[2]/'books/clear-edition';rd=PdfReader(B/'out/early.pdf');assert len(rd.pages)==24
def cut(a,b,n,t):
    w=PdfWriter()
    for i in range(a,b+1):w.add_page(rd.pages[i-1])
    w.compress_identical_objects(remove_duplicates=True,remove_unreferenced=True);w.add_metadata({'/Title':t,'/Author':'Amos Tarfa'});w.write(UP/f'book/{n}.pdf')
tops=[];rows=[]
for i in range(1,12):
    t=re.search(r'\\topic\{[\d.]+\}\{(.*?)\}',(B/f'early/topics/01-{i:02}.tex').read_text())[1];id=f'e-{i}';assert f'1.{i}' in rd.pages[2*i-1].extract_text()
    cut(2*i,2*i+1,id,f'{t} · Early Years');shutil.copy(H/f'slides/{id}.pdf',UP/'slides')
    tops.append(dict(id=id,course='early',label=f'1.{i}',chapter=1,chapter_label='Chapter 1',chapter_title='First Numbers, Shapes and Measures',pos=900+i,title=t,page=2*i))
    rows+=[dict(topic_id=id,kind=k,title=n,url='portal:'+u,pos=p,live=True) for p,(k,n,u) in enumerate([('book','Lesson pages',f'book/{id}.pdf'),('slides','Slide deck (PDF)',f'slides/{id}.pdf'),('answers','Answers to the practice','book/e-answers.pdf')])]
cut(24,24,'e-answers','Answers · Early Years')
json.dump(dict(courses=[dict(id='early',title='Early Years',area='Mathematics',pos=7)],topics=tops,materials=rows),open(H/'early-rows.json','w'),ensure_ascii=False);print(len(tops),len(rows))
