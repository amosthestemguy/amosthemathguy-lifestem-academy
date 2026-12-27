"""python3 kdp/guide.py -> out/kdp/KDP-Upload-Guide.docx and the named files"""
import sys, re, shutil, os, subprocess, math
from pypdf import PdfReader
sys.path.insert(0,'kdp'); from books import B, ORDER, CTC, problems, WBBACK, WBPTS, WBWHO
os.makedirs('out/kdp',exist_ok=True)
KW={'primary1-6':['primary mathematics Nigeria','Common Entrance mathematics','concrete pictorial abstract maths','homeschool maths primary','elementary math all in one','times tables fractions decimals','maths for Primary 4 5 6'],
'primary1-jss3':['JSS mathematics textbook','BECE JSCE maths practice','junior secondary mathematics Nigeria','basic maths for adults','learn maths from the beginning','fractions algebra geometry workbook','JSS 1 JSS 2 JSS 3 maths'],
'ss1-ss3':['WAEC mathematics textbook','JAMB UTME maths practice','NECO SSCE mathematics','senior secondary mathematics Nigeria','further mathematics introduction','SS1 SS2 SS3 maths','maths exam practice papers Africa'],
'ctc-volume-1':['prealgebra homeschool curriculum','arithmetic review for adults','middle school math textbook','get ready for algebra','fractions decimals percents practice','math from the beginning','step by step worked examples'],
'vol2':['algebra 1 homeschool textbook','algebra 2 practice problems','algebra for adults','high school algebra worked examples','quadratics logarithms matrices','college algebra review','step by step algebra'],
'vol3':['precalculus homeschool textbook','geometry proofs practice','trigonometry unit circle','get ready for calculus','high school geometry worked examples','conic sections vectors','step by step precalculus']}
clean=lambda s: re.sub(r'\\emph\{([^}]*)\}',r'\1',s)
m=['# Amazon KDP upload guide','Rules, costs and royalty rates were read from Amazon\'s help pages on 27 December 2026. Amazon can change them, so trust the figure KDP shows you on the pricing page.','',
'## Settings for the six textbooks','','- Format: Paperback. Language: English. Author: first name **Amos**, last name **Tarfa**','- Publishing rights: "I own the copyright". See "Before you press Publish"','- ISBN: choose the free KDP ISBN','- Ink and paper: **Standard color, white paper**. The covers are sized for this choice','- Trim size: **8.5 x 11 in**. Cover finish: matte or glossy','- Bleed: **Bleed** for the three Nigerian books and Volume 1. **No bleed** for Volumes 2 and 3','- Cover: "Upload a cover you already have". Leave the barcode box **unticked**. Amazon prints the barcode in the empty corner','- Type each title and subtitle exactly as shown. They must match the cover','- Order one printed proof of each book before you publish','',
'## What each textbook costs to print (Amazon.com)','','| Book | Pages | Standard color | Lowest price | Premium color | Black ink |','|---|---|---|---|---|---|']
P={}
for n in ORDER:
    N=len(PdfReader(f'out/kdp-{n}.pdf').pages); P[n]=N; s,p,k=1+.0402*N,1+.08*N,1+.017*N
    m.append(f"| {B[n]['file'].replace('-',' ')} | {N} | ${s:.2f} | ${math.ceil(s/.6*100)/100:.2f} | ${p:.2f} | ${k:.2f} |")
WBT=[]; WC={}
if all(os.path.exists(f'out/kdp-wb-{n}.pdf') for n in ORDER):
    WBT=['## The six workbooks','','Use the same settings as the textbooks, with three changes:','','- Ink and paper: **Black & white interior, white paper**','- Bleed: **No bleed**','- Title: the textbook title with the word **Workbook** after it','','Black ink is enough here. Students write in a workbook, so it needs room, not color. It also keeps the price low.','','| Workbook | Pages | Problems | Cost to print | Lowest price |','|---|---|---|---|---|']
    for n in ORDER:
        N=len(PdfReader(f'out/kdp-wb-{n}.pdf').pages); WC[n]=int(open(f'out/kdp-wb-{n}.count').read()); k=1+.017*N
        WBT.append(f"| {B[n]['file'].replace('-',' ')} Workbook | {N} | {WC[n]:,} | ${k:.2f} | ${math.ceil(k/(.6 if k/.6>=9.99 else .5)*100)/100:.2f} |")
        for a,z in (('','Interior'),('cover-','Cover')): shutil.copy(f'out/kdp-{a}wb-{n}.pdf',f"out/kdp/{B[n]['file']}-Workbook-KDP-{z}.pdf")
    WBT+=['','Amazon pays 60% of the list price, less printing, at $9.99 and above. Below $9.99 it pays 50%.','']
m+=['','"Lowest price" is the lowest list price Amazon allows in standard color. At that price you earn nothing. Above it, you keep 60 cents of each extra dollar.','',
'Example: Volume 1 at $49.99 in standard color earns you $%.2f a copy.'%(.6*49.99-(1+.0402*P['ctc-volume-1'])),'',
*WBT,'## Before you press Publish','',
'1. **AI question.** KDP asks if the book has AI-generated text or images. Its rule counts text made by an AI tool as AI-generated, even if you edited it heavily. Much of the wording and many problems in these books were drafted with AI, so answer **Yes** for text. This answer goes to Amazon in the setup form.',
'2. **The Archimedes Standards.** The books quote short definitions from it, with credit. The text is copyright 2025 National Association of Scholars. Get their written permission before you sell the books.',
'3. **A teacher should read each book.** Every answer that code can check was checked. No teacher has read the books from start to finish yet.','']
for n in ORDER:
    b=B[n]; num=b['tag'].title(); m+=[f"## {b['file'].replace('-',' ')}",'',f"**Title:** {b['title']}",'',f"**Subtitle:** {b['sub']}",'']
    if b['brand']==CTC: m+=[f'**Series:** Counting to Calculus, number {num[-1]}','']
    else: m+=['**Series:** Nigerian School of Mathematics, number %d'%(ORDER.index(n)+1),'']
    m+=[f"**Bleed:** {'Bleed' if b['bleed'] else 'No bleed'}",'',f"**Files:** {b['file']}-KDP-Interior.pdf and {b['file']}-KDP-Cover.pdf",'','**Description:**','',b['head'],'',b['back'],'','Inside:','']
    m+=['- '+p.replace('{pr}',f'{problems(n)//100*100:,}') for p in b['pts']]+['',clean(b['who']),'']+([b['note'],''] if b.get('note') else [])
    m+=['**Keywords (one per box):** '+'; '.join(KW[n]),'','**Category to look for:** '+{'primary1-6':'Mathematics for children, or Elementary math instruction','primary1-jss3':'Mathematics study and teaching','ss1-ss3':'Mathematics study and teaching, or Test preparation','ctc-volume-1':'Pre-algebra, or Arithmetic','vol2':'Algebra','vol3':'Pre-calculus, Geometry or Trigonometry'}[n],'']
    shutil.copy(f'out/kdp-{n}.pdf',f"out/kdp/{b['file']}-KDP-Interior.pdf"); shutil.copy(f'out/kdp-cover-{n}.pdf',f"out/kdp/{b['file']}-KDP-Cover.pdf")
if WBT:
    m+=['# The workbooks','']
    for n in ORDER:
        b=B[n]; m+=[f"## {b['file'].replace('-',' ')} Workbook",'',f"**Title:** {b['title']} Workbook",'','**Subtitle:** Two Pages of Practice for Every Lesson','',f"**Files:** {b['file']}-Workbook-KDP-Interior.pdf and {b['file']}-Workbook-KDP-Cover.pdf",'','**Description:**','','You learn mathematics by doing it.','',WBBACK,'','Inside:','']
        m+=['- '+p.replace('{pr}',f'{WC[n]//100*100:,}') for p in WBPTS]+['',clean(WBWHO[n]),'']+([b['note'],''] if b.get('note') else [])+['**Keywords (one per box):** '+'; '.join(KW[n][:5]+['mathematics workbook with answers','maths practice book']),'']
open('out/kdp/guide.md','w').write('\n'.join(m)); subprocess.run(['pandoc','out/kdp/guide.md','-o','out/kdp/KDP-Upload-Guide.docx'],check=True); os.remove('out/kdp/guide.md')
print('\n'.join(m[18:36]))
