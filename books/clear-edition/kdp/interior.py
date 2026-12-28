"""python3 kdp/interior.py NAME   out/NAME.tex (made by the book's own build script) -> out/kdp-NAME.pdf, the KDP interior."""
import sys, re, subprocess, os
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject
sys.path.insert(0,'kdp'); from books import B, CTC
n = sys.argv[1]; b = B[n]; t = open(f'out/{n}.tex').read()
esc = lambda s: s
d = (r'\def\kdptitle{%s}\def\kdpbrand{%s}\def\kdpbig{%s}\def\kdpsub{%s}' % (b['title'], b['brand'].upper()+(r'\quad '+b['tag'] if b['tag'] else ''), b['big'], b['sub']))
if n in ('primary1-6','primary1-jss3','ss1-ss3','ctc-volume-1','vol2','vol3'): d += r'\def\kdpauthor{Amos Tarfa \& the Counting to Calculus Team}'
if b['bleed']: d += r'\def\kdpbleed{1}'
t = t.replace(r'\begin{document}', d+r'\usepackage{kdp/kdp}\begin{document}', 1)
t = re.sub(r'\\hypersetup\{pdftitle=.*\n', '', t)
if n in ('vol2','vol3'):   # these two had no copyright page
    copy = (r'\end{titlepage}\thispagestyle{empty}\vspace*{\fill}{\small\raggedright\setlength{\parskip}{6pt}\textbf{%s}\par Copyright \copyright\ 2026 Learning Institute for Excellence. All rights reserved.\par CountingToCalculus.org \qquad Support@CountingToCalculus.org\par}\clearpage' % b['title'])
    t = t.replace(r'\end{titlepage}', copy, 1)
open(f'out/kdp-{n}.tex','w').write(t)
env = dict(os.environ)
for i in range(int(os.environ.get('PASSES','3'))):
    subprocess.run(['pdflatex','-interaction=nonstopmode','-file-line-error','-output-directory=out',f'out/kdp-{n}.tex'], stdout=open(f'out/kdp-{n}.txt','w'))
log = open(f'out/kdp-{n}.txt', errors='replace').read()
print(n, sorted(set(re.findall(r'^(?:[^ \n]+:\d+:.*|!.*|.*Undefined.*)$', log, re.M)))[:8], 'overfull>5pt:', len(set(re.findall(r'Overfull .hbox \((?:[5-9]|\d{2,})[.\d]*pt.*', log))))
# KDP wants no links, bookmarks or comments, and an even number of pages
r = PdfReader(f'out/kdp-{n}.pdf'); w = PdfWriter(clone_from=r)
for p in w.pages:
    if '/Annots' in p: del p[NameObject('/Annots')]
for k in ('/Outlines','/OpenAction','/PageMode','/Names','/Dests'):
    if k in w._root_object: del w._root_object[NameObject(k)]
if len(w.pages) % 2: w.add_blank_page()
w.write(f'out/kdp-{n}.pdf'); print(n, len(w.pages), 'pages', [round(float(x)/72,3) for x in w.pages[0].mediabox[2:]])
