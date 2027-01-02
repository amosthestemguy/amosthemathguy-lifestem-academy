#!/usr/bin/env python3
# python3 exams/checks/precalc_make.py : writes the Exam Practice files and tests.tex of both Precalculus books from the question bank, then checks them.
import os,random,re,sys
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../..');sys.path.insert(0,'exams/checks')
import precalc_bank1,precalc_bank2,precalc_bank3
from precalc_engine import *
import precalc_engine as Eng,re,random
from precalc_written import W,F
USED={}                                                   # (template, set of numbers) -> books that use it
def contents(b):
    C=[]
    for l in open(f'exams/books/{b}/contents.tsv'):
        p=l.strip().split('\t')
        if p[0]=='#':C.append([p[1]])
        elif p[0] and '-99' not in p[0]:C[-1].append(p[0])
    return C
def numeric(b,item):
    s,r=item[0],item[1]
    if b['ty']:return True
    try:ok=not isinstance(r,(str,float)) and sympify(r).is_integer
    except Exception:return False
    return bool(ok) and 'Which' not in s and not s.rstrip().endswith((' is','$k$?'))
def pick(b,C,ch,n,calc,seen,r,avoid=(),cap=1):
    """n questions from chapter ch; at most cap from one template; 'calc' lists the allowed marks."""
    T=[t for t in Eng.BANK if t['topic'] in C[ch-1][1:] and t['calc'] in calc];cnt={};out=[]
    for rnd in range(cap):
        r.shuffle(T);T.sort(key=lambda t:(t['id'] in avoid,-(t['calc']==calc[0]) if len(calc)>1 and calc[0]=='c' else 0))
        for t in T:
            if len(out)==n:return out
            ks=[k for k in range(len(t['params'])) if (t['id'],k) not in seen]
            if not ks:continue
            ks.sort(key=lambda k:(len(USED.get((t['id'],k),())),r.random()));k=ks[0];seen.add((t['id'],k));USED.setdefault((t['id'],k),set()).add(b);out.append((t,k))
    assert len(out)==n,(b,ch,n,len(out));return out
def fmt(items,typed,seed,wrap,five=False):
    n=len(items);ty=set();r=random.Random(seed+'z')
    M=[(t,)+make(t,k,five) for t,k in items]
    if typed:
        c=[i for i,m_ in enumerate(M) if numeric(m_[0],m_[1:])];r.shuffle(c);c.sort(key=lambda i:-M[i][0]['ty']);ty=set(c[:typed]);print('few typed',seed,len(ty)) if len(ty)<typed else 0
    AZ='ABCDE' if five else 'ABCD';A=letters(n-len(ty),seed,AZ);j=0;out=[]
    for i,(t,s,right,wrong,why) in enumerate(M):
        if i in ty:
            u=tex(right).replace('!','');s=s.replace(', in cm?',', in cm?');out.append(wrap(t,s+r'\typed',f'{u}. {why}'));continue
        o=place(tex(right),[tex(w) for w in wrong],A[j],r);assert o[AZ.index(A[j])]==tex(right) and len(set(o))==len(AZ)
        out.append(wrap(t,s+' '+opts(o),f'{A[j]}. {why}'));j+=1
    return out,A
def book(b,base,ep_typed,plan,writ):
    C=contents(b);num={p:f'{c}.{i}' for c,ch in enumerate(C,1) for i,p in enumerate(ch[1:],1)};seen=set();r=random.Random(b);tests=[]
    for k in(1,2):
        av=set();S=[]
        for name,calc,shares in plan:
            it=[]
            for ch,n in shares.items():
                g=pick(b,C,ch,n,calc,seen,r,av);it+=g;av|={t['id'] for t,_ in g}
            r.shuffle(it);S.append(it)
        tests.append(S)
    total=0
    for ch in range(1,len(C)+1):
        it=pick(b,C,ch,20,('','n','c'),seen,r,(),4);r.shuffle(it);o,_=fmt(it,ep_typed,f'{b}{ch}',lambda t,s,a:f'\\pr{{{s}}}{{{a}}}',not writ);total+=20
        s=r'\input{exams/precalculus/tools}\topic{}{Exam Practice}'+'\n'
        cal=[i+1 for i,(t,_) in enumerate(it) if t['calc']=='c'];lst=', '.join(map(str,cal[:-1]))+(' and ' if len(cal)>1 else '')+str(cal[-1]) if cal else ''
        s+='\n\\key{20 questions, '+('45' if writ else '38')+' minutes. '+(f'Use a graphing calculator only for question{"s" if len(cal)>1 else ""} {lst}. ' if cal else 'Do not use a calculator. ')+('Then write full answers to the two written questions, 17 minutes each.' if writ else 'Do the ones you know first. The answers are at the back.')+'}\n'
        s+='\\begin{practice}\n'+'\n'.join(o)+'\n\\end{practice}\n'
        if writ:
            s+='\\skill{Written questions}\n\\begin{practice}[1]\n'+'\n'.join(f'\\pr{{{q_}}}{{{a}}}' for q_,a in W[ch])+'\n\\end{practice}\n';total+=2
        open(f'exams/precalculus/{base+ch:02d}-99.tex','w').write(s)
    return C,num,tests,total
ANS=r'\backsub{Answers: Practice Test %d}The colored number is the topic to study again.\par\vspace{6pt}'
def main():
    # AP
    A=('n','');B=('c','')
    plan=[('A',A,{1:3,2:4,3:3,4:1,5:3,6:5,7:1,8:4,9:3,10:2}),('B',B,{1:1,4:3,5:1,6:1,7:3,8:1,9:2,10:1})]
    assert [sum(p[2].values()) for p in plan]==[29,13]
    C,num,T,n1=book('ap-precalculus',0,0,plan,True);qn=lambda t,s,a:f'\\q{{{num[t["topic"]]}}}{{{s}}}{{{a}}}'
    s=r'''\input{exams/precalculus/tools}\fronthead{Two Full Practice Tests}
Each test has the same parts, the same number of questions and the same minutes as the exam. The shares of the topics are close to those of the exam. Every question is our own. Sit in a quiet room and use a timer. Do the questions you know first. Answer every question: a wrong answer costs nothing.\par\vspace{6pt}
{\renewcommand{\arraystretch}{1.3}\begin{tabular}{@{}p{2.1in}>{\centering\arraybackslash}p{.9in}>{\centering\arraybackslash}p{.9in}>{\raggedright\arraybackslash}p{2.1in}@{}}\toprule
\textbf{Part}&\textbf{Questions}&\textbf{Minutes}&\textbf{Calculator}\\\midrule
Multiple choice, Part A&29&65&none\\
Multiple choice, Part B&13&40&graphing calculator, radian mode\\
Written questions, Part A&2&35&graphing calculator, radian mode\\
Written questions, Part B&2&35&none\\\bottomrule\end{tabular}}\par\vspace{8pt}
Take Test 1 before you begin the book. Take Test 2 one week before the exam.
\fsub{Count your points}
Multiple choice: 1 point for each right answer, 42 in all. Written: 6 points for each question, 24 in all. The multiple choice part is 62.5\% of the exam and the written part is 37.5\%. To see your percent: $62.5\times\frac{\text{right}}{42}+37.5\times\frac{\text{written points}}{24}$. This number only shows you where you are. It is not an AP score.
'''
    for k,S in enumerate(T,1):
        s+=f'\\backpart{{Practice Test {k}}}\n\\fsub{{Multiple Choice, Part A: 29 questions, 65 minutes, no calculator}}\n\\startexam{{t{k}}}\n'
        for i,it in enumerate(S):
            o,L_=fmt(it,0,f'ap{k}{i}',qn)
            if i:s+='\\clearpage\\fsub{Multiple Choice, Part B: 13 questions, 40 minutes, graphing calculator}\nUse radian mode. If no answer is exactly your number, choose the one that is closest.\\par\n'
            s+='\\begin{multicols}{2}\\raggedcolumns\n'+'\n'.join(o)+'\n\\end{multicols}\n'
        s+=ANS%k+f'\\showanswers{{t{k}}}\n\\backsub{{Practice Test {k}: Written Questions}}\n\\fsub{{Part A: questions 1 and 2, 35 minutes, graphing calculator}}\nUse radian mode. Show your work. Give decimals to three places.\\par\n\\startexam{{w{k}}}\n'
        for i,(t,q_,a) in enumerate(F[k]):
            if i==2:s+='\\clearpage\\fsub{Part B: questions 3 and 4, 35 minutes, no calculator}\nShow your work. Give exact values.\\par\n'
            s+=f'\\q{{{num[path(t)]}}}{{{q_}}}{{{a}}}\n'
        s+=(ANS%k).replace('Answers: Practice Test','Written Answers and Points: Practice Test')+f'\\showanswers{{w{k}}}\n'
    open('exams/books/ap-precalculus/tests.tex','w').write(s)
    # CLEP
    plan=[('1',('c','','n'),{2:2,3:1,4:4,5:1,6:2,7:3,8:3,9:1,10:4,11:4}),('2',('n',''),{1:3,2:3,3:1,4:3,5:2,6:2,7:1,8:5,9:2,10:1})]
    assert [sum(p[2].values()) for p in plan]==[25,23]
    C,num,T,n2=book('clep-precalculus',20,2,plan,False)
    s=r'''\input{exams/precalculus/tools}\fronthead{Two Full Practice Tests}
These tests have the same two sections, the same time and about the same share of each part as the exam. Every question is our own. Sit in a quiet room and use a timer. Do the questions you know first. Answer every question: a wrong answer costs nothing.\par\vspace{6pt}
{\renewcommand{\arraystretch}{1.3}\begin{tabular}{@{}p{1.2in}>{\centering\arraybackslash}p{.9in}>{\centering\arraybackslash}p{.9in}p{3in}@{}}\toprule
\textbf{Section}&\textbf{Questions}&\textbf{Minutes}&\textbf{Calculator}\\\midrule
Section 1&25&50&online graphing calculator (TI-84 Plus CE)\\
Section 2&23&40&none\\\bottomrule\end{tabular}}\par\vspace{8pt}
Most questions have five choices, as on the exam. For a few, you type a number in a box. Use radian mode, except when an angle has a degree sign.\par
Take Test 1 before you begin the book. Take Test 2 one week before the exam.\par
'''
    for k,S in enumerate(T,1):
        s+=f'\\backpart{{Practice Test {k}}}\n\\fsub{{Section 1: 25 questions, 50 minutes, graphing calculator}}\n\\startexam{{t{k}}}\n'
        for i,it in enumerate(S):
            o,L_=fmt(it,2,f'clep{k}{i}',qn if False else (lambda t,s,a:f'\\q{{{num[t["topic"]]}}}{{{s}}}{{{a}}}'),True)
            if i:s+='\\clearpage\\fsub{Section 2: 23 questions, 40 minutes, no calculator}\n'
            s+='\\begin{multicols}{2}\\raggedcolumns\n'+'\n'.join(o)+'\n\\end{multicols}\n'
        s+=ANS%k+f'\\showanswers{{t{k}}}\n'
    open('exams/books/clep-precalculus/tests.tex','w').write(s)
    both=sum(len(v)>1 for v in USED.values());print(f'AP: {n1} exam practice + {2*46} test questions. CLEP: {n2} + {2*48}. Bank: {len(Eng.BANK)} patterns, {sum(len(b["params"]) for b in Eng.BANK)} questions, {both} used in both books.')
main()
