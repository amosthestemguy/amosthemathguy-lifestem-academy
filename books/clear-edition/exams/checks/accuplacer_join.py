# Joins the ten practice sets into exams/accuplacer/src/tests.tex. Then run: python3 exams/accuplacer/tool.py tests
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import accuplacer_why as why
os.chdir('exams/accuplacer/src')
r=lambda n:why.add(n,open(f'tests-{n}.tex').read())
o=r'''\providecommand{\tq}{}\fronthead{Two Full Practice Sets for Each Test}
Each set has the same number of questions and about the same mix of topics as the official test. All the questions are our own.

\textbf{One thing is different.} The official test is \emph{adaptive}: the computer chooses your next question from your last answers. A book cannot do that. Everyone who uses these sets gets the same questions, some easy and some hard. So your result here is \emph{not} an official score, and it cannot tell you what score you will get. It shows you which lessons to study.\par\vspace{6pt}
\textbf{How to use them.} Do Set 1 of a test before you study that part of the book. Do Set 2 when you have finished it. There is no clock, but do one set without a stop. Answer the questions in order, as on the official test. Use scratch paper and no calculator. (On the official test, a calculator appears on the screen for some of the math questions.)

After each set, look at the answers at the back. Each one has a short reason and the number of a lesson. Study those lessons again. If only a few answers were right, you have not failed. You have found the place to begin.\par
'''
N=[('Arithmetic','a','20 math questions. Whole numbers, fractions, decimals, percent, and comparing numbers: 4 of each.'),('Quantitative Reasoning, Algebra, and Statistics','q','20 math questions.'),('Advanced Algebra and Functions','f','20 math questions.'),('Reading','r','20 questions: a story with 4, a pair of passages with 4, and 12 short texts with 1 each. The texts were written for this book.'),('Writing','w',r'25 questions: 5 early drafts with 5 questions each. The drafts were written for this book, with mistakes for you to find. The choice \asis{} means that no change is needed.')]
for k in '12':
    for t,c,d in N:
        i=c+k;o+=f'\\backpart{{{t if c!="q" else "Algebra and Statistics (QAS)"}: Set {k}}}\n{d} Choose A, B, C or D.\\par\\vspace{{6pt}}\n\\startexam{{{i}}}\n'
        o+=('\\begin{multicols}{2}\\raggedcolumns\n'+r('math-'+i)+'\\end{multicols}\n') if c in 'aqf' else r(i)
        o+=f'\\showanswers{{{i}}}\n' if 0 else ''
    o+=f'''\\backpart{{WritePlacer: Task {k}}}
Write one essay of about 300 to 600 words. Plan first (Topic \\tp{{n/15-01}}). Then use the checklist in Topic \\tp{{n/15-02}}.\\par
'''+(r'\prompt{In some offices, every worker is paid a salary that everyone else can see. Supporters say that open salaries make pay fair. Others say that what a person earns is private.}{Should all the workers in a company be able to see what each person earns? Plan and write an essay in which you develop your position. Support it with reasons and with examples from your reading, your experience or what you have seen.}' if k=='1' else r'\prompt{We usually praise people who decide quickly. But some of the best decisions are made slowly, after a night of sleep or a long talk with a friend.}{Is it better to decide quickly or to take a long time? Plan and write an essay in which you develop your position. Support it with reasons and with examples from your reading, your experience or what you have seen.}')+'\n'
o+='\\backpart{Answers: Practice Sets}\nThe colored number is the topic to study again.\\par\n'+''.join(f'\\room{{3in}}{{\\let\\clearpage\\par\\vspace{{10pt}}\\backsub{{{t if c!="q" else "Algebra and Statistics (QAS)"}: Set {k}}}}}\\showanswers{{{c+k}}}\n' for k in '12' for t,c,_ in N)
why.done();open('tests.tex','w').write(o)
