# Daily warm-up sheets: 30 facts to a page, with the answers after them.  python3 back/warmups.py > back/warmups.tex
import random
random.seed(1202)
def uniq(gen,n=30):
    s=[];seen=set()
    while len(s)<n:
        q,a=gen()
        if q not in seen: seen.add(q);s.append((q,a))
    return s
R=random.randint
def c(n): return f'{n:,}'.replace(',','{,}')
def add(lo,hi,lo2=None,hi2=None):
    def g(): a=R(lo,hi);b=R(lo2 or lo,hi2 or hi);return (f'{c(a)}+{c(b)}',a+b)
    return g
def sub(lo,hi):
    def g(): a=R(lo,hi);b=R(lo,hi);return (f'{c(a+b)}-{c(a)}',b)
    return g
def subb(lo,hi):
    def g():
        a,b=sorted((R(lo,hi),R(lo,hi)),reverse=True)
        return (f'{c(a)}-{c(b)}',a-b) if a>b else g()
    return g
def mul(A,B):
    def g(): a=random.choice(A);b=random.choice(B);return (f'{c(a)}\\times {c(b)}',a*b)
    return g
def div(A,B):
    def g(): a=random.choice(A);b=random.choice(B);return (f'{c(a*b)}\\div {a}',b)
    return g
def mix(*gs):
    k=[0]
    def g(): k[0]+=1;return gs[k[0]%len(gs)]()
    return g
def neg(n): return f'({n})' if n<0 else str(n)
def ints():
    a,b=R(-12,12),R(-12,12);o=random.choice('+-x')
    if a==0 or b==0:return ints()
    return (f'{a}{"+" if o=="+" else "-" if o=="-" else chr(92)+"times "}{neg(b)}',a+b if o=='+' else a-b if o=='-' else a*b)
def idiv():
    a=R(2,12)*random.choice((-1,1));b=R(2,12)*random.choice((-1,1));return (f'{a*b}\\div {neg(a)}',b)
def sq():
    k=R(0,3)
    if k<2: n=R(2,20);return (f'{n}^2',n*n)
    if k==2: n=R(2,20);return (f'\\sqrt{{{n*n}}}',n)
    n=R(2,6);return (f'{n}^3',n**3)
r=lambda a,b:list(range(a,b+1))
S=[('Addition facts','add',uniq(add(1,10))),('Addition facts to 24','add',uniq(add(3,12))),('Subtraction facts','sub',uniq(sub(1,10))),('Subtraction facts to 24','sub',uniq(sub(3,12))),
('Addition and subtraction, mixed','mix',uniq(mix(add(3,12),sub(3,12)))),
('Times tables: 2, 5 and 10','mul',uniq(mul([2,5,10],r(1,12)))),('Times tables: 3, 4 and 6','mul',uniq(mul([3,4,6],r(2,12)))),('Times tables: 7, 8 and 9','mul',uniq(mul([7,8,9],r(2,12)))),('Times tables: 11 and 12, with the rest','mul',uniq(mul([6,7,8,9,11,12],r(3,12)))),
('Division: by 2, 3, 4, 5 and 10','div',uniq(div([2,3,4,5,10],r(2,12)))),('Division: by 6, 7, 8 and 9','div',uniq(div([6,7,8,9],r(2,12)))),('Division: by 11 and 12, with the rest','div',uniq(div([6,7,8,9,11,12],r(3,12)))),
('Multiplication and division, mixed','mix',uniq(mix(mul(r(3,12),r(3,12)),div(r(3,12),r(3,12))))),
('Two-digit addition','add',uniq(add(12,89))),('Two-digit subtraction','sub',uniq(subb(11,99))),('Three-digit addition and subtraction','mix',uniq(mix(add(105,899),subb(105,999)))),
('One digit times two digits','mul',uniq(mul(r(3,9),r(12,49)))),('Division with two-digit answers','div',uniq(div(r(3,9),r(12,49)))),
('Adding, subtracting and multiplying integers','mix',uniq(ints)),('Dividing integers','mix',uniq(idiv)),('Squares, cubes and square roots','mix',uniq(sq)),
('All four operations','mix',uniq(mix(add(12,89),subb(12,99),mul(r(3,12),r(3,12)),div(r(3,12),r(3,12)))))]
for _,_,p in S:                       # check every answer again from the printed question
    for q,a in p:
        import re
        e=q.replace('{,}','').replace('\\times','*').replace('\\div','/').replace('^','**');e=re.sub(r'\\sqrt\{(\d+)\}',r'\1**.5',e)
        assert abs(eval(e)-a)<1e-9,(q,a)
print(r'''\backpart{Daily Warm-Up}
Do one sheet before each lesson, the way a basketball player shoots free throws before a game. Each sheet has 30 problems.
\begin{enumerate}[leftmargin=1.6em,itemsep=4pt]
\item Copy the page, or write the answers on paper, so that you can use the sheet again.
\item Set a timer. Write your time and your score.
\item Check your answers on the pages after the last sheet. Fix each mistake and say the fact aloud.
\item Do the same sheet again another day. Try to beat your own time, not someone else's.
\end{enumerate}
\textbf{Goal:} at least 28 right out of 30. Then make it faster: 5 minutes, then 3, then 2. Sheets 14 to 22 take longer. If a sheet is hard, go back one sheet. There is no hurry.
\par\vspace{8pt}\begin{center}\renewcommand{\arraystretch}{1.3}\setlength{\tabcolsep}{4pt}\begin{tabular}{|c|l|c|l|}\hline\rowcolor{tint}\textbf{Sheet}&\textbf{Facts}&\textbf{Sheet}&\textbf{Facts}\\\hline''')
h=len(S)//2
for i in range(h): print(f'{i+1}&\\small {S[i][0]}&{i+1+h}&\\small {S[i+h][0]}\\\\\\hline')
print(r'\end{tabular}\end{center}')
for i,(t,_,p) in enumerate(S,1):
    print(f'\\sheet{{{i}}}{{{t}}}{{%')
    for k in range(10): print('&'.join(f'\\wq{{{k+1+10*j}}}{{{p[k+10*j][0]}}}' for j in range(3))+r'\\')
    print('}')
print(r'\backsub{Warm-Up Answers}{\small\raggedright\begin{multicols}{2}')
for i,(t,_,p) in enumerate(S,1): print(f'\\par\\noindent\\begin{{minipage}}{{\\linewidth}}\\raggedright{{\\sffamily\\bfseries\\color{{navy}}Sheet {i}\\par}}'+' '.join(f'\\mbox{{{{\\sffamily\\bfseries\\tiny\\color{{side}}{k}.}}~${c(a)}$}}\\hspace{{5pt}}' for k,(q,a) in enumerate(p,1))+r'\end{minipage}\par\vspace{5pt}')
print(r'\end{multicols}}')
