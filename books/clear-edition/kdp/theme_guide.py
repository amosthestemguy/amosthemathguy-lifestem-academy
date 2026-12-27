"""python3 kdp/theme_guide.py -> out/kdp-themes/: the theme books, print files and covers under clear names, and Theme-Series-Guide.docx"""
import sys,os,shutil,subprocess,math
from pypdf import PdfReader
sys.path[:0]=['kdp','themes'];from books import B,problems;from series import T,KIND
O='out/kdp-themes';os.makedirs(O,exist_ok=True)
G=[('number','Numbers and everyday mathematics'),('algebra','Algebra'),('function','Graphs and functions'),('geometry','Geometry'),('data','Data and logic'),('calculus','Calculus')]
m=['# The theme series: guide','','Each book teaches one theme from beginning to end: a starting test, short lessons, practice, mixed reviews and a Mastery Test, with answers.','',
'## Read this before you publish on Amazon','',
'- Most lessons in these books also appear in your volumes. The order, the Power Practice and most Mastery Test questions are new.',
'- Amazon does not allow content that is “excessively reused, recycled, or repeated within or across books”. It decides what is excessive. Its help pages (read 27 December 2026) do not say if an author may rearrange his own lessons by theme.',
'- **Safest plan:** publish one theme book first. Wait to see that it stays on sale. Then add others slowly. Do not upload all 27 at once.',
'- The books can be used now in your classes, on your own website, in the portal, or with a local printer. Amazon’s rule does not touch those.',
'- Answer **Yes** to the AI question for text. Get written permission from the National Association of Scholars for the quoted definitions before you sell. A teacher should read each book first. Code checked the workbook answers and worked out the new ones, but no teacher has read these books.','',
'## Settings','','Paperback, 8.5 x 11 in, white paper, **Bleed**, **Standard color**. Leave the barcode box unticked. Order a printed proof first.','','## The books','']
for k,t in G:
    m+=[f'**{t}**','','| Book | Lessons | Problems | Pages | Cost to print | Lowest price |','|---|---|---|---|---|---|']
    for s in T:
        if KIND[s]!=k: continue
        n='theme-'+s;b=B[n];N=len(PdfReader(f'out/kdp-{n}.pdf').pages);c=1+.0402*N;v=c/.6 if c/.6>=9.99 else min(c/.5,9.99)
        l=open(f'out/{n}.stat').read().split()[1];m.append(f"| {T[s]['title']} | {l} | {b['problems']:,} | {N} | ${c:.2f} | ${math.ceil(v*100)/100:.2f} |")
        f=b['file'][6:]
        for a,z in ((f'out/{n}.pdf',f'{f}.pdf'),(f'out/kdp-{n}.pdf',f'{f}-KDP-Interior.pdf'),(f'out/kdp-cover-{n}.pdf',f'{f}-KDP-Cover.pdf')): shutil.copy(a,f'{O}/{z}')
    m.append('')
m+=['“Lowest price” is about the lowest list price Amazon allows on Amazon.com. At that price you earn nothing. KDP shows the exact figure.','','## Titles and descriptions','']
for s,v in T.items():
    b=B['theme-'+s];m+=[f"### {v['title']}",'',f"**Subtitle:** {v['sub']}",'',v['head'].replace('\\%','%'),'',v['back'].replace('\\%','%'),'']+['- '+p.replace('{pr}',f"{b['problems']//100*100:,}") for p in b['pts']]+['']
open(O+'/g.md','w').write('\n'.join(m));subprocess.run(['pandoc',O+'/g.md','-o',O+'/Theme-Series-Guide.docx'],check=True);os.remove(O+'/g.md');print('\n'.join(m[18:70]))
