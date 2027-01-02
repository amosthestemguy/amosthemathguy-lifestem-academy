"""Writes and checks exams/books/sat/tests.tex: two full SAT tests, 98 questions each.
python3 exams/checks/sat_tests.py [write]   Questions are in _satr.py (Reading and Writing) and _satm.py (Math)."""
from _sat import *
import _satm,_satr,_alg
from collections import Counter
INTRO=r'''\providecommand{\tq}{}\fronthead{Two Full Practice Tests}
Each test has the modules, the numbers of questions and the times of the real exam. In the real exam the second module depends on how you did in the first. Here Module 2 is always the harder kind. The questions are our own. Our tests cannot tell you your score on the SAT.\par\vspace{6pt}
Sit in a quiet room and set a clock for each module. Do not go back to a module after its time is over. Take a 10-minute break before Math. You may use a graphing calculator in Math, and the first part of ``Formulas and Facts'' at the back is your reference sheet.\par\vspace{6pt}
Each answer at the back of the test gives a short reason and names the lesson to study.\par\vspace{6pt}
Take Test 1 before you begin the book. Take Test 2 one week before the exam.\par
'''
PLANT=r'''%% Test %s
{\renewcommand{\arraystretch}{1.7}\begin{tabular}{@{}lccc@{}}\toprule \textbf{Part}&\textbf{Questions}&\textbf{Minutes}&\textbf{Right answers}\\\midrule
Reading and Writing, Module 1&27&32&\rule{1.6cm}{.4pt}\\ Reading and Writing, Module 2&27&32&\rule{1.6cm}{.4pt}\\ \emph{Break}&&10&\\ Math, Module 1&22&35&\rule{1.6cm}{.4pt}\\ Math, Module 2&22&35&\rule{1.6cm}{.4pt}\\\bottomrule\end{tabular}\par}\vspace{10pt}
After the test, write down the number of each question that you missed, and the lesson that its answer names. Those lessons come first in your study.\par'''
H={'r':('Reading and Writing','27 questions. 32 minutes. No calculator. Choose A, B, C or D.'),'m':('Math','22 questions. 35 minutes. Calculator allowed. Five questions have no choices: type the answer. Figures are drawn to scale.')}
o=[INTRO];S=(3,8,14,21,34,47,58,69);k=0;let={}
for t in '12':
    o.append(r'\backpart{Practice Test %s}'%t);ans=[]
    o.append(PLANT%t)
    for s in 'rm':
        for m in '12':
            q=(_satr if s=='r' else _satm).MOD[s+t+m];n=len(q);assert n==(27 if s=='r' else 22)
            I=lay(q,S[k],'q');k+=1;let[s+t+m]=Counter(re.search(r'\}\{([ABCD])\. [^\n]*$',i).group(1) for i,a in zip(I,q) if a[2]);assert all('. ' in i.split('}{')[-1] or '. ' in i[-200:] for i in I)
            if s=='m':I=[bars(i) for i in I]
            tag=f't{t}{s}{m}'
            o.append((r'\clearpage' if (s,m)!=('r','1') else '')+r'\backsub{%s, Module %s}'%(H[s][0],m)+'\n'+H[s][1]+'\\par\\vspace{6pt}\n\\startexam{%s}\n\\begin{multicols}{2}\\raggedcolumns\n'%tag+'\n'.join(I)+'\n\\end{multicols}')
            ans.append(r'\fsub{%s, Module %s}\showanswers{%s}'%(H[s][0],m,tag))
    o.append(r'\backsub{Answers: Practice Test %s}'%t+'\n'+'\n'.join(ans))
new='\n'.join(o)+'\n';f=ROOT+'exams/books/sat/tests.tex'
if 'write' in sys.argv[1:]:open(f,'w').write(new)
elif open(f).read()!=new:say(f,'is not the same as this list')
RW[:]=_satr.RW if _satr.RW is not RW else RW;dump('tests')
allq=[q for M_ in (_satr.MOD,_satm.MOD) for v in M_.values() for q in v];nw=[q[0][:60] for q in allq if not q[3] and q[2]]
print(len(allq),'questions; without a reason:',nw);print(let,sum(let.values(),Counter()));print('PROBLEMS' if _alg.bad else 'all right',_alg.bad)
