"""Practice papers for the Primary 1-6 book. This file holds every question and computes every answer.
python3 primary/checks/papers.py          checks that primary/exams/papers.tex is exactly what is computed here
python3 primary/checks/papers.py write    writes primary/exams/papers.tex
q(topic, words, computed answer, three wrong answers, pic=picture).  pick(topic, words, options, test): exactly one option may pass the test."""
import sys,re,os,random,math,calendar,itertools
from fractions import Fraction as F
from datetime import date,timedelta
from collections import Counter
from statistics import median
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');OUT=os.path.join(ROOT,'exams','papers.tex')
TOPICS=[l.split('\t')[0] for l in open(os.path.join(ROOT,'contents.tsv')) if re.match(r'\d+\.\d+\t',l)]
N=r'\naira{}';PI=F(22,7);out=[];state={};allt=[];npic=0
def dec(x):
    x=F(x);s=str(abs(x.numerator*10**9//x.denominator)).rjust(10,'0');assert x*10**9==int(x*10**9);s=(s[:-9]+'.'+s[-9:]).rstrip('0').rstrip('.');return('-' if x<0 else '')+(f'{int(s.split(".")[0]):,}'+('.'+s.split('.')[1] if '.' in s else ''))
def fr(x):
    if isinstance(x,str):return x
    x=F(x);neg='-' if x<0 else '';x=abs(x)
    if x.denominator==1:return f'${neg}{int(x):,}$' if neg else f'{int(x):,}'
    w,r=divmod(x.numerator,x.denominator);return f'${neg}{w or ""}\\frac{{{r}}}{{{x.denominator}}}$'
def commas(s):return re.sub(r'(?<![\d.{,])(\d{1,3}(?:,\d{3})+)(?!\d)',lambda m:m[1].replace(',','{,}'),s)
def start(name,title,intro,obj=True):
    random.seed(name);L=list(('ABCD'*13)[:50])
    while True:
        random.shuffle(L)
        if not any(L[i]==L[i+1]==L[i+2] for i in range(48)):break
    state.update(name=name,L=L,n=0,used=[]);out.append(f'\\startexam{{{name}}}\\backsub{{{title}}}{intro}\n\\begin{{multicols}}{{2}}\\raggedcolumns')
def end(n,extra=''):
    if state['used']:c=Counter(state['used']);assert set(c.values())<={12,13} and len(c)==4,c
    assert state['n']==n,(state['name'],state['n']);out.append('\\end{multicols}'+extra+'\n\\backsub{Answers: '+state['title']+'}The colored number is the topic to study again.\\par\\vspace{6pt}\\showanswers{'+state['name']+'}')
def emit(t,text,ans,pic,opts=''):
    global npic
    assert t in TOPICS,t
    state['n']+=1;allt.append(t)
    if pic:npic+=1;pic='\\par\\vspace{3pt}\\hspace*{1.9em}'+pic
    out.append(f'\\q{{{t}}}{{{commas(text)}{pic}{commas(opts)}}}{{{commas(ans)}}}')
def q(t,text,a,*w,u='',pre='',pic=''):
    f=lambda x:pre+fr(x)+u
    if not w:return emit(t,text,f(a),pic)
    assert len(w)==3;a,w=f(a),[f(x) for x in w];assert len({a,*w})==4,(text,a,w)
    k=state['L'][state['n']];o=w[:];o.insert('ABCD'.index(k),a);state['used'].append(k)
    emit(t,text,f'\\textsf{{\\textbf{{{k}}}}}\\enspace {a}',pic,'\\ppopts'+''.join('{'+x+'}' for x in o))
def pick(t,text,opts,test,pic='',f=fr):
    good=[o for o in opts if test(o)];assert len(good)==1,(text,good);q(t,text,f(good[0]),*[f(o) for o in opts if o!=good[0]],pic=pic)
def raw(n,d):return f'$\\frac{{{n}}}{{{d}}}$'
def words(n):
    o='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split();T='x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
    def h(n):
        s=[]
        if n>=100:s.append(o[n//100]+' hundred');n%=100
        if n:s.append(o[n] if n<20 else T[n//10]+('-'+o[n%10] if n%10 else ''))
        return ' and '.join(s)
    p=[]
    for v,w in((10**9,' billion'),(10**6,' million'),(1000,' thousand')):
        if n>=v:p.append(h(n//v)+w);n%=v
    if n:p.append(('and ' if n<100 and p else '')+h(n))
    return ', '.join(p).replace(', and',' and')
def roman(n):
    s=''
    for v,r in((1000,'M'),(900,'CM'),(500,'D'),(400,'CD'),(100,'C'),(90,'XC'),(50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')):
        while n>=v:s+=r;n-=v
    return s
def prime(n):return n>1 and all(n%d for d in range(2,n))
def pf(n):
    c=Counter();d=2
    while n>1:
        while n%d==0:c[d]+=1;n//=d
        d+=1
    return '$'+r'\times '.join(f'{p}^{e}' if e>1 else f'{p}' for p,e in sorted(c.items()))+'$'
def rnd(x,p):return int((F(x)/p+F(1,2))//1*p)
def digit(n,k):return int(str(n)[-k-1])*10**k
def solve(a,b,c,d):return F(d-b,a-c) # ax+b=cx+d
def hm(m):return f'{m//60} h {m%60} min' if m%60 else f'{m//60} h'
def clk(m,ap=False):h=m//60%24;return f'{(h-1)%12+1}:{m%60:02d} '+('a.m.' if h<12 else 'p.m.') if ap else f'{h:02d}:{m%60:02d}'
def two(n):return f'${n:b}_{{\\text{{two}}}}$'
# ---- pictures, drawn from the same numbers as the answers ----
def tk(b,o=''):return '\\begin{tikzpicture}[font=\\footnotesize'+(','+o if o else '')+']'+b+'\\end{tikzpicture}'
def whole(parts,top):return '\\barwhole{'+','.join(f'{l}/{{{t}}}/{c}' for l,t,c in parts)+'}{'+top+'}'
def comp(*a):return '\\barcompare'+''.join('{%s}'%x for x in a)
def rect(w,h,W,H,sc=.3,fill='sky!40'):return tk(f'\\draw[navy,thick,fill={fill}] (0,0) rectangle ({w*sc},{h*sc});\\node[below] at ({w*sc/2},0) {{{W}}};\\node[right] at ({w*sc},{h*sc/2}) {{{H}}};')
def hundred(k):return tk(f'\\foreach \\i in {{0,...,{k-1}}}{{\\pgfmathtruncatemacro{{\\c}}{{\\i/10}}\\pgfmathtruncatemacro{{\\r}}{{mod(\\i,10)}}\\fill[sky] (\\c*.24,-\\r*.24) rectangle ++(.24,-.24);}}\\draw[navy,step=.24,thin] (0,0) grid (2.4,-2.4);')
def bars(names,vals,step,sc):
    top=(max(vals)//step+1)*step;b=''.join(f'\\draw[navy!30] (0,{v*sc:.3f})--({len(vals)*.95+.2:.2f},{v*sc:.3f});\\node[left] at (0,{v*sc:.3f}) {{{v}}};' for v in range(0,top+1,step))
    b+=''.join(f'\\draw[navy,fill={["sky","sun","leaf","rose"][i%4]}] ({i*.95+.25:.2f},0) rectangle ++(.6,{v*sc:.3f});\\node[below] at ({i*.95+.55:.2f},0) {{{n}}};' for i,(n,v) in enumerate(zip(names,vals)));return tk(b+f'\\draw[navy,thick] (0,{top*sc:.3f})--(0,0)--({len(vals)*.95+.2:.2f},0);')
def line(names,vals,step,sc):
    top=(max(vals)//step+1)*step;W=len(vals)*1.0;b=''.join(f'\\draw[navy!30] (0,{v*sc:.3f})--({W},{v*sc:.3f});\\node[left] at (0,{v*sc:.3f}) {{{v}}};' for v in range(0,top+1,step))
    P=[(i+.4,v*sc) for i,v in enumerate(vals)];b+='\\draw[orange,very thick] '+'--'.join(f'({x:.2f},{y:.3f})' for x,y in P)+';'+''.join(f'\\fill[navy] ({x:.2f},{y:.3f}) circle (.07);\\node[below] at ({x:.2f},0) {{{n}}};' for (x,y),n in zip(P,names))
    return tk(b+f'\\draw[navy,thick] (0,{top*sc:.3f})--(0,0)--({W},0);')
def pie(parts):
    b='';a=90
    for i,(n,d) in enumerate(parts):
        b+=f'\\draw[navy,thick,fill={["sky","sun","leaf","rose"][i%4]}!70] (0,0)--({a}:1.25) arc[start angle={a},end angle={a-d},radius=1.25]--cycle;\\node at ({a-d/2}:.8) {{{n}}};';a-=d
    assert a==-270;return tk(b)
def table(rows,w=1.25):
    b=''
    for r,R in enumerate(rows):
        for c,v in enumerate(R):b+=f'\\draw[navy,fill={"sky!40" if r==0 or c==0 else "white"}] ({c*w:.2f},{-.5*r}) rectangle ++({w},.5);\\node at ({(c+.5)*w:.3f},{-.5*r+.25}) {{{v}}};'
    return tk(b)
def grid(rows,w=.8):
    b=''
    for r,R in enumerate(rows):
        for c,v in enumerate(R):b+=f'\\draw[navy,thick,fill={"sun!70" if v=="?" else "sky!35"}] ({c*w:.2f},{-.6*r:.1f}) rectangle ++({w},.6);\\node at ({(c+.5)*w:.3f},{-.6*r+.3:.2f}) {{{v}}};'
    return tk(b)
def mids(sets):return grid([[a,m,b] for a,b,m in sets],1.0)
def tris(sets):
    b=''
    for i,(l,r,t,m) in enumerate(sets):b+=f'\\begin{{scope}}[shift={{({i*2.3},0)}}]\\draw[navy,thick,fill=sun!35] (0,0)--(1.6,0)--(.8,1.35)--cycle;\\node[below] at (0,0) {{{l}}};\\node[below] at (1.6,0) {{{r}}};\\node[above] at (.8,1.35) {{{t}}};\\node at (.8,.42) {{{m}}};\\end{{scope}}'
    return tk(b)
def cross(sets):
    b=''
    for i,(t,l,m,r,d) in enumerate(sets):
        b+=f'\\begin{{scope}}[shift={{({i*2.3},0)}}]'+''.join(f'\\draw[navy,thick,fill={"sun!70" if (x,y)==(1,0) else "sky!35"}] ({x*.62:.2f},{y*.55:.2f}) rectangle ++(.62,.55);\\node at ({x*.62+.31:.2f},{y*.55+.275:.3f}) {{{v}}};' for x,y,v in((1,1,t),(0,0,l),(1,0,m),(2,0,r),(1,-1,d)))+'\\end{scope}'
    return tk(b)
def mach(a,ops,z):return '\\mqmach{%s}{%s}{%s}{%s}'%(a,ops[0],ops[1],z)
def tri(l,h,L,H):return tk(f'\\draw[navy,thick,fill=sky!40] (0,0)--({l},0)--({l*.35:.2f},{h})--cycle;\\draw[navy,dashed] ({l*.35:.2f},{h})--({l*.35:.2f},0) node[midway,right] {{{H}}};\\draw[navy] ({l*.35:.2f},.18)--++(.18,0)--++(0,-.18);\\node[below] at ({l/2},0) {{{L}}};')

DEFS=r"""% four choices on one line; two lines of two when they are wide
\providecommand{\ppopts}[4]{\sbox0{\textsf{A}~~#1\quad\textsf{B}~~#2\quad\textsf{C}~~#3\quad\textsf{D}~~#4}\ifdim\wd0>\dimexpr\linewidth-1.9em\relax\par\vspace{2pt}\hspace*{1.9em}\begin{tabular}[t]{@{}p{.42\linewidth}@{}p{.44\linewidth}@{}}\textsf{A}~~#1&\textsf{B}~~#2\\[2pt]\textsf{C}~~#3&\textsf{D}~~#4\end{tabular}\else\opts{#1}{#2}{#3}{#4}\fi}
\providecommand{\mqnotes}[1]{\begin{tikzpicture}[font=\sffamily\footnotesize\bfseries]\foreach \t/\k [count=\i from 0] in {#1}{\pgfmathtruncatemacro{\r}{\i/3}\pgfmathtruncatemacro{\c}{mod(\i,3)}\begin{scope}[shift={(\c*1.75,-\r*.92)}]\draw[navy,fill=\k!55,rounded corners=1.5pt] (0,0) rectangle (1.6,.76);\draw[navy!60,thin] (.07,.07) rectangle (1.53,.69);\node at (.8,.38) {\t};\end{scope}}\end{tikzpicture}}
\providecommand{\mqparts}[5][.5]{\begin{tikzpicture}[font=\small]\foreach \i in {1,...,#2}{\ifnum\i>#3\def\kk{sun!75}\else\def\kk{sky!60}\fi\draw[navy,thick,fill=\kk] ({(\i-1)*#1},0) rectangle ++(#1,.6);}\draw[navy,decorate,decoration={brace,amplitude=4pt}] (0,.68)--({#2*#1},.68) node[midway,above=4pt] {#4};\node[below] at ({#2*#1/2},-.02) {#5};\end{tikzpicture}}
\providecommand{\mqbal}[5][x]{\begin{tikzpicture}[font=\small\itshape]\draw[navy,line width=2pt] (-2.1,0)--(2.1,0);\draw[navy,fill=orange!35] (0,0)--(-.32,-.75)--(.32,-.75)--cycle;\fill[navy] (0,0) circle (.07);\foreach \s/\b/\o in {-1/#2/#3,1/#4/#5}{\pgfmathtruncatemacro{\q}{\o==0?0:(\o-1)/4+1}\pgfmathsetmacro{\w}{\b*.52+(\b*\o>0?.12:0)+\q*.25}\begin{scope}[shift={({\s*1.55-\w/2},.12)}]\draw[navy,thick] ({\w/2-1.3},0)--({\w/2+1.3},0);\draw[navy,thick] ({\w/2},0)--({\w/2},-.12);\ifnum\b>0\foreach \i in {1,...,\b}{\draw[navy,fill=sun!80,rounded corners=2.5pt] ({(\i-1)*.52+.02},.02) rectangle ++(.47,.6);\node at ({(\i-1)*.52+.255},.31) {$#1$};}\fi\ifnum\o>0\foreach \i in {1,...,\o}{\pgfmathtruncatemacro{\c}{(\i-1)/4}\pgfmathtruncatemacro{\r}{mod(\i-1,4)}\draw[navy,thin,fill=sky] ({\w-\q*.25+\c*.25},{\r*.25+.02}) rectangle ++(.22,.22);}\fi\end{scope}}\end{tikzpicture}}
\providecommand{\mqmach}[4]{\begin{tikzpicture}[font=\small,>=Stealth]\node[draw=navy,circle,fill=sky!60,inner sep=2pt,minimum size=.62cm] (a) at (0,0) {#1};\node[draw=navy,thick,fill=orange!18,rounded corners=2pt,minimum height=.75cm,minimum width=.95cm] (b) at (1.35,0) {#2};\node[draw=navy,thick,fill=orange!18,rounded corners=2pt,minimum height=.75cm,minimum width=.95cm] (c) at (2.8,0) {#3};\node[draw=navy,circle,fill=sun!70,inner sep=2pt,minimum size=.62cm] (d) at (4.15,0) {#4};\draw[navy,thick,->] (a)--(b);\draw[navy,thick,->] (b)--(c);\draw[navy,thick,->] (c)--(d);\end{tikzpicture}}
\providecommand{\mqtherm}[5][3]{\begin{tikzpicture}[font=\footnotesize]\pgfmathsetmacro{\h}{#1/(#3-#2)}\pgfmathsetmacro{\v}{(#5-#2)*\h}\pgfmathtruncatemacro{\n}{(#3-#2)/#4}\fill[rose] (-.13,-.3) rectangle (.13,\v);\draw[navy,thick,fill=rose] (0,-.42) circle (.27);\fill[rose] (-.125,-.36) rectangle (.125,\v);\draw[navy,thick] (-.13,-.18)--(-.13,#1+.12) arc(180:0:.13)--(.13,-.18);\foreach \i in {0,...,\n}{\pgfmathtruncatemacro{\t}{#2+\i*#4}\draw[navy] (.13,{\i*#4*\h})--++(.16,0) node[right,font=\scriptsize] {$\t$};}\node[anchor=west] at (.28,#1+.42) {\textdegree C};\end{tikzpicture}}
\providecommand{\mqruler}[3]{\begin{tikzpicture}[font=\scriptsize]\draw[navy,fill=sun!25] (-.2,0) rectangle (#1+.3,.75);\foreach \m in {0,...,\the\numexpr#1*10\relax}{\pgfmathtruncatemacro{\k}{mod(\m,10)}\pgfmathtruncatemacro{\j}{mod(\m,5)}\ifnum\k=0\def\kk{.6pt}\else\def\kk{.2pt}\fi\draw[navy,line width=\kk] (\m*.1,.75)--++(0,{\k==0?-.3:(\j==0?-.21:-.13)});}\foreach \m in {0,...,#1}\node at (\m,.27) {\m};\draw[navy,fill=leaf] (#2,.86) rectangle (#3,1.1);\node[font=\tiny] at (#1-.5,.25) {cm};\end{tikzpicture}}
\providecommand{\mqjug}[4]{\begin{tikzpicture}[font=\footnotesize]\pgfmathtruncatemacro{\n}{#1/#2}\fill[sky!70] (0,0) rectangle (1.5,{2*#3/#1});\draw[navy,thick] (-.08,2.15)--(0,2.05)--(0,0)--(1.5,0)--(1.5,2.15);\draw[navy,thick] (0,1.6) to[out=180,in=180,looseness=1.6] (0,.6);\foreach \i in {1,...,\n}{\pgfmathtruncatemacro{\t}{\i*#2}\draw[navy] (1.5,{2*\i*#2/#1})--++(-.28,0);\node[right] at (1.52,{2*\i*#2/#1}) {\t\,#4};}\end{tikzpicture}}
\providecommand{\mqdial}[3]{\begin{tikzpicture}[font=\tiny]\draw[navy,thick,fill=white] (0,0) circle (1.3);\pgfmathtruncatemacro{\n}{#1/#2}\foreach \i in {1,...,\n}{\pgfmathtruncatemacro{\t}{mod(\i*#2,#1)}\draw[navy,thick] ({90-360*\i/\n}:1.3)--({90-360*\i/\n}:1.12);\node at ({90-360*\i/\n}:.9) {\t};}\foreach \i in {1,...,40}\draw[navy,very thin] ({9*\i}:1.3)--({9*\i}:1.21);\draw[orange,line width=1.6pt,-{Stealth}] (0,0)--({90-#3/#1*360}:.6);\fill[navy] (0,0) circle (.06);\node at (0,-.35) {\footnotesize g};\draw[navy,thick,fill=sky!50] (-.9,1.47)--(.9,1.47)--(.65,1.3)--(-.65,1.3)--cycle;\end{tikzpicture}}
\providecommand{\mqtri}[1]{\begin{tikzpicture}[x=.33cm,y=.33cm,font=\footnotesize]\xdef\bx{0}\foreach \n in {#1}{\foreach \r in {1,...,\n}{\foreach \c in {1,...,\r}{\fill[sky,draw=navy,thin] ({\bx+\c},{\n-\r}) circle (.42);}}\pgfmathtruncatemacro{\v}{\n*(\n+1)/2}\node at ({\bx+(\n+1)/2},-1.1) {\v};\pgfmathsetmacro{\nx}{\bx+\n+1}\xdef\bx{\nx}}\end{tikzpicture}}"""

out.append(r'''% Written by primary/checks/papers.py. Change the questions there, then run: python3 primary/checks/papers.py write
'''+DEFS+r'''
\backpart{Practice Papers}
These papers help you see what you know. They also show you what to study again.
\begin{enumerate}[leftmargin=1.6em,itemsep=4pt]
\item Find a quiet place. Get a pencil, a ruler and rough paper. Do not use a calculator.
\item Read each question two times. Look at the picture. Then work it out.
\item If a question is hard, put a star next to it. Go on, and come back later.
\item In Papers 1 to 3, choose A, B, C or D. Write one letter for each question.
\item Check your answers. Each answer has a topic number. Study that topic again if you missed it.
\item Try the missed questions again after one week.
\end{enumerate}
There are five sets. Papers 1, 2 and 3 have 50 questions each. Paper 4 has short answers and word problems. The last set is Quantitative Reasoning: you find the hidden rule.

\textbf{For parents.} Exams change. Ask the school for this year's instructions. The times printed here are only a guide. Let your child finish the paper first, then mark it together. Praise good working, not only right answers.''')

# =============================== PAPER 1 ===============================
state['title']='Paper 1';start('pp1','Paper 1: Objective','Fifty questions. Allow 60 minutes. Choose A, B, C or D.')
q('1.1','What number do the blocks show?',4*10+7,74,11,470,pic=r'\blocks{0}{4}{7}')
pick('1.2','Which number is even?',[37,58,41,95],lambda n:n%2==0)
q('1.4','What is the value of the 6 in 3,652,108?',digit(3652108,5),60000,6000,6000000)
q('1.6','Round 48,372 to the nearest thousand.',rnd(48372,1000),49000,48400,50000)
q('1.7','Write XLIX in ordinary numbers.',[n for n in range(1,100) if roman(n)=='XLIX'][0],69,51,59)
q('2.2','What is the missing part?',15-8,23,8,6,pic=whole([(2.4,8,'sky!60'),(2.1,'?','sun!70')],'15'))
q('2.3','Work out $4{,}768+2{,}579$.',4768+2579,6347,7337,7247)
q('2.4','Work out $8{,}003-4{,}567$.',8003-4567,4564,3546,3536)
q('2.5','How many more stickers does Ada have than Ben?',45-28,73,27,23,pic=comp('Ben',2.8,28,'Ada',4.5,45))
q('3.1','How many dots are there in all?',4*6,10,18,28,pic=r'\groups{4}{6}{sun}')
q('3.4',r'Work out $234\times 36$.',234*36,2106,8324,7424)
q('3.5','A farmer puts 100 oranges in bags of 8. How many oranges are left over?',100%8,12,2,8)
q('3.9',r'Work out $6+4\times 5-8\div 2$.',6+4*5-F(8,2),21,46,9)
pick('4.1','Which number is a multiple of 7?',[64,54,77,48],lambda n:n%7==0)
pick('4.3','Which number is prime?',[39,51,57,53],prime)
q('4.4','Find the greatest common factor (HCF) of 24 and 36.',math.gcd(24,36),6,72,4)
q('4.5','Find the least common multiple (LCM) of 6 and 8.',math.lcm(6,8),48,2,14)
q('4.8',r'What is $\sqrt{144}$?',math.isqrt(144),72,14,11)
q('5.1','What fraction of the bar is yellow?',F(3,8),F(3,5),F(5,8),F(1,3),pic=r'\fbar[4.4]{3}{8}')
q('5.2',r'Find $\frac23$ of 60.',F(2,3)*60,20,30,45)
q('5.4',r'Write $\frac{36}{48}$ in its simplest form.',F(36,48),raw(18,24),F(2,3),F(4,5))
q('5.5',r'Work out $\frac25+\frac13$.',F(2,5)+F(1,3),F(3,8),F(1,5),F(2,15))
q('5.6',r'Work out $3\frac12-1\frac34$.',F(7,2)-F(7,4),F(9,4),F(3,2),F(5,4))
q('6.1','The big square is 1 whole. What decimal is blue?',dec(F(37,100)),'3.7','0.037','0.63',pic=hundred(37))
q('6.2','Work out $3.7+2.45$.',dec(F('3.7')+F('2.45')),'5.115','2.82','5.15')
q('6.4',r'Work out $8.4\div 0.4$.',dec(F('8.4')/F('0.4')),'2.1','210','0.21')
q('7.1',r'Write 45\% as a fraction in its simplest form.',F(45,100),F(4,5),F(9,10),F(5,9))
q('7.2',r'Find 15\% of '+N+'2,400.',F(15,100)*2400,240,160,3600,pre=N)
q('8.1','Write the ratio of blue dots to yellow dots in its simplest form.',f'${F(6,9).numerator}:{F(6,9).denominator}$','$3:2$','$2:5$','$1:3$',pic=r'\cnt{6}{6}{sky}\quad\cnt{9}{9}{sun}')
q('8.3','5 pens cost '+N+'600. What do 8 pens cost?',F(600,5)*8,900,4800,1080,pre=N)
q('8.6','A bus goes 180 km in 3 hours. Find its speed.',F(180,3),540,90,177,u=' km/h')
q('9.1','How much money is this?',500+200+50+50+20,800,770,1020,pre=N,pic=r'\mqnotes{\naira500/rose,\naira200/sun,\naira50/sky,\naira50/sky,\naira20/leaf}')
q('9.2','Bola buys a ball for '+N+'1,800. She sells it for '+N+'2,250. Find her profit.',2250-1800,550,4050,350,pre=N)
q('9.4','Find the simple interest on '+N+r'5,000 at 6\% each year for 2 years.',F(5000*6*2,100),300,5600,6000,pre=N)
q('10.1',r'Find the missing number: $\square-17=25$.',25+17,8,32,43)
q('10.5','The balance is level. Each small square is 1. Find $x$.',solve(1,3,0,8),11,3,8,pic=r'\mqbal[x]{1}{3}{0}{8}')
q('10.9',r'What comes next: $3,\ 7,\ 11,\ 15,\ \ldots$?',15+4,18,20,17)
q('11.1','What temperature does it show?',f'$-3^\\circ$C',r'$3^\circ$C',r'$-2^\circ$C',r'$-4^\circ$C',pic=r'\mqtherm[3.4]{-5}{5}{1}{-3}')
q('11.4',r'Write $1011_{\text{two}}$ in base ten.',int('1011',2),13,7,22)
q('12.1','How long is the green pencil?',5-1,5,6,3,u=' cm',pic=r'\mqruler{6}{1}{5}')
q('12.3','What time is it?','4:45','5:45','9:20','4:09',pic=r'\clock[1]{4}{45}')
q('13.1','Find the perimeter of this rectangle.',2*(9+5),14,45,23,u=' cm',pic=rect(9,5,'9 cm','5 cm'))
q('13.2','A square has sides of 8 cm. Find its area.',8*8,32,16,48,u=' cm$^2$')
q('13.8','A box is 6 cm long, 4 cm wide and 3 cm high. Find its volume.',6*4*3,13,24,108,u=' cm$^3$')
q('14.1','How many lines of symmetry does this rectangle have?',2,4,1,0,pic=rect(9,5,'','')) # mirror lines: one across, one down; the diagonals fail because 9 is not 5
ang=125;q('14.5','What kind of angle is this?','obtuse' if 90<ang<180 else 0,'acute','right','reflex',pic=tk(f'\\draw[navy,very thick] (2,0)--(0,0)--({ang}:1.7);\\draw[orange,thick] (.45,0) arc(0:{ang}:.45);'))
q('14.7','Two angles of a triangle are $50^\\circ$ and $70^\\circ$. Find the third angle.',180-50-70,120,70,240,u=r'$^\circ$')
v=[8,14,6,11];q('15.1','The chart shows books read. How many more did Tue have than Wed?',v[1]-v[2],20,6,14,pic=bars(['Mon','Tue','Wed','Thu'],v,2,.14))
q('15.5','Find the mean of 6, 9, 10 and 15.',F(6+9+10+15,4),40,9,8)
q('15.7','A bag has 3 red and 5 blue balls. You take one without looking. What is the probability that it is red?',F(3,8),F(3,5),F(5,8),F(1,3))
end(50)

# =============================== PAPER 2 ===============================
state['title']='Paper 2';start('pp2','Paper 2: Objective','Fifty questions. Allow 60 minutes. Choose A, B, C or D.')
q('1.3','What number does the arrow show?',270,265,260,275,pic=tk(r'\nline[1.1]{200}{300}{20}\draw[orange,very thick,-{Stealth}] ({(270-200)/20*1.1},.8)--({(270-200)/20*1.1},.1);'))
n=7040205;q('1.5','Write in figures: '+words(n)+'.',n,7400205,740205,7040250)
q('1.6','Round 3,847,512 to the nearest hundred thousand.',rnd(3847512,10**5),3900000,3850000,4000000)
q('1.7','Write 64 in Roman numerals.',roman(64),'LXVI','XLIV','LIV')
q('2.4','A school has 12,000 seats. 7,485 are full. How many are empty?',12000-7485,5515,4615,4525)
q('2.5','Tolu and Sam have 70 cards together. Tolu has 14 more than Sam. How many does Sam have?',F(70-14,2),35,42,56,pic=comp('Sam',2.8,'?','Tolu',4.2,'? and 14'))
pick('3.2','Which one is \\emph{not} equal to 36?',[(4,9),(6,6),(3,12),(7,5)],lambda p:p[0]*p[1]!=36,f=lambda p:f'${p[0]}\\times {p[1]}$')
q('3.3',r'Work out $406\times 7$.',406*7,2882,2802,2442)
q('3.6',r'Work out $4{,}536\div 18$.',F(4536,18),232,225,262)
q('3.7','Ada has 4 times as many beads as Ben. Together they have 75. How many does Ada have?',F(75,5)*4,15,71,300,pic=tk(r'\node[left] at (0,.3) {Ben};\draw[navy,thick,fill=sky!60] (0,0) rectangle (1,.55);\node[left] at (0,-.45) {Ada};\foreach \i in {0,...,3}\draw[navy,thick,fill=sun!60] (\i,-.75) rectangle ++(1,.55);'))
pick('4.2','Which number can be divided by both 3 and 4 with no remainder?',[142,154,156,158],lambda n:n%12==0)
q('4.3','Write 84 as a product of prime factors.',pf(84),r'$2\times 3\times 7$',r'$4\times 21$',r'$2\times 3^2\times 7$')
q('4.6','One bell rings every 12 minutes. Another rings every 15 minutes. They ring together now. After how many minutes will they ring together again?',math.lcm(12,15),27,180,30)
q('4.7','Work out $3^3+4^2$.',3**3+4**2,17,25,35)
pick('5.3','Which fraction is the largest?',[F(1,2),F(3,5),F(4,7),F(5,9)],lambda x:x==max(F(1,2),F(3,5),F(4,7),F(5,9)))
q('5.5',r'Work out $\frac56-\frac38$.',F(5,6)-F(3,8),F(5,12),F(1,24),F(1,2))
q('5.7',r'Work out $\frac34\times\frac89$.',F(3,4)*F(8,9),F(11,13),F(27,32),F(1,3))
q('5.8',r'Work out $\frac45\div\frac{2}{15}$.',F(4,5)/F(2,15),F(8,75),F(1,6),3)
q('5.9',r'$\frac35$ of Ngozi\textquoteright s money is '+N+'240. How much money does she have?',F(240)/F(3,5),144,480,720,pre=N,pic=r'\mqparts[.9]{5}{3}{all the money}{the blue part is \naira240}')
q('6.3',r'Work out $0.7\times 0.06$.',dec(F('0.7')*F('0.06')),'0.42','4.2','0.0042')
q('6.5','Round 4.6372 to 2 decimal places.',dec(F(rnd(F('4.6372')*100,1),100)),'4.63','4.6','4.637')
q('7.1','Write 0.08 as a percent.',dec(F('0.08')*100)+r'\%',r'80\%',r'0.8\%',r'0.08\%')
q('7.3','A price of '+N+r'4,500 goes up by 12\%. Find the new price.',4500*F(112,100),4512,540,3960,pre=N)
q('8.2',N+'6,000 is shared in the ratio $2:3:5$. Find the largest share.',F(6000*5,10),1800,1200,3600,pre=N)
q('8.4','6 people paint a wall in 10 days. How many days will 4 people take at the same speed?',F(6*10,4),12,20,8)
q('8.5','On a map 1 cm stands for 5 km. Two towns are 7.5 cm apart on the map. How far apart are they?',dec(F('7.5')*5)+' km','12.5 km','1.5 km','35 km')
q('8.7','A car goes 100 km in 2 hours. Then it goes 140 km in 2 hours. Find its average speed.',F(100+140,2+2),120,50,70,u=' km/h')
q('9.2','A lamp costs a trader '+N+'4,000. She sells it for '+N+'3,400. Find her loss percent.',F(600*100,4000),6,18,85,u=r'\%')
q('9.3','A bag is marked '+N+r'9,000. The discount is 20\%. How much do you pay?',9000*F(80,100),1800,8980,7000,pre=N)
q('9.5','A power meter shows 2,460, then 2,535. One unit costs '+N+'60. Find the bill.',(2535-2460)*60,75,3900,152100,pre=N)
a,b=7-2,3+1;q('10.2','Make this shorter: $7a+3b-2a+b$.',f'${a}a+{b}b$','$9a+4b$','$5a+3b$','$9ab$')
q('10.3','Expand $3(2x+5)$.',f'${3*2}x+{3*5}$','$6x+5$','$5x+8$','$6x+8$')
q('10.4','Find the value of $3x^2-5$ when $x=4$.',3*4**2-5,139,19,7)
q('10.6','Solve $5x-4=2x+11$.',solve(5,-4,2,11),F(7,3),3,F(15,7))
q('10.10','The machine uses the same rule each time. Find the missing number.',7*3-2,21,17,23,pic=mach(4,(r'$\times 3$','$-2$'),4*3-2)+r'\par\vspace{4pt}\hspace*{1.9em}'+mach(7,(r'$\times 3$','$-2$'),'?'))
q('11.2','Work out $-7+12$.',-7+12,-5,19,-19)
q('11.3',r'Work out $-48\div 6$.',F(-48,6),8,-42,-6)
q('11.4','Write 26 in base two.',two(26),two(22),two(25),two(28))
q('12.2','How much water is in the jug?',300,3,200,350,u=' mL',pic=r'\mqjug{500}{100}{300}{mL}')
q('12.4','A film starts at 10:25 and ends at 13:10. How long is it?',hm(13*60+10-10*60-25),'3 h 15 min','3 h 45 min','2 h 85 min')
q('13.3','Find the area of the triangle.',F(10*6,2),60,16,32,u=' cm$^2$',pic=tri(4,2.4,'10 cm','6 cm'))
q('13.5','Find the area of this shape.',8*3+4*3,48,33,28,u=' cm$^2$',pic=tk(r'\draw[navy,thick,fill=leaf!40] (0,0)--(3.2,0)--(3.2,1.2)--(1.6,1.2)--(1.6,2.4)--(0,2.4)--cycle;\node[below] at (1.6,0) {8 cm};\node[right] at (3.2,.6) {3 cm};\node[left] at (0,1.2) {6 cm};\node[above] at (.8,2.4) {4 cm};'))
q('13.6',r'The radius of a circle is 21 cm. Find its circumference. Use $\pi=\frac{22}{7}$.',2*PI*21,66,1386,264,u=' cm')
q('14.2','How many edges does a cube have?',len([1 for p,r in itertools.combinations(itertools.product((0,1),repeat=3),2) if sum(x!=y for x,y in zip(p,r))==1]),6,8,24)
q('14.6','The two angles are on a straight line. Find $x$.',180-125,65,235,125,u=r'$^\circ$',pic=tk(r'\draw[navy,very thick] (-2,0)--(2,0) (0,0)--(55:1.6);\draw[orange,thick] (.5,0) arc(0:55:.5) (55:.38) arc(55:180:.38);\node at (27:.8) {$x$};\node at (118:.75) {$125^\circ$};'))
q('14.9','Find the length of the longest side.',math.isqrt(6*6+8*8),14,48,12,u=' cm',pic=tk(r'\draw[navy,thick,fill=sun!40] (0,0)--(2.8,0)--(0,2.1)--cycle;\draw[navy] (0,.2)--(.2,.2)--(.2,0);\node[below] at (1.4,0) {8 cm};\node[left] at (0,1.05) {6 cm};\node at (1.65,1.25) {?};'))
q('14.10','What are the coordinates of $P$?','$(3,-2)$','$(-2,3)$','$(3,2)$','$(-3,-2)$',pic=tk(r'\draw[navy!25,step=.4] (-1.6,-1.2) grid (1.6,1.2);\draw[navy,thick,<->,>=Stealth] (-1.85,0)--(1.85,0) node[right] {$x$};\draw[navy,thick,<->,>=Stealth] (0,-1.45)--(0,1.45) node[above] {$y$};\foreach \i in {-3,-1,1,3}\node[below,font=\tiny] at (\i*.4,0) {$\i$};\foreach \i in {-2,2}\node[left,font=\tiny] at (0,\i*.4) {$\i$};\fill[rose,draw=navy] (3*.4,-2*.4) circle (.09) node[right,black] {$P$};'))
D=[('bus',90),('walk',150),('car',120)];q('15.4','60 children were asked how they come to school. The bus part is a right angle. How many come by bus?',F(90,360)*60,90,20,30,pic=pie(D))
q('15.6','Find the median of 7, 3, 9, 4 and 12.',median([7,3,9,4,12]),9,8,4)
q('15.8','You toss two coins. What is the probability of two heads?',F([a+b for a in 'HT' for b in 'HT'].count('HH'),4),F(1,2),F(1,3),F(3,4))
end(50)

# =============================== PAPER 3 ===============================
state['title']='Paper 3';start('pp3','Paper 3: Objective','Fifty questions. Allow 60 minutes. Choose A, B, C or D.')
q('1.2','Add all the odd numbers between 10 and 20.',sum(range(11,20,2)),60,64,85)
q('1.4','What is the value of the 4 in 7,400,215,000?',digit(7400215000,8),40000000,4000000,4000000000)
q('2.2',r'Find the missing number: $\square+38=50+17$.',50+17-38,12,67,105)
q('3.8','A shop has 24 boxes of 36 pencils. They are shared equally by 32 classes. How many does each class get?',F(24*36,32),864,28,24)
q('3.9',r'Work out $48\div(6+2)\times 3-5$.',F(48,6+2)*3-5,-3,19,25)
q('4.2',r'The number $45\square 2$ can be divided by 9. Which digit goes in the box?',[d for d in range(10) if (4502+10*d)%9==0][0],2,5,9)
q('4.4','Find the HCF of 48, 72 and 120.',math.gcd(48,72,120),12,720,8)
q('4.5','Find the LCM of 12, 18 and 20.',math.lcm(12,18,20),360,60,2)
q('4.8',r'Work out $\sqrt[3]{216}+\sqrt{81}$.',round(216**(1/3))+math.isqrt(81),81,33,17);assert 6**3==216
q('5.4',r'Write $4\frac37$ as an improper fraction.',raw(4*7+3,7),raw(12,7),raw(43,7),raw(19,7))
q('5.6',r'Work out $2\frac23+1\frac34$.',F(8,3)+F(7,4),F(41,12),F(25,7),F(47,12))
q('5.7',r'Work out $2\frac14\times 1\frac13$.',F(9,4)*F(4,3),F(25,12),F(27,16),4)
q('5.9',r'Musa spends $\frac14$ of his money. Then he spends $\frac13$ of the rest. He has '+N+'900 left. How much did he have at first?',F(900)/(F(3,4)*F(2,3)),1350,2700,3600,pre=N,pic=r'\mqparts[1.2]{4}{2}{all the money}{\naira900 is the blue part}')
q('5.10',r'Work out $\frac12+\frac34\times\frac23$.',F(1,2)+F(3,4)*F(2,3),F(5,6),F(3,4),F(1,2))
q('6.2','What is the value of the 7?',dec(F(7,100)),'0.7','7','0.007',pic=r'\pvchart{ones,tenths,hund.,thou.}{4,5,7,3}')
q('6.4',r'Work out $1.44\div 0.12$.',dec(F('1.44')/F('0.12')),'1.2','0.12','120')
q('6.5','Round 0.060482 to 3 significant figures.',dec(F(rnd(F('0.060482')*10000,1),10000)),'0.060','0.06048','0.061')
q('7.2','What percent of 80 is 28?',F(28*100,80),28,F(57,2),52,u=r'\%')
q('7.3','A class grows from 250 to 300 pupils. Find the percent increase.',F(50*100,250),50,F(50,3),25,u=r'\%')
q('7.4','A price of '+N+r'20,000 goes up by 10\%. Then the new price goes down by 10\%. What is the price now?',20000*F(110,100)*F(90,100),20000,22000,19000,pre=N)
r=F(40,120);q('8.1','Write the ratio 40 minutes to 2 hours in its simplest form.',f'${r.numerator}:{r.denominator}$','$20:1$','$3:1$','$2:3$')
O=[('250 g',250,500),('400 g',400,760),('1 kg',1000,1850),('750 g',750,1440)];best=min(O,key=lambda o:F(o[2],o[1]))
q('8.4','Which bag of rice costs the least for each gram?',*[f'{o[0]} at {N}{o[2]:,}' for o in [best]+[o for o in O if o!=best]])
q('8.5','One dollar costs '+N+'1,500. How many dollars do you get for '+N+'42,000?',F(42000,1500),63,280,35,pre=r'\$')
q('8.6','How long does it take to go 210 km at 84 km/h?',hm(int(F(210,84)*60)),'2 h 50 min','2 h 5 min','3 h')
q('9.2','A shoe is sold for '+N+r'6,900. The profit is 15\%. Find the cost price.',F(6900*100,115),5865,1035,7935,pre=N)
q('9.3',r'An agent gets 4\% commission. He sells goods for '+N+'350,000. Find his commission.',F(4*350000,100),1400,87500,140000,pre=N)
q('9.4',N+'8,000 earns '+N+'1,200 simple interest in 3 years. Find the rate for each year.',F(100*1200,8000*3),15,F(20,3),4,u=r'\%')
q('9.6','Mrs. Obi earns '+N+'60,000. The bar shows her plan. How much does she save?',60000*(1-F(1,2)-F(1,4)),20000,30000,45000,pre=N,pic=whole([(2.4,'food','sky!60'),(1.2,'rent','leaf!60'),(1.2,'save','sun!70')],r'\naira60{,}000'))
g=math.gcd(12,18);q('10.3','Factorize $12x+18$. Take out the greatest common factor.',f'${g}({12//g}x+{18//g})$','$3(4x+6)$','$6(2x+18)$','$2(6x+9)$')
q('10.6','Solve $3(x-2)=15$.',solve(3,-6,0,15),F(17,3),5,3)
q('10.7',r'Solve $\frac{x}{4}=\frac{15}{20}$.',F(15*4,20),5,12,60)
q('10.8','Two brothers are 41 years old together. One is 7 years older. How old is the older brother?',F(41+7,2),17,27,34,pic=comp('younger',2.55,'$x$','older',3.6,'$x$ and 7'))
S=[5,9,13,17];assert [4*n+1 for n in(1,2,3,4)]==S;q('10.9',r'Find the rule for term number $n$: $5,\ 9,\ 13,\ 17,\ \ldots$','$4n+1$','$5n$','$n+4$','$4n+5$')
q('11.3',r'Work out $(-2)\times(-3)\times(-4)$.',-2*-3*-4,24,-9,-20)
q('12.1','Write 3 m 8 cm in centimeters.',3*100+8,38,380,3008,u=' cm')
q('12.3','How many days are there from 18 March to 5 April? Do not count 18 March.',(date(2026,4,5)-date(2026,3,18)).days,17,19,13)
q('12.4','A bus leaves at the time on this clock, in the afternoon. The trip takes 1 h 45 min. When does it arrive?',clk(14*60+30+105),'15:75','04:15','16:45',pic=r'\clock[1]{2}{30}')
q('13.4','Find the area of this trapezoid.',F((8+14)*5,2),110,70,560,u=' cm$^2$',pic=tk(r'\draw[navy,thick,fill=sky!40] (0,0)--(4.2,0)--(3.4,1.5)--(1,1.5)--cycle;\draw[navy,dashed] (1,1.5)--(1,0) node[midway,right] {5 cm};\node[below] at (2.1,0) {14 cm};\node[above] at (2.2,1.5) {8 cm};'))
q('13.7',r'The radius of a circle is 14 cm. Find its area. Use $\pi=\frac{22}{7}$.',PI*14**2,88,308,2464,u=' cm$^2$')
q('13.8','A tank is 50 cm by 40 cm by 30 cm. How many liters does it hold? Use 1 L $=1{,}000$ cm$^3$.',F(50*40*30,1000),6,600,120,u=' L')
q('13.9',r'A cylinder has radius 7 cm and height 10 cm. Find its volume. Use $\pi=\frac{22}{7}$.',PI*49*10,440,220,3080,u=' cm$^3$')
q('13.10','A cube has edges of 5 cm. Find its surface area.',6*5**2,125,25,100,u=' cm$^2$')
C=['north','northeast','east','southeast','south','southwest','west','northwest'];q('14.4','You face north. You turn $135^\\circ$ clockwise. Which way do you face now?',C[135//45],'southwest','east','northwest',pic=tk(''.join(f'\\draw[navy,thick,->,>=Stealth] (0,0)--({90-45*i}:{1 if i%2==0 else .75});' for i in range(8))+r'\node[above] at (0,1) {N};\node[right] at (1,0) {E};\node[below] at (0,-1) {S};\node[left] at (-1,0) {W};'))
q('14.7','The two marked sides are equal. Find $x$.',180-2*70,70,110,55,u=r'$^\circ$',pic=tk(r'\draw[navy,thick,fill=leaf!35] (0,0)--(1.7,0)--(.85,2.335)--cycle;\draw[navy,thick] (.32,1.22)--(.53,1.12) (1.38,1.22)--(1.17,1.12);\node at (.45,.19) {$70^\circ$};\node at (.85,1.72) {$x$};'))
q('14.8','Find the sum of the angles inside a pentagon.',(5-2)*180,360,720,900,u=r'$^\circ$',pic=tk(r'\draw[navy,thick,fill=sun!40] (90:1)--(162:1)--(234:1)--(306:1)--(18:1)--cycle;'))
# lines through the top corner to a base cut into 3 parts: every pair of the 4 lines makes one triangle
q('14.11','How many triangles can you see? Count big ones too.',math.comb(4,2),3,4,5,pic=tk(r'\draw[navy,thick,fill=sky!30] (0,0)--(3.6,0)--(1.8,1.8)--cycle;\draw[navy,thick] (1.8,1.8)--(1.2,0) (1.8,1.8)--(2.4,0);'))
T=[['','walk','bus','total'],['boys',12,8,20],['girls',9,'?',26]];q('15.2','Find the missing number in the table.',26-9,35,18,16,pic=table(T))
v=[10,25,20,40,35];q('15.3','The graph shows cups sold. Between which two days did sales go up the most?','Wed and Thu','Mon and Tue','Tue and Wed','Thu and Fri',pic=line(['Mon','Tue','Wed','Thu','Fri'],v,10,.045));d=[b-a for a,b in zip(v,v[1:])];assert d.index(max(d))==2 and d.count(max(d))==1
q('15.5','The mean of four numbers is 12. Three of them are 9, 11 and 15. Find the fourth.',4*12-9-11-15,12,35,F(35,3))
q('15.8','30 children were asked about music ($M$) and sport ($S$). How many like both?',30-11-9-4,20,24,14,pic=tk(r'\draw[navy,thick] (-2,-1.1) rectangle (2.6,1.25);\draw[navy,thick,fill=sky,fill opacity=.45] (-.3,0) circle (.95);\draw[navy,thick,fill=sun,fill opacity=.45] (.9,0) circle (.95);\node at (-.75,0) {11};\node at (1.35,0) {9};\node at (.3,0) {?};\node at (2.3,-.85) {4};\node at (-1.4,.8) {$M$};\node at (2.1,.8) {$S$};'))
end(50)

# =============================== PAPER 4 ===============================
state['title']='Paper 4';start('pp4','Paper 4: Short Answers and Word Problems','Section A has 30 questions. Section B has 5 problems in steps. Allow 75 minutes. Show your working on paper.\\par\\vspace{4pt}{\\sffamily\\bfseries\\color{navy}Section A}')
q('2.1','Work out $46+27-18$.',46+27-18)
n=2015040;q('1.5',f'Write {n:,} in words.',words(n))
L=[3052,3502,3205,3520];q('1.3','Write from smallest to largest: '+', '.join(f'{x:,}' for x in L)+'.',', '.join(f'{x:,}' for x in sorted(L)))
q('1.6','Round 27,651 to the nearest hundred.',rnd(27651,100))
q('3.6',r'Work out $3{,}458\div 13$.',F(3458,13))
q('4.1','Write all the factors of 28.',', '.join(str(d) for d in range(1,29) if 28%d==0))
q('4.7',r'Work out $2^5-3^2$.',2**5-3**2)
q('5.3','What fraction does the arrow show? Use the simplest form.',F(6,8),pic=tk(r'\draw[navy,thick] (0,0)--(4.8,0);\foreach \i in {0,...,8}\draw[navy,thick] (\i*.6,.1)--++(0,-.2);\node[below] at (0,-.1) {0};\node[below] at (4.8,-.1) {1};\draw[orange,very thick,-{Stealth}] (6*.6,.8)--(6*.6,.12);'))
q('5.8',r'Work out $1\frac12\div\frac34$.',F(3,2)/F(3,4))
q('5.10',r'Work out $\left(\frac23-\frac14\right)\times\frac65$.',(F(2,3)-F(1,4))*F(6,5))
q('6.3',r'Work out $2.5\times 1.4$.',dec(F('2.5')*F('1.4')))
q('6.1',r'Write $\frac{7}{20}$ as a decimal.',dec(F(7,20)))
q('7.1','What percent of this bar is yellow?',F(2*100,5),u=r'\%',pic=r'\fbar[4]{2}{5}')
q('7.4',r'About how much is 19\% of '+N+r'4,980? Use 20\% of '+N+'5,000.',F(20*5000,100),pre=N)
q('8.2','Share 72 mangoes in the ratio $4:5$. Write both shares.',f'{F(72*4,9)} and {F(72*5,9)}')
q('8.3','A tap fills 45 liters in 3 minutes. How many liters does it fill in 8 minutes?',F(45,3)*8,u=' L')
q('8.7','Change 72 km/h to meters per second.',F(72*1000,3600),u=' m/s')
q('9.1','Find the change from '+N+'1,000 for 3 pens at '+N+'180 each.',1000-3*180,pre=N)
q('9.5','A phone: deposit '+N+'10,000, then 6 payments of '+N+'7,500. Find the total paid.',10000+6*7500,pre=N)
q('10.2','Write with letters: 5 more than 3 times $n$.','$3n+5$');assert 3*4+5==17
q('10.5','The balance is level. Each small square is 1. Find $x$.',solve(3,0,0,12),pic=r'\mqbal[x]{3}{0}{0}{12}')
q('11.1','Write from smallest to largest: $3,\\ -5,\\ 0,\\ -1$.','$'+r',\ '.join(map(str,sorted([3,-5,0,-1])))+'$')
q('11.4','Add in base two: $101_{\\text{two}}+110_{\\text{two}}$.',two(0b101+0b110))
q('12.2','Read the scale.',700,u=' g',pic=r'\mqdial{1000}{100}{700}')
q('13.1','A square field has a perimeter of 260 m. How long is each side?',F(260,4),u=' m')
q('13.7',r'This is a quarter of a circle with radius 7 cm. Find its area. Use $\pi=\frac{22}{7}$.',dec(PI*49/4),u=' cm$^2$',pic=tk(r'\draw[navy,thick,fill=rose!50] (0,0)--(1.8,0) arc(0:90:1.8)--cycle;\draw[navy] (.2,0)--(.2,.2)--(0,.2);\node[below] at (.9,0) {7 cm};'))
q('14.3','Which two lines are parallel?','$a$ and $c$',pic=tk(r'\foreach \x/\n in {0/a,2.6/c}\draw[navy,very thick] (\x,0)--++(.6,1.4) node[above] {$\n$};\draw[navy,very thick] (1.9,0)--++(-.5,1.4) node[above] {$b$};\draw[navy,very thick] (3.9,.2)--++(1.2,1.0) node[above] {$d$};')) # slopes a 1.4/.6, b -1.4/.5, c 1.4/.6, d 1/1.2
q('14.6','Three angles meet at a point. Two are $130^\\circ$ and $95^\\circ$. Find the third.',360-130-95,u=r'$^\circ$')
S=[4,7,4,9,6];q('15.6','Find the mode and the range of 4, 7, 4, 9 and 6.',f'mode {Counter(S).most_common(1)[0][0]}, range {max(S)-min(S)}')
q('15.7','You roll a fair number cube with faces 1 to 6. What is the probability of a number greater than 4?',F(sum(n>4 for n in range(1,7)),6))
assert state['n']==30
out.append('\\end{multicols}\\par\\vspace{8pt}{\\sffamily\\bfseries\\color{navy}Section B: word problems in steps}\\par')
def w(t,text,*parts,pic=''):
    global npic
    assert t in TOPICS;state['n']+=1;allt.append(t)
    if pic:npic+=1;pic='\\par\\vspace{4pt}\\hspace*{1.9em}'+pic
    L='abcd';body=''.join(f'\\par\\hspace*{{1.9em}}({L[i]})~{p[0]}' for i,p in enumerate(parts))
    out.append(f'\\q{{{t}}}{{{commas(text)}{pic}{commas(body)}\\par\\vspace{{52pt}}}}{{{commas(" ".join(f"({L[i]})~{p[1]}" for i,p in enumerate(parts)))}}}')
c=40*350;s=36*450;w('9.2','A trader buys 40 pineapples at '+N+'350 each. 4 go bad. She sells the rest at '+N+'450 each.',('How much does she pay for all of them?',f'{N}{c:,}'),('How many does she sell?',40-4),('How much does she get?',f'{N}{s:,}'),('Is it a profit or a loss? How much?',f'profit of {N}{s-c:,}'));assert s>c
A=12*8;w('13.5','A garden is 12 m long and 8 m wide. A path 1 m wide goes all round the inside of the garden, next to the fence. The rest is grass.',('Find the area of the garden.',f'{A} m$^2$'),('How long and how wide is the grass?',f'{12-2} m and {8-2} m'),('Find the area of the path.',f'{A-10*6} m$^2$'),pic=tk(r'\draw[navy,thick,fill=sun!50] (0,0) rectangle (4.2,2.8);\draw[navy,fill=leaf!60] (.35,.35) rectangle (3.85,2.45);\node at (2.1,1.4) {grass};\node[below] at (2.1,0) {12 m};\node[right] at (4.2,1.4) {8 m};'))
t1=F(150,60);w('8.6','A car leaves Ibadan at 08:30. It goes 150 km at 60 km/h. Then it stops for 20 minutes.',('How long is the drive?',hm(int(t1*60))),('At what time does the drive end?',clk(8*60+30+int(t1*60))),('At what time is the stop over?',clk(8*60+30+int(t1*60)+20)))
b=F(900,3+2);w('10.8','A book costs $x$ naira. A bag costs 3 times as much. A pen costs '+N+'100. One book, one bag and one pen cost '+N+'900 together.',('Write an equation.','$x+3x+100=900$'),('Solve it. What does the book cost?',f'{N}{solve(4,100,0,900)}'),('What does the bag cost?',f'{N}{3*solve(4,100,0,900)}'))
v=[12,18,9,15,21];w('15.5','The chart shows cups of zobo sold in 5 days.',('How many cups were sold in all?',sum(v)),('Find the mean for each day.',fr(F(sum(v),5))),('On which days were more than the mean sold?',' and '.join(d for d,x in zip(['Tue','Fri'],[18,21]) if x>F(sum(v),5))),pic=bars(['Mon','Tue','Wed','Thu','Fri'],v,3,.1));assert [i for i,x in enumerate(v) if x>15]==[1,4]
assert state['n']==35
out.append('\\backsub{Answers: Paper 4}The colored number is the topic to study again.\\par\\vspace{6pt}\\showanswers{pp4}')

# ========================= QUANTITATIVE REASONING =========================
state['title']='Quantitative Reasoning';start('ppq','Quantitative Reasoning','Thirty puzzles. Allow 40 minutes. In each puzzle find the hidden rule. Test it on every example. Then find the missing number.')
def fits(f,ex,*q_):
    for e in ex:assert f(*e[:-1])==e[-1],e
    return f(*q_)
def seqq(t,s,nxt,rule,pic=''):q(t,'What comes next? $'+r',\ '.join(map(str,s))+r',\ \ldots$',fr(nxt)+' ('+rule+')')
def ap(s):d={b-a for a,b in zip(s,s[1:])};assert len(d)==1;return s[-1]+d.pop()
def gp(s):d={F(b,a) for a,b in zip(s,s[1:])};assert len(d)==1;return s[-1]*d.pop()
s=[6,13,20,27];seqq('10.9',s,ap(s),'add 7');s=[90,81,72,63];seqq('10.9',s,ap(s),'take away 9')
s=[3,6,12,24];seqq('10.9',s,gp(s),r'$\times 2$');s=[2,3,5,8,12];assert [b-a for a,b in zip(s,s[1:])]==[1,2,3,4];seqq('10.9',s,12+5,'the jump grows by 1')
s=[1,4,9,16,25];assert s==[n*n for n in range(1,6)];seqq('4.7',s,36,'square numbers');s=[3,4,7,11,18];assert all(s[i]+s[i+1]==s[i+2] for i in range(3));seqq('10.9',s,11+18,'add the last two')
q('10.9','How many dots come next?',5*6//2,pic=r'\mqtri{1,2,3,4}')
q('10.9','Small sticks make squares in a row. How many sticks make 6 squares?',3*6+1,pic=tk(''.join(f'\\begin{{scope}}[shift={{({x},0)}}]\\foreach \\i in {{1,...,{k}}}\\draw[navy,very thick] (\\i*.5-.5,0) rectangle ++(.5,.5);\\node[below] at ({k*.25},0) {{{3*k+1}}};\\end{{scope}}' for k,x in((1,0),(2,1.0),(3,2.5)))))
def M(rule,ex,x,f,t='10.10'):
    z=fits(f,ex,*x);rows=[(a,b,m) for a,b,m in ex]+[(x[0],x[1],'?')];q(t,'Find the missing middle number.',fr(z)+' ('+rule+')',pic=mids(rows))
M('add the outside numbers',[(4,9,13),(7,8,15)],(16,5),lambda a,b:a+b)
M('multiply the outside numbers',[(3,8,24),(6,5,30)],(9,7),lambda a,b:a*b)
M('add, then double',[(2,5,14),(6,1,14)],(8,4),lambda a,b:2*(a+b))
M('first times itself, take away the second',[(5,3,22),(4,6,10)],(7,9),lambda a,b:a*a-b)
M('add, then divide by 2',[(6,10,8),(3,9,6)],(14,20),lambda a,b:F(a+b,2))
def TR(rule,ex,x,f):z=fits(f,ex,*x);q('10.10','Find the missing number.',fr(z)+' ('+rule+')',pic=tris([e for e in ex]+[(*x,'?')]))
TR('add the three corners',[(2,3,4,9),(5,1,6,12)],(7,8,3),lambda l,r,t:l+r+t)
TR('multiply the bottom two, add the top',[(2,3,5,11),(4,2,1,9)],(5,6,4),lambda l,r,t:l*r+t)
TR('multiply the bottom two, divide by the top',[(4,6,3,8),(5,8,4,10)],(9,4,6),lambda l,r,t:F(l*r,t))
def MC(ex,x,ops,f,back=False):
    assert all(f(a)==b for a,b in ex);z=f(x);q('10.10','The rule is the same each time. Find the missing number.',fr(z),pic=r'\par\vspace{4pt}\hspace*{1.9em}'.join([mach(a,('?','?'),b) for a,b in ex]+[mach(x,('?','?'),'?')]));out[-1]=out[-1][:-1]+f' ({ops})}}'
MC([(1,5),(2,8),(5,17)],9,r'$\times 3$, then $+2$',lambda n:3*n+2)
MC([(3,5),(4,7),(10,19)],12,r'$\times 2$, then $-1$',lambda n:2*n-1)
MC([(6,4),(10,6),(16,9)],24,r'$\div 2$, then $+1$',lambda n:F(n,2)+1)
f=lambda t,l,r,d:t+l+r+d;ex=[(2,3,4,1,10),(5,2,6,7,20)];z=fits(f,ex,8,3,9,4)
q('10.10','Find the missing middle number.',fr(z)+' (add the four outside numbers)',pic=cross([(e[0],e[1],e[4],e[2],e[3]) for e in ex]+[(8,3,'?',9,4)]))
f=lambda t,l,r,d:t*d-l-r;ex=[(4,3,2,5,15),(6,1,4,3,13)];z=fits(f,ex,7,5,6,4)
q('10.10','Find the missing middle number. Try: top times bottom, then take away both sides.',fr(z),pic=cross([(e[0],e[1],e[4],e[2],e[3]) for e in ex]+[(7,5,'?',6,4)]))
G=[[8,1,6],[3,5,7],[4,9,2]]
def magic(G):s=sum(G[0]);assert all(sum(r)==s for r in G+[list(c) for c in zip(*G)]) and sum(G[i][i] for i in range(3))==s==sum(G[i][2-i] for i in range(3));return s
s=magic(G);H=[r[:] for r in G];H[2][1]='?';q('10.10',f'Every row, column and corner line adds to {s}. Find the missing number.',s-4-2,pic=grid(H))
G=[[2*x+1 for x in r] for r in G];s=magic(G);H=[r[:] for r in G];H[1][1]='?';q('10.10','Every row, column and corner line adds to the same total. Find the missing number.',s-G[1][0]-G[1][2],pic=grid(H))
R=[[2,5,10],[4,3,12],[6,7,'?']];assert all(a*b==c for a,b,c in R[:2]);q('10.10','The rule is the same in each row. Find the missing number.',f'{6*7} (multiply the first two)',pic=grid(R))
U=['red','red','blue','yellow'];K={'red':'rose','blue':'sky','yellow':'sun'}
q('10.9','The beads go on in the same way. What color is bead 30?',U[29%4],pic=tk(''.join(f'\\draw[navy,fill={K[U[i%4]]}] ({i*.55:.2f},0) circle (.23);\\node[font=\\scriptsize] at ({i*.55:.2f},0) {{{i+1}}};' for i in range(12))))
q('10.10',r"$\triangle$ means ``multiply the two, then add 1''. So $3\triangle 4=13$. Find $6\triangle 7$.",fits(lambda a,b:a*b+1,[(3,4,13)],6,7))
q('10.10',r'$5\star 2=8$, $\ 8\star 3=13$, $\ 9\star 4=14$. Find $10\star 6$.',fr(fits(lambda a,b:2*a-b,[(5,2,8),(8,3,13),(9,4,14)],10,6))+' (double the first, take away the second)')
ci=r'\tikz[baseline=-.1cm]\draw[navy,thick,fill=sun!70] (0,0) circle (.2);';sqr=r'\tikz[baseline=.1cm]\draw[navy,thick,fill=sky!60] (0,0) rectangle (.38,.38);'
c=F(12,2);q('10.1','Each shape stands for one number. What is the blue square?',fr(15-c)+f' (the circle is {c})',pic=f'{ci} $+$ {ci} $=12$\\qquad {ci} $+$ {sqr} $=15$')
code=lambda x:sum(ord(k)-64 for k in x);assert code('CAB')==6 and code('ACE')==9;q('10.10','In a code, A is 1, B is 2, C is 3, and so on. CAB gives 6. ACE gives 9. What does BED give?',code('BED'))
P=[(4,12),(6,8),(3,'?')];assert 4*12==6*8;q('4.1','Look at numbers on opposite sides of the wheel. Find the missing number.',fr(F(48,3))+' (opposite numbers multiply to 48)',pic=tk(''.join(f'\\draw[navy!50] ({90-60*i}:1)--({270-60*i}:1);' for i in range(3))+''.join(f'\\node[draw=navy,thick,circle,fill={"sun!70" if v=="?" else "sky!40"},minimum size=.62cm,inner sep=1pt] at ({90-60*i+180*j}:1.1) {{{v}}};' for i,pr in enumerate(P) for j,v in enumerate(pr))))
end(30)
# ---- whole-book checks, then write or compare ----
missing=[t for t in TOPICS if t not in allt];assert not missing,missing
text='\n'.join(out)+'\n'
assert not re.search(r'\b(just|easy|easily|simple|simply|bet|dice|die|lottery|beer|wine|gun)\b',text.replace('simple interest',''),re.I),re.search(r'\b(just|easy|easily|simple|simply|bet|dice|die|lottery|beer|wine|gun)\b',text.replace('simple interest',''),re.I)
if sys.argv[1:]==['write']:os.makedirs(os.path.dirname(OUT),exist_ok=True);open(OUT,'w').write(text)
assert open(OUT).read()==text,'papers.tex is not what papers.py computes: run papers.py write'
print('papers ok:',len(allt),'questions,',npic,'with a picture,',len(set(allt)),'of',len(TOPICS),'topics')
