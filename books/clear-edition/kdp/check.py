"""python3 kdp/check.py NAME [wb]   every page of the interior against KDP's paperback rules (help pages read 27 Dec 2026)."""
import sys, subprocess, re, tempfile, glob, os, numpy as np
from PIL import Image
from pypdf import PdfReader
sys.path.insert(0,'kdp'); from books import B
n=sys.argv[1]; b=dict(B[n]); WB='wb' in sys.argv
if WB: b['bleed']=False   # the workbooks: black ink, no bleed
f=f'out/kdp-{"wb-" if WB else ""}{n}.pdf'; r=PdfReader(f); N=len(r.pages); bad=[]
want=(8.625,11.25) if b['bleed'] else (8.5,11.0)
bad+=[f'size p{i+1}' for i,p in enumerate(r.pages) if any(abs(float(p.mediabox[2+k])/72-want[k])>.003 for k in (0,1))]
if N%2 or not 72<=N<=590: bad.append(f'page count {N}')
if any('/Annots' in p for p in r.pages) or '/Outlines' in r.trailer['/Root']: bad.append('links or bookmarks')
fonts=subprocess.run(['pdffonts',f],capture_output=True,text=True).stdout.split('\n')[2:]
bad+=['font '+l for l in fonts if l and l.split()[-5]!='yes']
im=[l.split() for l in subprocess.run(['pdfimages','-list',f],capture_output=True,text=True).stdout.split('\n')[2:] if l]
low=[l for l in im if l[2]=='image' and int(l[12])<300]
if low: bad.append(f'{len(low)} pictures under 300 dpi, lowest {min(int(l[12]) for l in low)}')
# printed page numbers: odd on the right-hand (odd) sheet
off=[i+1 for i,l in enumerate(r.page_labels) if l.isdigit() and int(l)%2!=(i+1)%2]; bad+= [f'page number side {off[:5]}'] if off else []
first=next(i+1 for i,l in enumerate(r.page_labels) if l=='1')
if WB:
    raw=b''.join(p.get_contents().get_data() for p in r.pages); col=re.findall(rb'(?<![\d.])([\d.]+) ([\d.]+) ([\d.]+) rg\b',raw)
    col=[c for c in col if not c[0]==c[1]==c[2]]
    if col: bad.append(f'{len(col)} colour fills in a black-ink book {set(col[:4])}')
gut=.75 if N>500 else .625 if N>300 else .5; D=48; bl=.125 if b['bleed'] else 0; safe=.375 if b['bleed'] else .25
blanks=0; openers=0; tight=9
with tempfile.TemporaryDirectory() as t:
    k=(N+3)//4; ps=[subprocess.Popen(['pdftoppm','-r',str(D),'-gray','-f',str(1+j*k),'-l',str(min(N,(j+1)*k)),f,f'{t}/p']) for j in range(4)]; [p.wait() for p in ps]
    for g in sorted(glob.glob(t+'/*.pgm'), key=lambda s:int(re.findall(r'-(\d+)\.',s)[0])):
        i=int(re.findall(r'-(\d+)\.',g)[0]); a=np.array(Image.open(g))<235
        if not a.any(): blanks+=1; continue
        if i%2==0: a=a[:,::-1]                 # now the gutter is on the left
        full = a[2].mean()>.98 and b['bleed']   # a chapter opener: colour runs off the top
        if full:
            openers+=1
            if not (a[2:60,-1].all() and a[2:60,0].all()): bad.append(f'bleed not full p{i}')
            a=a[int(3.6*D):]
        ys,xs=np.where(a); w=a.shape[1]
        if xs.min()/D<gut-.02: bad.append(f'gutter p{i} {xs.min()/D:.2f}')
        o=(w-1-xs.max())/D-bl; tight=min(tight,o)
        if o<safe-.02: bad.append(f'outside p{i} {o:.2f}')
        if not full and ys.min()/D-bl<safe-.02 or (a.shape[0]-1-ys.max())/D-bl<safe-.02: bad.append(f'top/bottom p{i}')
print(n,N,'pages, page 1 on sheet',first,', openers',openers,', blank',blanks,', least outside margin %.2f in'%tight,', MB %.1f'%(os.path.getsize(f)/1e6),'|',bad[:12] or 'ALL PASS')
