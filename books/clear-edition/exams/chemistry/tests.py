#!/usr/bin/env python3
"""exams/chemistry/tests.py ap|clep : exams/chemistry/BOOK/test1.tex, test2.tex -> check, mix, number -> exams/books/BOOK-chemistry/tests.tex"""
import sys,re,os,random,subprocess,io,contextlib
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../..');sys.path[:0]=['exams/checks','exams/chemistry']
import tool;from chem import *
import chem
k=sys.argv[1];num={};c=t=0
for L in open(f'exams/books/{k}-chemistry/contents.tsv'):
    if L[0]=='#':c+=1;t=0
    elif '99.tex' not in L:t+=1;num[os.path.basename(L.strip())[:5]]=f'{c}.{t}'
from collections import Counter
P=[]
for i in(1,2):
    s=open(f'exams/chemistry/{k}/test{i}.tex').read();s,py=s.split('%%py\n');chem._txt=s.replace('{,}','').replace('\\,','').replace(' ','');chem._file=f'{k} test {i}';chem._n=0
    exec(py,dict(vars(chem)));e=equations(s);mc,*w=s.split('\n---\n');q=mc.strip().split('\n');assert all(x.startswith('\\q{') for x in q)
    R=random.Random(f'{k}{i}');R.shuffle(q)
    ids=[x[3:8] for x in q];print(k,i,len(q),'MC',(w[0].count('\n\\q{')+w[0].startswith('\\q{') if w else 0),'written',chem._n,'numbers',e,'equations',sorted(Counter(num[x].split('.')[0] for x in ids).items(),key=lambda x:int(x[0])),'unused',[x for x in num if x not in ids])
    f=lambda z:re.sub(r'\\q\{(\d\d-\d\d)\}',lambda m:'\\q{%s}'%num[m[1]],z)
    tmp=f'/tmp/_{k}t{i}.tex';open(tmp,'w').write(f('\n'.join(q))+'\n');print(tool.fix(tmp));P.append((open(tmp).read(),f(w[0]).strip() if w else ''));os.remove(tmp)
ap=k=='ap'
o='\\providecommand{\\tq}{}\\fronthead{Two Full Practice Tests}\n'
if ap:o+=r'''Each test has the same parts, the same number of questions, and the same minutes as the exam. The shares of the units are close to those of the exam. Every question is our own. Sit in a quiet room and use a timer. You may use a calculator, the periodic table and the equations in this book for the whole test. Answer every question: a wrong answer costs nothing.\par\vspace{6pt}
{\renewcommand{\arraystretch}{1.3}\begin{tabular}{@{}p{2.4in}>{\centering\arraybackslash}p{.9in}>{\centering\arraybackslash}p{.9in}>{\raggedright\arraybackslash}p{1.9in}@{}}\toprule
\textbf{Part}&\textbf{Questions}&\textbf{Minutes}&\textbf{Tools}\\\midrule
Multiple choice&60&90&calculator, periodic table, equations\\
Written: 3 long and 4 short&7&105&calculator, periodic table, equations\\\bottomrule\end{tabular}}\par\vspace{8pt}
Take Test 1 before you begin the book. Take Test 2 one week before the exam.
\fsub{Count your points}
Multiple choice: 1 point for each right answer, 60 in all. Written: 10 points for each long question and 4 points for each short one, 46 in all. Each part is 50\% of the exam. To see your percent: $50\times\frac{\text{right}}{60}+50\times\frac{\text{written points}}{46}$. This number only shows you where you are. It is not an AP score.
'''
else:o+=r'''These tests have about the same number of questions, the same time and about the same share of each part as the exam. The questions are our own. Sit in a quiet room. Use only a scientific calculator (the TI-30XS) and the periodic table in this book. Do the questions you know first. Answer every question: a wrong answer costs nothing.\par\vspace{6pt}Take Test 1 before you begin the book. Take Test 2 one week before the exam.\par
'''
for i,(q,w) in enumerate(P,1):
    o+=f'\\backpart{{Practice Test {i}}}\n'+(r'\fsub{Multiple Choice: 60 questions, 90 minutes}'+'\nChoose A, B, C or D.\\par\n' if ap else r'75 questions. 90 minutes. Scientific calculator and periodic table allowed all the time. Choose A, B, C, D or E.\par\vspace{6pt}'+'\n')
    o+=f'\\startexam{{t{i}}}\n\\begin{{multicols}}{{2}}\\raggedcolumns\n{q}\\end{{multicols}}\n\\backsub{{Answers: Practice Test {i}}}The colored number is the topic to study again.\\par\\vspace{{6pt}}\\showanswers{{t{i}}}\n'
    if ap:o+=f'\\backsub{{Practice Test {i}: Written Questions}}\n7 questions, 105 minutes. Questions 1 to 3 have 10 points each. Questions 4 to 7 have 4 points each. Show every step and every unit.\\par\n\\startexam{{w{i}}}\n{w}\n\\backsub{{Written Answers and Points: Practice Test {i}}}The colored number is the topic to study again.\\par\\vspace{{6pt}}\\showanswers{{w{i}}}\n'
open(f'exams/books/{k}-chemistry/tests.tex','w').write(o)
