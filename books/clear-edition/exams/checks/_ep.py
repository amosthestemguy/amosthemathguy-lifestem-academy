"""Exam Practice maker for the calculus books. ep('05', key, key for CLEP or None, skip=[topics not in CLEP]) writes exams/calculus/05-99.tex and 05-99c.tex.
Questions come from T(topic,...) and W(...) of _calc.  Extra T questions listed after CLEP() are only for the CLEP file."""
from _calc import *
import _calc
MARK=[]
def CLEP():MARK.append(len(_calc.L))
def fmt(o):                                            # a table on its own line; each part of a written question on a new line
    r=[]
    for q in o:
        i=0
        while (i:=q.find(r'\tb{',i))>=0:
            j=i+3
            for _ in 'ab':
                d=0
                while 1:
                    d+=(q[j]=='{')-(q[j]=='}');j+=1
                    if d==0:break
            q=q[:i].rstrip()+(r'\newline ' if i>6 else '')+q[i:j]+(r'\newline ' if q[j:].strip()[:1]!='}' else '')+q[j:].lstrip();i=j+9
        r.append(q)
    return r
def parts(o):
    r=[]
    for q in o:
        i=q.index('}{(a)');a_=re.sub(r'\s*(?:\\newline |\\par )?\s*\(([a-f])\) (?=[A-Z$])',r'\\newline (\1)~',q[:i]);r.append(a_+q[i:])
    return r
def page(name,key,items,wr,seed,five=False):
    o=['\\input{exams/calculus/tools}\\topic{}{Exam Practice}\n','\\key{'+key+'}','\\begin{practice}']+fmt(lay(items,seed,'pr',five=five))+['\\end{practice}']
    if wr:o+=['\\skill{Written questions}','\\begin{practice}[1]']+parts(fmt(lay(wr,seed,'pr')))+['\\end{practice}']
    put(f'exams/calculus/{name}.tex','\n'.join(o)+'\n')
def ep(ch,keyA,keyC,skip=(),out='99'):
    L=_calc.L;i=MARK[0] if MARK else len(L);mc=[q for q in L[:i] if q[2]];wr=[q for q in L if not q[2]];ex=[q for q in L[i:] if q[2]]
    page(f'{ch}-{out}',keyA,mc,wr,900+int(ch))
    m=[q for q in mc if q[4] not in skip]+ex;m.sort(key=lambda q:r'\calc' in q[0])
    if keyC:page(f'{ch}-{out}c',keyC,m,[],950+int(ch),True)
    print(ch,'multiple choice',len(mc),'written',len(wr),'CLEP',len(m) if keyC else '-',f'{_calc.bad} PROBLEMS' if _calc.bad else 'all right')
K=lambda c_,t_='45':('20 questions, %s minutes. '%t_)+(c_)+' Then write full answers to the two written questions, 15 minutes each. Each is worth 9 points: the answer page shows where the points are.'
KC=lambda c_,t_='40':('20 questions, %s minutes. '%t_)+c_+' Answer every question: a wrong answer costs nothing.'
