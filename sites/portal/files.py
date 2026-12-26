# Makes the private files for the portal: a textbook section for every topic, chapter reviews, answers, story pages and slide decks.
# Usage: python files.py OUTPUT_FOLDER SLIDES_FOLDER   (needs pypdf and python-pptx, and the finished book PDFs in books/clear-edition/out)
# Upload the folder to the private Supabase bucket "portal", keeping the same names.
import sys,re,pathlib,subprocess,tempfile,shutil
from pypdf import PdfReader,PdfWriter
from pptx import Presentation
import materials as m
SL=pathlib.Path(sys.argv[2]) # folder made by books/clear-edition/slides/build.py
R=m.R;O=pathlib.Path(sys.argv[1]);B=R/'books/clear-edition/out';OFF=8 # printed page 1 is index 9 in the PDF
def cut(rd,a,b,out,title):
    w=PdfWriter()
    for i in range(a,b+1): w.add_page(rd.pages[i])
    w.compress_identical_objects(remove_duplicates=True,remove_unreferenced=True)
    w.add_metadata({'/Title':title,'/Author':'Amos Tarfa'});out.parent.mkdir(parents=True,exist_ok=True);w.write(out)
book=PdfReader(B/'ctc-volume-1.pdf')
for t in m.toc: a,b=m.pages[t[0]];cut(book,a+OFF,b+OFF,O/f'book/{t[0]}.pdf',f'{t[0]} {t[4]} · Counting to Calculus, Volume 1')
for c,(a,b) in m.reviews.items(): cut(book,a+OFF,b+OFF,O/f'book/chapter-{c}-review.pdf',f'Chapter {c} review · Counting to Calculus, Volume 1')
cut(book,m.answers[0]+OFF,m.answers[1]+OFF,O/'book/answers.pdf','Answers · Counting to Calculus, Volume 1')
for v in(2,3):
    bk=PdfReader(B/f'vol{v}.pdf');n=len(bk.pages);lab=[i for i in range(n) if (bk.pages[i].extract_text() or '').split()[-1:]==['4']][0]-4;name=f'Counting to Calculus, Volume {v}' # lab: PDF index minus printed page
    for k,x in m.book.items():
        if k[0]==v: cut(bk,x['a']+lab,x['b']+lab,O/f'book/{m.pid(k)}.pdf',f"{k[1]} {x['title']} · {name}")
    for (w,c),(a,b) in m.wordp.items():
        if w==v: cut(bk,a+lab,b+lab,O/f'book/v{v}-chapter-{c}-word-problems.pdf',f'Word problems · {name}')
    cut(bk,m.ans[v][0]+lab,n-1,O/f'book/v{v}-answers.pdf',f'Answers · {name}')
names={m.pid(k):x['title'] for k,x in m.book.items()}
hb=PdfReader(B/'handbook.pdf');nums=[int(x[-1]) if (x:=(p.extract_text() or '').split()) and x[-1].isdigit() else 0 for p in hb.pages[:40]];off=next(i-n for i,n in enumerate(nums) if n==3 and nums[i+1]==4)
for k,p in m.summary.items(): cut(hb,p+off,p+off,O/f'summary/{k}.pdf',f'{k} {names[k]} · history and applications')
(O/'slides').mkdir(exist_ok=True)
for k in m.order:
    f=SL/f'{k[0]}-{k[1]}.pdf'
    if f.exists(): shutil.copy(f,O/f'slides/{m.pid(k)}.pdf')
    else: assert k[0]==1 and (k[1] in m.DECKS or k[1] in m.BOOKDECKS),k
for k in [*m.DECKS,*m.BOOKDECKS]:
    src=m.DECKS.get(k);p=Presentation(next(next((R/'lessons').glob(f'{src}*')).glob('*-amos.pptx')) if src else R/f'lessons/decks/{k}.pptx')
    for s in p.slides:
        if s.has_notes_slide: s.notes_slide.notes_text_frame.text=''
    p.save(O/f'slides/{k}.pptx')
    with tempfile.TemporaryDirectory() as t: subprocess.run(['soffice',f'-env:UserInstallation=file://{t}','--headless','--convert-to','pdf','--outdir',str(O/'slides'),str(O/f'slides/{k}.pptx')],check=True,capture_output=True)
print(sum(1 for f in O.rglob('*') if f.is_file()),'files')
