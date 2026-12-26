"""Writes book.json, contents.tsv, openers.tex, exam.tex, formulas.tex of the three calculus books from one place. python3 exams/checks/calculus_books.py"""
import os,json
R_=os.path.dirname(os.path.abspath(__file__))+'/../../'
P=[l.rstrip('\n').split('\t') for l in open(R_+'exams/calculus/PLAN.tsv')][1:]
CH={1:'Limits and Continuity',2:'The Derivative',3:'Chain Rule, Implicit and Inverse Functions',4:'Rates of Change at Work',5:'Studying Functions',6:'Integrals',7:'Differential Equations',8:'Applications of the Integral',9:'Parametric, Polar, Vector',10:'Series'}
OP={1:('magnifying-glass-tilted-left,person-running,bridge-at-night','What happens when you get closer and closer, but never arrive?',"About 450 BC Zeno of Elea, in the south of Italy, asked how a runner can finish. First he must run half of the way, then half of the rest, again and again.",r'\textbf{Engineers, programmers and scientists} use limits to say how close is close enough.'),
2:('rocket,automobile,stopwatch','How fast is it going at this very moment?',"In 1687 Isaac Newton's great book was printed in London. It explained falling things and planets with one set of laws of motion.",r'\textbf{Pilots, doctors and economists} read the speed of a change, not only the number.'),
3:('gear,bicycle,mechanical-arm','How does a change travel through a chain of causes?',"In 1736 Leonhard Euler, then in Saint Petersburg, printed a book on motion that used calculus in place of drawings.",r'\textbf{Machine builders, chemists and computer scientists} join many small rates into one.'),
4:('water-wave,ladder,oncoming-police-car','How fast does the water rise, and how soon does the car stop?',r"\'Emilie du Ch\^atelet of France translated Newton's great book into French. The full translation was printed in 1759.",r'\textbf{Nurses, drivers and water engineers} use rates with units every day.'),
5:('mountain,trophy,chart-increasing','Where is the highest point, and how do you prove it?',"In 1962 Katherine Johnson checked the computer's numbers for John Glenn's flight around the Earth.",r'\textbf{Designers, farmers and shop owners} look for the greatest or the least value.'),
6:('water-wave,classical-building,bar-chart','How do you add up something that never stops changing?',"A papyrus from Egypt, about 1850 BC, gives the right rule for the volume of a pyramid with its top cut off.",r'\textbf{Power companies, banks and doctors} add up changing amounts with integrals.'),
7:('seedling,microscope,thermometer','If you know how it changes, can you know what comes next?',"In 1798 Thomas Malthus of England wrote that a population can grow by the same factor again and again, while food grows more slowly.",r'\textbf{Biologists, engineers and weather scientists} write how a thing changes, and then solve for the thing.'),
8:('bucket,potted-plant,building-construction','How much does a strange shape hold?',"Around 500 AD Zu Geng of China found the volume of a ball. He compared thin slices of two solids.",r'\textbf{Potters, builders and shipping companies} need areas and volumes of curved shapes.'),
9:('satellite,sailboat,ferris-wheel','How do you describe a path that crosses itself?',"In 1694 Jacob Bernoulli of Switzerland wrote about a curve that looks like the number 8 on its side.",r'\textbf{Game makers, sailors and robot builders} describe a path with time.'),
10:('laptop,telescope,puzzle-piece','Can you add numbers forever and get an answer?',"About 1400 Madhava of Kerala, in the south of India, found a sum without end that gives $\\pi$.",r'\textbf{Programmers, physicists and engineers} use a few terms of a series in place of a hard function.')}
OP['c7']=('bucket,seedling,bank','How much, how far, and how long until it doubles?',OP[8][2],r'\textbf{Biologists, builders and bankers} use integrals and growth laws.')
B={'ap-calculus-ab':dict(k='AB',t='Calculus AB',s='for the AP exam',ch=[1,2,3,4,5,6,7,8],ic=['chart-increasing','rocket','water-wave','bucket','mountain','stopwatch']),
'ap-calculus-bc':dict(k='BC',t='Calculus BC',s='for the AP exam',ch=list(range(1,11)),ic=['chart-increasing','rocket','satellite','ferris-wheel','telescope','laptop']),
'clep-calculus':dict(k='CLEP',t='Calculus',s='for the CLEP exam',ch=[1,2,3,4,5,6,'c7'],ic=['chart-increasing','rocket','water-wave','automobile','mountain','bank'])}
W={'AB':['10 to 15\\%','10 to 15\\%','5 to 10\\%','10 to 15\\%','15 to 20\\%','15 to 20\\%','5 to 10\\%','10 to 15\\%'],'BC':['5 to 10\\%','5 to 10\\%','5 to 10\\%','5 to 10\\%','10 to 15\\%','15 to 20\\%','5 to 10\\%','5 to 10\\%','10 to 15\\%','15 to 20\\%'],'CLEP':['about 10\\%','about 13\\%','about 12\\%','about 10\\%','about 15\\%','about 25\\%','about 15\\%']}
def tb(h,rows,spec):return '{\\renewcommand{\\arraystretch}{1.25}\\begin{tabular}{@{}%s@{}}\\toprule\n%s\\\\\\midrule\n%s\\\\\\bottomrule\\end{tabular}}'%(spec,h,'\\\\\n'.join(rows))
c_='>{\\centering\\arraybackslash}'
FO=r'''\input{exams/calculus/tools}\backpart{Formulas and Facts}
No formula sheet is given in the exam. Learn these by heart.\par
\begin{multicols}{2}\raggedcolumns\raggedright\small\setlength{\parskip}{5pt}\setlength{\parindent}{0pt}
\fsub{Limits}
$\lm{x}{0}\frac{\sin x}{x}=1$ \qquad $\lm{x}{0}\frac{1-\cos x}{x}=0$

$f$ is continuous at $c$: $\lm{x}{c}f(x)=f(c)$

$f'(a)=\lm{h}{0}\frac{f(a+h)-f(a)}{h}=\lm{x}{a}\frac{f(x)-f(a)}{x-a}$

L'Hospital, for $\frac00$ or $\frac\infty\infty$: \; $\lim\frac fg=\lim\frac{f'}{g'}$

\fsub{Derivatives}
$(x^n)'=nx^{n-1}$ \qquad $(fg)'=f'g+fg'$

$\left(\frac fg\right)'=\frac{f'g-fg'}{g^2}$ \qquad $\big(f(g(x))\big)'=f'(g(x))\,g'(x)$

$(\sin x)'=\cos x$ \qquad $(\cos x)'=-\sin x$

$(\tan x)'=\sec^2x$ \qquad $(\cot x)'=-\csc^2x$

$(\sec x)'=\sec x\tan x$ \; $(\csc x)'=-\csc x\cot x$

$(e^x)'=e^x$ \qquad $(a^x)'=a^x\ln a$

$(\ln x)'=\frac1x$ \qquad $(\log_ax)'=\frac{1}{x\ln a}$

$(\arcsin x)'=\frac{1}{\sqrt{1-x^2}}$ \qquad $(\arctan x)'=\frac{1}{1+x^2}$

$(f^{-1})'(b)=\frac{1}{f'(a)}$, \; where $f(a)=b$

\fsub{Theorems}
IVT: $f$ continuous on $[a,b]$, $d$ between $f(a)$ and $f(b)$: there is a $c$ with $f(c)=d$.

EVT: $f$ continuous on $[a,b]$: $f$ has an absolute maximum and minimum there.

MVT: $f$ continuous on $[a,b]$ and differentiable on $(a,b)$: there is a $c$ in $(a,b)$ with $f'(c)=\frac{f(b)-f(a)}{b-a}$.

\fsub{Graphs}
$f'>0$: $f$ increasing. $f'<0$: $f$ decreasing.

$f'$ changes from $+$ to $-$: relative maximum. From $-$ to $+$: relative minimum.

$f''>0$: concave up. $f''<0$: concave down. $f''$ changes sign: point of inflection.

$f'(c)=0$ and $f''(c)<0$: relative maximum. $f'(c)=0$ and $f''(c)>0$: relative minimum.

Tangent line: $y=f(a)+f'(a)(x-a)$

\fsub{Integrals}
$\int x^n\,dx=\frac{x^{n+1}}{n+1}+C$ \; ($n\ne-1$)

$\int\frac{dx}{x}=\ln|x|+C$ \qquad $\int e^x\,dx=e^x+C$

$\int a^x\,dx=\frac{a^x}{\ln a}+C$

$\int\sin x\,dx=-\cos x+C$ \; $\int\cos x\,dx=\sin x+C$

$\int\sec^2x\,dx=\tan x+C$

$\int\tan x\,dx=-\ln|\cos x|+C$

$\int\frac{dx}{a^2+x^2}=\frac1a\arctan\frac xa+C$

$\int\frac{dx}{\sqrt{a^2-x^2}}=\arcsin\frac xa+C$

$\dint_a^bf'(x)\,dx=f(b)-f(a)$

$\frac{d}{dx}\dint_a^{g(x)}f(t)\,dt=f(g(x))\,g'(x)$

$\dint_a^bf(x)\,dx=\lm{n}{\infty}\displaystyle\sum_{k=1}^nf\left(a+k\,\Delta x\right)\Delta x$, \; $\Delta x=\frac{b-a}{n}$

Trapezoid: width times $\frac{f(\text{left})+f(\text{right})}{2}$
%BCINT
\fsub{Applications}
Average value: $\frac{1}{b-a}\dint_a^bf(x)\,dx$

Motion: $v=x'$, \; $a=v'$, \; speed $=|v|$

Position: $x(b)=x(a)+\dint_a^bv\,dt$

Total distance: $\dint_a^b|v(t)|\,dt$

$y'=ky$ gives $y=y_0e^{kt}$

Area: $\dint_a^b(\text{top}-\text{bottom})\,dx$ or $\dint_c^d(\text{right}-\text{left})\,dy$
%APVOL
%BCEND
\end{multicols}
'''
VOL=r'''
Cross sections: $V=\dint_a^bA(x)\,dx$

Discs: $V=\pi\dint_a^br^2\,dx$

Washers: $V=\pi\dint_a^b(R^2-r^2)\,dx$

Half circle with diameter $s$: $\frac\pi8s^2$. Equilateral triangle: $\frac{\sqrt3}{4}s^2$
'''
BCI=r'''
Parts: $\int u\,dv=uv-\int v\,du$

Improper: $\dint_a^\infty f(x)\,dx=\lm{b}{\infty}\dint_a^bf(x)\,dx$
'''
BCE=r'''
Euler's method: $y_{\text{new}}=y+\Delta x\cdot y'(x,y)$

Logistic: $\frac{dP}{dt}=kP\left(1-\frac PM\right)$; limit $M$; fastest at $P=\frac M2$

Arc length: $\dint_a^b\sqrt{1+(f'(x))^2}\,dx$

\fsub{Parametric, vector, polar}
$\frac{dy}{dx}=\frac{y'(t)}{x'(t)}$ \qquad $\frac{d^2y}{dx^2}=\frac{\frac{d}{dt}\left(\frac{dy}{dx}\right)}{x'(t)}$

Speed: $\sqrt{(x'(t))^2+(y'(t))^2}$

Length or distance: $\dint_a^b\sqrt{(x')^2+(y')^2}\,dt$

$x=r\cos\theta$, \; $y=r\sin\theta$, \; $r^2=x^2+y^2$

Polar area: $\frac12\dint_\alpha^\beta r^2\,d\theta$ \; or \; $\frac12\dint_\alpha^\beta\left(R^2-r^2\right)d\theta$

\fsub{Series}
Geometric: $\displaystyle\sum_{n=0}^\infty ar^n=\frac{a}{1-r}$ for $|r|<1$

nth term test: $a_n\not\to0$: the series diverges.

$p$-series $\sum\frac{1}{n^p}$: converges for $p>1$ only

Ratio test: $L=\lim\left|\frac{a_{n+1}}{a_n}\right|$; $L<1$ converges, $L>1$ diverges

Alternating error: $|S-S_n|\le a_{n+1}$

Lagrange error: $\frac{M\,|x-c|^{n+1}}{(n+1)!}$, \; $M\ge|f^{(n+1)}|$

Taylor: $\displaystyle\sum_{n=0}^\infty\frac{f^{(n)}(c)}{n!}(x-c)^n$

$e^x=1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\cdots$, \; all $x$

$\sin x=x-\frac{x^3}{3!}+\frac{x^5}{5!}-\cdots$, \; all $x$

$\cos x=1-\frac{x^2}{2!}+\frac{x^4}{4!}-\cdots$, \; all $x$

$\frac{1}{1-x}=1+x+x^2+x^3+\cdots$, \; $|x|<1$
'''
for b,d in B.items():
    k=d['k'];D=R_+'exams/books/'+b+'/';os.makedirs(D,exist_ok=True)
    json.dump({'brand':'COUNTING TO CALCULUS','title':d['t'],'sub':'Practice and full tests '+d['s'],'icons':d['ic']},open(D+'book.json','w'))
    con=[];op=[];pl=[];tot=0
    for i,c in enumerate(d['ch'],1):
        cap=c=='c7';ti='Applications of the Integral' if cap else CH[c]
        tp=[t for t in P if k in t[2].split() and (t[0][:2] in('07','08') if cap else int(t[0][:2])==c)]
        ep={'AB':'%02d-99.tex'%(0 if cap else c),'CLEP':'07-99c.tex' if cap else '%02d-99c.tex'%(0 if cap else c),'BC':('%02d-99b.tex' if c in(6,7,8) else '%02d-99.tex')%(0 if cap else c)}[k]
        con+=['#\t'+ti]+['exams/calculus/%s.tex'%t[0] for t in tp]+['exams/calculus/'+ep]
        o=OP[c];op.append('\\opener{%d}{%s}{%s}{%s}{%s}'%(i,*o));n=len(tp)+2;tot+=n;pl.append(f'{i}&{ti}&{W[k][i-1]}&{n}')
    open(D+'contents.tsv','w').write('\n'.join(con)+'\n');open(D+'openers.tex','w').write('\n'.join(op)+'\n')
    if k!='CLEP':
        s=r'''\fronthead{The Exam at a Glance}
The exam is taken on a computer in the Bluebook app. For the written questions you read on the screen and write your answers by hand on paper. The whole exam takes 3 hours and 10 minutes.

\vspace{4pt}'''+tb('\\textbf{Part}&\\textbf{Questions}&\\textbf{Minutes}&\\textbf{Calculator}',['Multiple choice, Part A&29&62&not allowed','Multiple choice, Part B&13&38&graphing calculator needed','Written questions, Part A&2&30&graphing calculator needed','Written questions, Part B&4&60&not allowed'],f'p{{2.1in}}{c_}p{{.8in}}{c_}p{{.8in}}p{{2.3in}}')+r'''

\vspace{4pt}The 42 multiple choice questions are 50\% of the exam. Each has 4 choices. The 6 written questions are 50\%. A wrong answer costs nothing, so answer every question. Angles are in radians. $\ln x$ means the logarithm with base $e$.
\fsub{What the calculator must do for you}
\begin{enumerate}[leftmargin=1.6em,itemsep=2pt]\item Draw a graph in a window you choose.\item Find zeros and intersections.\item Find the value of a derivative at a point.\item Find the value of a definite integral.\end{enumerate}
In this book the sign {\sffamily\bfseries\scriptsize\colorbox{navy}{\color{white}CALCULATOR}} shows each problem that needs one. Solve all others without it. Write the set-up first, then the calculator value with three decimal places.
\fsub{Six kinds of written question to practice}
'''+tb('\\textbf{Kind}&\\textbf{Calculator}&\\textbf{Learn it in}',['A rate that enters and a rate that leaves&yes&Topic 8.3']+(['Motion in the plane, or a polar region&yes&Topics 9.4, 9.7, 9.8'] if k=='BC' else ['Motion on a line, or area and volume&yes&Topics 4.2, 8.2, 8.4 to 8.9'])+['A table of values&no&Topics 2.3, 5.1, 6.2',"The graph of $f'$, or a function defined by an integral&no&Topics 5.6, 6.6",'A differential equation&no&'+('Topics 7.2 to 7.7' if k=='BC' else 'Topics 7.2 to 7.5')]+(['A series&no&Topics 10.8 to 10.12'] if k=='BC' else ['A curve given by an equation, or related rates&no&Topics 3.3, 4.3, 4.4, 5.9']),'p{3.2in}p{.9in}p{2in}')+r'''
\clearpage\fsub{What the exam covers, and a study plan}
The chapters of this book are the '''+('ten' if k=='BC' else 'eight')+r''' units of the course. The share is the share of the multiple choice questions. A day is about one hour. One topic a day, one day for the Mixed Review, one day for the Exam Practice.

'''
    else:
        s=r'''\fronthead{The Exam at a Glance}
'''+tb('\\textbf{Section}&\\textbf{Questions}&\\textbf{Minutes}&\\textbf{Calculator}',['Section 1&about 27&50&not allowed','Section 2&about 17&40&online graphing calculator (TI-84 Plus CE)'],f'p{{1.4in}}{c_}p{{.9in}}{c_}p{{.8in}}p{{2.9in}}')+r'''

\vspace{4pt}The exam has 44 questions and takes about 90 minutes, all on a computer. Most have five choices. For a few, you type a number. The calculator of Section 2 is on the screen. It cannot do algebra for you. About half of the questions are routine: use a rule you know. The other half ask you to understand an idea, or to join two ideas. Answer every question. Angles are in radians. $\ln x$ means the logarithm with base $e$.
\fsub{What the calculator does for you}
\begin{enumerate}[leftmargin=1.6em,itemsep=2pt]\item Draw a graph in a window you choose.\item Find zeros, intersections, a maximum or a minimum.\item Make a table of values.\item Find the value of a definite integral.\end{enumerate}
In this book the sign {\sffamily\bfseries\scriptsize\colorbox{navy}{\color{white}CALCULATOR}} shows each problem that needs one. Solve all others without it.
\fsub{What the exam covers}
'''+tb('\\textbf{Part}&\\textbf{Share}&\\textbf{Where to study it}',['Limits&10\\%&Chapter 1','Derivatives&50\\%&Chapters 2 to 5','Integrals&40\\%&Chapters 6 and 7'],f'p{{2in}}{c_}p{{.8in}}p{{3.1in}}')+r'''
\clearpage\fsub{A study plan}
The share of each chapter is our own estimate. A day is about one hour. One topic a day, one day for the Mixed Review, one day for the Exam Practice.

'''
    s+='\\vspace{4pt}'+tb('&\\textbf{Chapter}&\\textbf{Share}&\\textbf{Days}',pl[:-1]+[pl[-1]+'\\\\\\midrule\n&All&100\\%&'+str(tot)],f'rp{{3.6in}}{c_}p{{1.1in}}{c_}p{{.6in}}')+'\n\n\\vspace{6pt}Add '+('two' if k=='CLEP' else 'four')+' days for the two practice tests. If you have less time, take Practice Test 1 and study only the topics you missed.\n'
    open(D+'exam.tex','w').write(s)
    f=FO.replace('%BCINT',BCI if k=='BC' else '').replace('%APVOL',VOL if k!='CLEP' else '').replace('%BCEND',BCE if k=='BC' else '')
    if k=='BC':f=f.replace('\\fsub{Integrals}','\\columnbreak\\fsub{Integrals}',1).replace('\\fsub{Series}','\\columnbreak\\fsub{Series}',1)
    if k=='CLEP':f=f.replace('No formula sheet is given in the exam. ','')
    open(D+'formulas.tex','w').write(f)
    print(b,len(d['ch']),'chapters',len([l for l in con if l[0]!='#'])-len(d['ch']),'topics')
