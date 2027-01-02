# Checks every math question, then writes the chapter Exam Practice sources (exams/accuplacer/src/CC-99.tex, chapters 1 to 12) from the checked lists.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import accuplacer_ep1,accuplacer_ep2,_acc
E={**accuplacer_ep1.E,**accuplacer_ep2.E};bad=sum(_acc.check(D,q) for q,D in E.items());assert not bad
for q,D in E.items():
    for i,r in enumerate(D,1):
        if not isinstance(r[3],list) and not (callable(r[3]) and not isinstance(r[3],_acc.Basic)):
            for u in r[2]:
                if _acc.P(u) is None:print('look by eye',q,i,u)
    KEY=r'20 questions like the ones on the test. There is no clock: take about 2 minutes for each. Use scratch paper and no calculator. The answers are at the back.'
    s='\\topic{}{Exam Practice}\n\n\\key{'+KEY+'}\n\\begin{practice}\n'+''.join('\\mc{'+a+'}{'+b+'}'+''.join('{'+v+'}' for v in w)+'{'+why+'}\n' for a,b,w,_,why in D)+'\\end{practice}\n'
    open(os.path.dirname(os.path.abspath(__file__))+f'/../accuplacer/src/{q}-99.tex','w').write(s)
print(len(E),'files')
