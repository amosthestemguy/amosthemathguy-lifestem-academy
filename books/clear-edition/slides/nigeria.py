# Slides (PDF) for the Nigerian books, straight from their source files (about 2 minutes for all 343).
# python3 slides/nigeria.py WORK_FOLDER PRIMARY_JSS_BOOK_FOLDER SS_BOOK_FOLDER all | p | j | s | p-1.1 j-1.4 s-2.1 ...
# WORK_FOLDER holds topics.json, made by  sites/portal/nigeria.py WORK_FOLDER ... --topics . The decks go to WORK_FOLDER/slides.
import re,sys,subprocess,pathlib,json
from concurrent.futures import ThreadPoolExecutor
H,W,N=[pathlib.Path(a).resolve() for a in sys.argv[1:4]];OUT=H/'slides';OUT.mkdir(exist_ok=True,parents=True);T=json.load(open(H/'topics.json'));order=[t['id'] for t in T];by={t['id']:t for t in T}
WIDE=['']+[r'\newcommand{\keywid}{%s}\newcommand{\exwid}{%s}\newcommand{\figwid}{%s}'%((x,)*3) for x in('165,175','185,205')]
STY={'p':('primary/primary',W,'Primary 1 to 6'),'j':('foundations/foundations',W,'Primary 1 to JSS 3'),'s':('ss/ss',N,'SS 1 to SS 3')}
EXTRA=r'''\makeatletter
\providecommand{\cpahead}[2]{}\renewcommand{\cpahead}[2]{{\sffamily\bfseries\small\colorbox{#1}{\color{white}\strut\,#2\,}}\par\vspace{5pt}}
\providecommand{\cpa}[3]{}\renewcommand{\cpa}[3]{\slide{Touch it. See it. Write it.}{}\fit{152,170}{\begin{minipage}[t]{.29\linewidth}\raggedright\cpahead{c1}{TOUCH IT}#1\end{minipage}\hfill\begin{minipage}[t]{.38\linewidth}\centering\cpahead{c2}{SEE IT}\narrow{#2}\end{minipage}\hfill\begin{minipage}[t]{.27\linewidth}\centering\cpahead{c4}{WRITE IT}#3\end{minipage}}}
\providecommand{\sayit}[1]{}\renewcommand{\sayit}[1]{\slide{Say it}{}{\Large\raggedright #1\par}}
\providecommand{\helper}[1]{}\renewcommand{\helper}[1]{\slide{For a parent or teacher}{}\fit{118,140,152}{\raggedright #1}}
\makeatother'''
tex=lambda s:s.replace('&','\\&').replace('%','\\%').replace('’',"'").replace('°',r'\textdegree{}').replace('×',r'$\times$')
# lines that are too wide for a slide: (as in the book, as on the slide)
PATCH={'s-2.3':(r'{\small\renewcommand{\arraystretch}{1.2}\begin{tabular}',r'{\footnotesize\setlength{\tabcolsep}{2.6pt}\renewcommand{\arraystretch}{1.2}\begin{tabular}'),'j-5.8':(r'right angle first. The',r'right angle first.\newline The')}
def run(id,wide):
    t=by[id];sty,cwd,bk=STY[id[0]];i=order.index(id);nx=T[i+1] if i+1<len(T) and T[i+1]['course']==t['course'] else None
    s=(r'\documentclass[12pt]{article}\newcommand{\edition}{ng}\usepackage{'+sty+'}'+wide+r'\usepackage{slides/slides}'+EXTRA+r'\newcommand{\coverline}{'+f'{bk}, topic {t["label"]}'+r'}\newcommand{\footline}{'+f'{bk}, topic {t["label"]}, pages {t["a"]} to {t["b"]}'+r'}\newcommand{\nextline}{'+(f'Next: {nx["label"]} {tex(nx["title"])}' if nx else 'You have reached the end of the book.')+r'}\begin{document}\input{'+t['src']+r'}\finish\end{document}')
    if id in PATCH:
        f=OUT/f'{id}.body.tex';b=(cwd/t['src']).read_text();assert PATCH[id][0] in b;f.write_text(b.replace(*PATCH[id]));s=s.replace(r'\input{'+t['src']+'}',r'\input{'+str(f)+'}')
    (OUT/f'{id}.tex').write_text(s)
    subprocess.run(['pdflatex','-interaction=nonstopmode','-file-line-error',f'-output-directory={OUT}',str(OUT/f'{id}.tex')],cwd=cwd,capture_output=True)
    log=(OUT/f'{id}.log').read_text(errors='replace');bad=re.findall(r'^\S+:\d+: .*|^! .*',log,re.M);w=[float(x) for x in re.findall(r'Overfull \\hbox \(([\d.]+)pt',log) if float(x)>17];shr=re.findall(r'SHRUNK.*',log)
    pg=re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',str(OUT/f'{id}.pdf')],capture_output=True,text=True).stdout)
    for e in('aux','out','ans','tex','toc','log'):(OUT/f'{id}.{e}').unlink(missing_ok=True)
    (OUT/f'{id}.body.tex').unlink(missing_ok=True)
    return id,int(pg[1]) if pg else 0,bad[:3],w,shr
def best(id):
    r=run(id,'');k=0
    for j in(1,2):
        if not r[3]:break
        q=run(id,WIDE[j])
        if sum(q[3])<sum(r[3])-1:r,k=q,j
        else:r=run(id,WIDE[k])
    return r
if __name__=='__main__':
    ids=[i for a in sys.argv[4:] for i in(order if a=='all' else [x for x in order if x[0]==a] if len(a)==1 else [a])];ids=[i for i in ids if by[i].get('src')]
    with ThreadPoolExecutor(4) as p:
        n=0
        for r in p.map(best,ids):
            n+=r[1]
            if r[2] or r[3] or r[4] or not r[1]:print(*r,flush=True)
    print(len(ids),'decks',n,'slides')
