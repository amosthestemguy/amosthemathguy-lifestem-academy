# Makes the private files for the portal: a textbook section for every topic, chapter reviews, answers, story pages and slide decks.
# Usage: python files.py OUTPUT_FOLDER   (needs pypdf and python-pptx, and the finished book PDFs in books/clear-edition/out)
# Upload the folder to the private Supabase bucket "portal", keeping the same names.
import sys,re,pathlib,subprocess,tempfile
from pypdf import PdfReader,PdfWriter
from pptx import Presentation
import materials as m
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
hb=PdfReader(B/'handbook.pdf');nums=[int(x[-1]) if (x:=(p.extract_text() or '').split()) and x[-1].isdigit() else 0 for p in hb.pages[:40]];off=next(i-n for i,n in enumerate(nums) if n==3 and nums[i+1]==4)
for k,p in m.summary.items(): cut(hb,p+off,p+off,O/f'summary/{k}.pdf',f'{k} {m.names[k]} · history and applications')
for k,src in m.DECKS.items():
    d=next((R/'lessons').glob(f'{src}*'));p=Presentation(next(d.glob('*-amos.pptx')))
    for s in p.slides:
        if s.has_notes_slide: s.notes_slide.notes_text_frame.text=''
    (O/'slides').mkdir(exist_ok=True);p.save(O/f'slides/{k}.pptx')
    with tempfile.TemporaryDirectory() as t: subprocess.run(['soffice',f'-env:UserInstallation=file://{t}','--headless','--convert-to','pdf','--outdir',str(O/'slides'),str(O/f'slides/{k}.pptx')],check=True,capture_output=True)
print(sum(1 for f in O.rglob('*') if f.is_file()),'files')
