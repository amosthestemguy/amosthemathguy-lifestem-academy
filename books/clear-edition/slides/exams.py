# Slides (PDF) for the AP books, straight from their built topics (exams/gen/BOOK, made by exams/build.py).
# python3 slides/exams.py WORK_FOLDER all | bio | chem-1.2 ...     WORK_FOLDER/exam-topics.json comes from sites/portal/courses.py --topics . The decks go to WORK_FOLDER/slides.
import re,sys,subprocess,pathlib,json
from concurrent.futures import ThreadPoolExecutor
B=pathlib.Path(__file__).resolve().parents[1]
WIDE=['']+[r'\newcommand{\keywid}{%s}\newcommand{\exwid}{%s}\newcommand{\figwid}{%s}\newcommand{\xsw}{%s}'%((x,)*4) for x in('165,175','185,205')]
# Each example command of these books puts \exhead and its body in one box. On a slide the same box is measured and scaled to fit.
WRAP=r'''\makeatletter
\providecommand{\xsw}{128,140,152,168}
\newcommand{\askonly}[1]{\askbox{#1}}
\newcommand{\exslide}[1]{\refstepcounter{ex}\slide{\skillor{Examples}}{Example \theex}\setlength{\mw}{0pt}\expandafter\fit\expandafter{\xsw}{\let\exhead\askonly\setlength{\parskip}{0pt}#1}}
\newcommand{\wrapii}[1]{\@ifundefined{#1}{}{\expandafter\let\csname sv@#1\expandafter\endcsname\csname #1\endcsname\long\expandafter\def\csname #1\endcsname##1##2{\exslide{\csname sv@#1\endcsname{##1}{##2}}}}}
\newcommand{\wrapiii}[1]{\@ifundefined{#1}{}{\expandafter\let\csname sv@#1\expandafter\endcsname\csname #1\endcsname\long\expandafter\def\csname #1\endcsname##1##2##3{\exslide{\csname sv@#1\endcsname{##1}{##2}{##3}}}}}
\newcommand{\wrapo}[2]{\@ifundefined{#1}{}{\expandafter\let\csname sv@#1\expandafter\endcsname\csname #1\endcsname\expandafter\RenewDocumentCommand\csname #1\endcsname{O{#2}+m+m+m}{\exslide{\csname sv@#1\endcsname[##1]{##2}{##3}{##4}}}}}
%WRAPS%
\@ifundefined{fixes}{}{\let\svfixes\fixes\renewcommand{\fixes}[2]{\slide{What people do about it}{}\fit{128,140,152,168}{\svfixes{#1}{#2}}}}
\@ifundefined{pic}{}{\renewcommand{\pic}[1]{\slide{\skillor{A closer look}}{}\noindent\begin{adjustbox}{max width=152mm,max totalheight=.96\textheight,center}#1\end{adjustbox}\par}}
\@ifundefined{prx}{}{\let\prx\pr}
\makeatother'''
tex=lambda s:s.replace('&','\\&').replace('%','\\%').replace('’',"'").replace('°',r'\textdegree{}').replace('×',r'$\times$').replace('^2','$^2$').replace('^x','$^x$').replace('ˣ','$^x$')
def wraps(act):
    two,three,opt=['bx','phx','wx','exwide','ext','chw'],['extfig','chwfig'],[('bfig','.36'),('phf','.34'),('fx','.33'),('wf','.33')]
    if act:two=['chw']
    return '\n'.join([r'\wrapii{%s}'%x for x in two]+[r'\wrapiii{%s}'%x for x in three]+[r'\wrapo{%s}{%s}'%x for x in opt])
def run(t,wide,OUT,T):
    id=t['id'];i=T.index(t);nx=T[i+1] if i+1<len(T) and T[i+1]['course']==t['course'] else None;s=(B/t['src']).read_text();pre=''
    m=re.search(r'\\input\{(exams/[a-z]+/[a-z]+)(\.sty)?\}',s)
    if m:pre=(B/(m[1]+(m[2] or '.tex'))).read_text();s=s.replace(m[0],'')
    ren=lambda x:re.sub(r'\\exw(?![a-z])',r'\\chw',re.sub(r'\\exwfig(?![a-z])',r'\\chwfig',x))
    if '\\exw' in pre:pre,s=ren(pre),ren(s)
    s=re.sub(r'\\topic\s*\{[^}]*\}','\\\\topic{%s}'%t['label'],s,count=1)
    (OUT/f'{id}.pre.tex').write_text(pre);(OUT/f'{id}.body.tex').write_text(s);foot=f'{t["book"]}, topic {t["label"]}, pages {t["a"]} to {t["b"]}'
    d=(r'\documentclass[12pt]{article}\newcommand{\edition}{us}\usepackage{adjustbox}\usepackage{exams/exams}\input{'+str(OUT/f'{id}.pre')+'}'+wide+r'\usepackage{slides/slides}'+WRAP.replace('%WRAPS%',wraps('act.sty' in (m[0] if m else '')))
       +r'\newcommand{\coverline}{'+f'{t["book"]}, topic {t["label"]}'+r'}\newcommand{\footline}{'+foot+r'}\newcommand{\nextline}{'+(f'Next: {nx["label"]} {tex(nx["title"])}' if nx else 'You have reached the end of the lessons. Take a practice test next.')+r'}'
       +(r'\renewcommand{\deckbrand}{LIFE Academy}' if t['area']=='Science' else '')+r'\begin{document}\input{'+str(OUT/f'{id}.body')+r'}\finish\end{document}')
    (OUT/f'{id}.tex').write_text(d)
    subprocess.run(['pdflatex','-interaction=nonstopmode','-file-line-error',f'-output-directory={OUT}',str(OUT/f'{id}.tex')],cwd=B,capture_output=True)
    log=(OUT/f'{id}.log').read_text(errors='replace') if (OUT/f'{id}.log').exists() else '';bad=re.findall(r'^\S+:\d+: .*|^! .*',log,re.M);w=[float(x) for x in re.findall(r'Overfull \\hbox \(([\d.]+)pt',log) if float(x)>17];shr=re.findall(r'SHRUNK.*',log)
    pg=re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',str(OUT/f'{id}.pdf')],capture_output=True,text=True).stdout)
    for e in('aux','out','ans','tex','toc','log','pre.tex','body.tex'):(OUT/f'{id}.{e}').unlink(missing_ok=True)
    return id,int(pg[1]) if pg else 0,bad[:3],w,shr
# The reading and English lessons of the SAT and the ACT are passages, so they have no deck.
deck=lambda t:not(t['course'] in('sat','act') and (t['course']=='sat' and t['ch']>10 or 'act.sty' in (B/t['src']).read_text()))
def best(a):
    t,OUT,T=a;r=run(t,'',OUT,T);k=0
    for j in(1,2):
        if not r[3]:break
        q=run(t,WIDE[j],OUT,T)
        if sum(q[3])<sum(r[3])-1:r,k=q,j
        else:r=run(t,WIDE[k],OUT,T)
    return r
if __name__=='__main__':
    H=pathlib.Path(sys.argv[1]).resolve();OUT=H/'slides';OUT.mkdir(exist_ok=True,parents=True);T=json.load(open(H/'exam-topics.json'));A=sys.argv[2:]
    T_=[t for t in T if deck(t)]
    want=[t for t in T_ if 'all' in A or t['id'] in A or t['id'].split('-')[0] in A]
    with ThreadPoolExecutor(4) as p:
        n=0
        for r in p.map(best,[(t,OUT,T) for t in want]):
            n+=r[1]
            if r[2]:(OUT/f'{r[0]}.pdf').unlink(missing_ok=True) # no deck is better than a broken one
            if r[2] or r[3] or r[4] or not r[1]:print(*r,flush=True)
    print(len(want),'decks',n,'slides')
