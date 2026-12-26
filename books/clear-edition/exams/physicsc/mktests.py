# python3 exams/physicsc/mktests.py BOOK : joins exams/physicsc/tests/BOOK-{1,2}{m,w}.tex into exams/books/BOOK/tests.tex (multiple choice blocks, split by blank lines, are mixed)
import sys,random,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../..');b=sys.argv[1];D='exams/physicsc/tests/'
o=[r'\input{exams/physicsc/pc}\fronthead{Two Full Practice Tests}',
r'These tests have the same number of questions, the same time and about the same share of each unit as the exam. The questions are our own. Sit in a quiet room with a calculator and the formulas at the end of this book. Do the questions you know first. Answer every question: a wrong answer costs nothing.\par\vspace{6pt}Take Test 1 when you have finished the book. Then study the topics you missed. Take Test 2 one week before the exam.\par']
for t in '12':
    q=[x for x in open(D+b+f'-{t}m.tex').read().strip().split('\n\n') if x.strip()];random.Random(b+t).shuffle(q)
    o+=[f'\\backpart{{Practice Test {t}}}',r'\fsub{Section 1: Multiple Choice}42 questions. 85 minutes. Calculator allowed. Choose A, B, C or D.'+(r' Use $g=10$ m/s\textsuperscript{2}.' if 'mech' in b else r' The constants are on the formula pages.')+r'\par\vspace{6pt}',f'\\startexam{{t{t}}}',r'\begin{multicols}{2}\raggedcolumns','\n'.join(q),r'\end{multicols}',
    r'\clearpage\fsub{Section 2: Written Questions}4 questions. 95 minutes. Calculator allowed. Show every step. Begin with a law, then use letters, then numbers.\par\vspace{6pt}',open(D+b+f'-{t}w.tex').read().strip(),
    f'\\backsub{{Answers: Practice Test {t}}}The colored number is the topic to study again. For a written question, use the scoring list: give yourself a point only for what is on your paper.\\par\\vspace{{6pt}}\\showanswers{{t{t}}}']
open(f'exams/books/{b}/tests.tex','w').write('\n'.join(o)+'\n')
