# Every option set in the question bank: no two options may have the same value.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import precalc_bank1,precalc_bank2,precalc_bank3
from sympy import Basic,simplify,sympify
import precalc_engine as G
C=set(l.strip().split('\t')[0] for l in open(os.path.dirname(os.path.abspath(__file__))+'/../books/clep-precalculus/contents.tsv'))   # topics of the CLEP book: five choices
bad=n=0
for five,b in [(0,b) for b in G.BANK]+[(1,b) for b in G.BANK if b['topic'] in C]:
    for k in range(len(b['params'])):
        s,r,w,_=G.make(b,k,five);V=[v for v in [r]+list(w)];n+=1
        for i in range(len(V)):
            for j in range(i):
                a,c=V[i],V[j]
                if all(isinstance(v,(Basic,int,float)) for v in(a,c)):
                    try:same=simplify(sympify(a)-sympify(c))==0
                    except Exception:same=a==c
                else:same=G.tex(a).replace(' ','')==G.tex(c).replace(' ','')
                if same:bad+=1;print('SAME',b['id'],k,a,c)
print(n,'option sets,',bad,'problems')
