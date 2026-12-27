#!/usr/bin/env python3
# python3 exams/accuplacer/tool.py 13-01 ... | tests   reads exams/accuplacer/src/NAME.tex, writes exams/accuplacer/NAME.tex (tests: exams/books/accuplacer/tests.tex)
#   \mc{question}{right}{wrong}{wrong}{wrong}{reason} -> \pr with \opts;  \mq{lesson path}{question}{right}{w}{w}{w}{reason} -> \q ; letters spread evenly, numbers in order
#   \tp{lesson path} -> its number in the book. 'fix' as the right choice's first letter pair (as it is now) always stays choice A.
# python3 exams/accuplacer/tool.py key NAME : questions without answers, for solving again
import sys,re,os,random,subprocess,glob
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../..')
def args(s,i,n):
    o=[]
    while len(o)<n:
        while s[i] in ' \n\t%':i+=1
        assert s[i]=='{',('argument missing',s[i-150:i+80])
        d=0;j=i
        while 1:
            if s[j]=='\\':j+=2;continue
            d+=(s[j]=='{')-(s[j]=='}')
            if d==0:break
            j+=1
        o.append(s[i+1:j]);i=j+1
    return o,i
def num(x):
    y=x.replace('{,}','').replace('\\$','').replace('$','').replace('\\%','').replace(',','').strip()
    m=re.fullmatch(r'(-?\d*\.?\d+)(?: ?[a-z\\{}. ^0-9]*)?',y);return float(m[1]) if m and not re.search(r'frac|sqrt|pi|\^\{|/|\d [a-z]+ \d|x|i$',y) else None
T={}
c=t=0
for l in open('exams/books/accuplacer/contents.tsv'):
    p=l.rstrip('\n').split('\t')
    if p[0]=='#':c+=1;t=0
    elif p[0] and '-99' not in p[0]:t+=1;T[re.sub('foundations/topics','f',re.sub('exams/accuplacer','n',re.sub('exams/algebra','a',p[0][:-4])))]=f'{c}.{t}'
def place(s,seed):
    R=random.Random(seed);U=[0]*4;last=[9,9];n=0;keys=[]
    while 1:
        m=re.search(r'\\m([cq])\s*(?=\{)',s)
        if not m:break
        k=m[1]=='q';a,e=args(s,m.end(),7 if k else 6);tp=a.pop(0) if k else '';q,o,why=a[0],a[1:5],a[5]
        assert len(set(o))==4,q
        v=[num(x) for x in o]
        if None not in v and len(set(v))==4:p=[x for _,x in sorted(zip(v,o))]
        else:
            st=[x for x in o if x.startswith('\\asis')];w=[x for x in o[1:] if x not in st];R.shuffle(w)
            if st and o[0]==st[0]:p=[o[0]]+w
            else:
                f=range(1 if st else 0,4);c=[j for j in f if not(last[0]==last[1]==j)];lo=min(U[j] for j in c);i=R.choice([j for j in c if U[j]==lo])
                p=st+w[:i-len(st)]+[o[0]]+w[i-len(st):]
        if q.startswith('\\sho{'):h,e2=args(q,4,1);q='{\\itshape '+h[0]+'}'+('\\par '+q[e2:].strip() if q[e2:].strip() else '')
        q=re.sub(r'\\par(?![a-z])\s*',lambda m:'\\par\\hangindent=1.9em\\hangafter=0 ',q)
        i=p.index(o[0]);U[i]+=1;last=[last[1],i];L='ABCD'[i];keys.append(L)
        body=q.rstrip()+' \\opts'+''.join('{'+x+'}' for x in p);ans=L+(f'. {why}' if why.strip() else '')
        s=s[:m.start()]+(f'\\q{{{T[tp]}}}{{{body}}}{{{ans}}}' if k else f'\\pr{{{body}}}{{{ans}}}')+s[e:];n+=1
    return re.sub(r'\\tp\{([^}]*)\}',lambda m:T[m[1]],s),keys
def build(name,path):
    n='acc_'+name;s=open(path).read()
    open(f'out/{n}.tex','w').write('\\documentclass[11pt,twoside]{article}\\newcommand{\\edition}{us}\\usepackage{exams/exams}\\begin{document}\\colorlet{orange}{c1}\\input{exams/accuplacer/rw}'+f'\\input{{{path}}}\\printanswers\\end{{document}}')
    for i in range(2):r=subprocess.run(['pdflatex','-interaction=nonstopmode','-file-line-error','-output-directory=out',f'out/{n}.tex'],capture_output=True)
    L=r.stdout.decode('latin1');print('\n'.join(sorted(set(re.findall(r'(?m)^(?:\S+:\d+:.*|!.*|.*[Uu]ndefined.*|.*not found.*|Overfull .hbox \((?:[2-9]|\d\d+)[.\d]*pt.*)$',L)))[:15]))
    ex=len(re.findall(r'\\(?:ex|bx|exfig)\b',s));pr=len(re.findall(r'\\pr\b|\\q\{',s))
    print(n,subprocess.run(f'pdfinfo out/{n}.pdf | grep Pages',shell=True,capture_output=True,text=True).stdout.split()[1],'pages with answers; examples',ex,'problems',pr,'mc',s.count('\\opts'))
if __name__=='__main__':
    if sys.argv[1]=='key':
        for a in sys.argv[2:]:
            s,_=place(open(f'exams/accuplacer/src/{a}.tex').read(),a);o='';i=0;k=0
            for m in re.finditer(r'\\(pr|q|psg)(?=\{)',s):
                g,_e=args(s,m.end(),2 if m[1]!='q' else 3)
                if m[1]=='psg':o+='\n## '+' | '.join(g)+'\n'
                else:
                    k+=1;b=g[0] if m[1]=='pr' else g[1]
                    if '\\opts' in b:
                        j=b.index('\\opts');c4,_=args(b,j+5,4);b=b[:j]+''.join(f'\n   {l}) {x}' for l,x in zip('ABCD',c4))
                    o+=f'\n{k}. {b}\n'
            print(o)
        sys.exit()
    for a in sys.argv[1:]:
        out='exams/books/accuplacer/tests.tex' if a=='tests' else f'exams/accuplacer/{a}.tex'
        s,K=place(open(f'exams/accuplacer/src/{a}.tex').read(),a);open(out,'w').write(s);build(a,out);print({l:K.count(l) for l in 'ABCD'},''.join(K))
