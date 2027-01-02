"""python3 handbook/make.py : writes handbook/handbook.tex (the Handbook) and handbook/notes.tex (read-aloud notes for recording).
Run from books/clear-edition, then ./build.sh handbook/handbook.tex is not needed: this script builds both into out/."""
import re,glob,os,subprocess,collections
from concurrent.futures import ThreadPoolExecutor
VT={1:'Foundations of Arithmetic and Prealgebra',2:"Algebra 1 and 2",3:'Precalculus and Geometry'}
def title(big,sub,l1,l2):return r'''\documentclass[11pt,twoside]{article}
\usepackage{ctc}
\hypersetup{pdftitle={%s},pdfauthor={Amos Tarfa}}
\newcommand{\hvol}[2]{\clearpage\thispagestyle{empty}\renewcommand{\chapname}{}\renewcommand{\topicname}{}\phantomsection\addcontentsline{toc}{part}{Volume #1\quad #2}\vspace*{2.6in}{\sffamily\color{navy}{\Large\bfseries\color{orange}VOLUME #1\par}\vspace{10pt}{\fontsize{30}{36}\selectfont\bfseries\raggedright #2\par}\vspace{16pt}\hrule height 1.4pt}\clearpage}
\newcommand{\hchap}[1]{\room{22\baselineskip}\renewcommand{\chapname}{#1}\phantomsection\addcontentsline{toc}{section}{#1}\vspace{18pt}{\sffamily\large\bfseries\color{orange}#1\par}\nobreak\vspace{-6pt}\nobreak}
\begin{document}
\begin{titlepage}\sffamily\color{navy}\vspace*{1.6in}
{\large\bfseries\color{orange}COUNTING TO CALCULUS\par}\vspace{14pt}
{\fontsize{32}{39}\selectfont\bfseries\raggedright %s\par}\vspace{16pt}
{\Large %s\par}\vspace{26pt}{\color{navy}\hrule height 1.4pt}\vspace{26pt}
{\large %s\par}\vspace{8pt}{\large\color{side}%s\par}
\vfill{\Large\bfseries Amos Tarfa\par}\vspace{6pt}{\small\color{side}CountingToCalculus.org\par}
\end{titlepage}\pagenumbering{roman}
'''%(big,big,sub,l1,l2)
HEAD=r'{\sffamily\bfseries\LARGE\color{navy}%s\par}\vspace{3pt}{\color{navy}\hrule height 1.2pt}\vspace{10pt}'+'\n'
TOC=r'\clearpage\renewcommand{\topicname}{Contents}'+HEAD%'Contents'+r'\makeatletter\renewcommand{\tableofcontents}{\@starttoc{toc}}\makeatother\setcounter{tocdepth}{2}{\small\begin{multicols}{2}\raggedright\tableofcontents\end{multicols}}\clearpage\pagenumbering{arabic}'+'\n'
def walk():
    for v in VT:
        ch=None
        for f in sorted(glob.glob(f'vol{v}/[0-9]*.tex')):
            s=open(f).read();m=re.search(r'\\chap(?:\[([^\]]*)\])?\{([^}]*)\}\{([^}]*)\}',s)
            if m:ch=(m[1]+' ' if m[1] else '')+f'Chapter {m[2]}: {m[3]}'
            k=os.path.basename(f)[:-4]
            if os.path.exists(f'history/vol{v}/{k}.tex'):
                t=re.search(r'\\entry\{([^}]*)\}\{(.*)\}',open(f'history/vol{v}/{k}.tex').read());yield v,ch,k,t[1],t[2]
H=title('Handbook of the History and Applications of Mathematics','From counting to calculus, topic by topic','The story behind every lesson. The people. Where it is used today.','Companion to Counting to Calculus, Volumes 1, 2 and 3')
H+=r'\renewcommand{\topicname}{How to use this book}'+HEAD%'How to use this book'+r'''Every lesson in the \emph{Counting to Calculus} textbooks has one entry here, with the same number and the same title. The textbook gives you a short note. This book gives you the rest of the story.
\begin{description}[leftmargin=1.2em,itemsep=6pt,font=\normalfont\bfseries\color{navy}]
\item[The story] Where the idea came from and what problem people were trying to solve.
\item[People to know] Who they were, when they lived and what they did.
\item[Where it is used] The same math at work today, with real numbers.
\item[Try this] A small task to do with a pencil, at home or in class.
\item[Sources] Where to read more.
\end{description}
\vspace{6pt}{\sffamily\bfseries\color{orange}Three ways to use it\par}\vspace{4pt}
\begin{enumerate}[leftmargin=1.6em,itemsep=6pt]
\item \textbf{Teachers:} tell the story in the first two minutes of the lesson. Then teach the math.
\item \textbf{Families:} read one entry together after dinner and do the \emph{Try this} task.
\item \textbf{Students:} pick one person from each chapter and write five sentences about the problem that person wanted to solve.
\end{enumerate}
\vspace{6pt}{\sffamily\bfseries\color{orange}A note on dates and credit\par}\vspace{4pt}
Many ideas were found more than once, in more than one place. Old dates are often uncertain, so we write ``about''. When historians disagree, or when a famous story may not be true, the entry says so.
'''+TOC
N=title('The Story and the Uses: Notes for Recording','One short note for every lesson','Read the note, tell the story, then teach.','284 notes for Counting to Calculus, Volumes 1, 2 and 3')+TOC+r'''\renewcommand{\note}[2]{\begingroup\setlength{\parskip}{3pt}{\sffamily\bfseries\footnotesize\color{navy}THE STORY}\enspace #1\par{\sffamily\bfseries\footnotesize\color{orange}USED TODAY}\enspace #2\par\endgroup}
\newcommand{\rn}[3]{\par\vspace{13pt}\noindent\begin{minipage}{\linewidth}\phantomsection\addcontentsline{toc}{subsection}{#1\quad #2}{\sffamily\bfseries\large\color{navy}{\color{orange}#1}\enspace #2\par}\vspace{2pt}{\color{rulec}\hrule height .6pt}\vspace{4pt}\input{history/#3.note.tex}\end{minipage}\par}
'''
pv=pc=None;n=0;IDX=collections.defaultdict(list)
SAME={'leonardo of pisa, fibonacci':'Fibonacci (Leonardo of Pisa)','leonardo of pisa, called fibonacci':'Fibonacci (Leonardo of Pisa)','fibonacci':'Fibonacci (Leonardo of Pisa)','claudius ptolemy':'Ptolemy','ptolemy':'Ptolemy','bhaskara':'Bhaskara II'}
for v,ch,k,num,t in walk():
    if v!=pv:
        x='\\hvol{%d}{%s}\n'%(v,VT[v]);H+=x;N+=x;pv=v
    if ch!=pc:
        x='\\hchap{%s}\n'%ch;H+=x;N+=x;pc=ch
    H+=f'\\input{{history/vol{v}/{k}.tex}}\n';N+=f'\\rn{{{num}}}{{{t}}}{{vol{v}/{k}}}\n';n+=1
    for m in re.finditer(r'\\item\[((?:[^\]\(]|\\\()+?)\s*\(',re.search(r'\\begin\{people\}(.*?)\\end\{people\}',open(f'history/vol{v}/{k}.tex').read(),re.S)[1]):
        a=' '.join(m[1].split());a=SAME.get(a.lower(),a)
        if not re.match(r'(The|A|An) ',a):IDX[a].append(f'{v}:{num}')
def key(a):
    b=re.sub(r"\\['`\"^~=.cvuH]\{?\\?(\w)\}?",r'\1',re.sub(r'\s*\(.*\)','',a)).replace('\\','').replace('{','').replace('}','').lower()
    b=re.split(r' of | the ',b)[0]
    b=re.sub(r'\b(al|ibn|i+|iv)[- ]','',b) if ' ' not in b else b
    return b.split()[-1] if not b.endswith((' i',' ii',' iii')) else b.split()[0]
H+=r'\clearpage\renewcommand{\chapname}{}\renewcommand{\topicname}{People in this book}\phantomsection\addcontentsline{toc}{section}{People in this book}'+HEAD%'People in this book'+'The number before the colon is the volume. The number after it is the entry.\\par\\vspace{6pt}{\\small\\begin{multicols}{2}\\raggedright\n'+''.join(f'\\noindent\\hangindent=1em {a}\\enspace {{\\color{{side}}{", ".join(IDX[a])}}}\\par\n' for a in sorted(IDX,key=lambda a:(key(a),a)))+'\\end{multicols}}\n'
open('handbook/handbook.tex','w').write(H+'\\end{document}\n');open('handbook/notes.tex','w').write(N+'\\end{document}\n')
print(n,'entries,',len(IDX),'people')
def b(x):
    for _ in range(3):subprocess.run(['pdflatex','-interaction=nonstopmode','-file-line-error','-output-directory=out',f'handbook/{x}.tex'],stdout=open(f'out/{x}.txt','w'))
    s=open(f'out/{x}.txt').read();print(x,re.findall(r'^\S+:\d+:.*|^!.*',s,re.M)[:8],'overfull',len(re.findall(r'Overfull .hbox \((?:[2-9]\d|\d{3,})',s)),re.findall(r'Output written.*?pages',s,re.S))
if __name__=='__main__':
    with ThreadPoolExecutor(2) as e:list(e.map(b,['handbook','notes']))
