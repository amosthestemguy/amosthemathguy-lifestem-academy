#!/usr/bin/env python3
# python3 exams/build.py BOOK [passes] -> out/BOOK.pdf .  Reads exams/books/BOOK/: book.json, contents.tsv, openers.tex, exam.tex, tests.tex
# contents.tsv:  #<TAB>Chapter title    then one line per topic:  path[<TAB>new title]
import sys,re,os,json,glob,subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..');b=sys.argv[1];n=int((sys.argv+['3'])[2]) if len(sys.argv)>2 else 3
exec(open('review.py').read().split('BAD=')[0])
D=f'exams/books/{b}';J=json.load(open(D+'/book.json'));G=f'exams/gen/{b}';os.makedirs(G,exist_ok=True)
for f in glob.glob(G+'/*.tex'):os.remove(f)
c=t=0;body=[];ntop=0
for line in open(D+'/contents.tsv'):
    p=line.rstrip('\n').split('\t')
    if not p[0].strip():continue
    if p[0]=='#':
        if c:body.append(('mix',c))
        c+=1;t=0;chap=p[1];first=True;continue
    s=open(p[0]).read();new=p[1] if len(p)>1 else ''
    m=re.search(r'(?m)^[^%\n]*?(\\chap\s*(?:\[[^]]*\])?\s*)(?=\{)',s)
    if m:
        i=m.end();k=2;j=i
        while k:                                    # step over the two arguments of \chap
            d=0
            while s[j]!='{':j+=1
            while 1:
                if s[j]=='\\':j+=2;continue
                d+=(s[j]=='{')-(s[j]=='}');j+=1
                if d==0:break
            k-=1
        s=s[:m.start(1)]+s[j:]
    m=re.search(r'\\topic\s*(?=\{)',s);num,ti=args(s,m.end(),2);last=os.path.basename(p[0])[3:5] in('99','90') or not num
    if not last:t+=1
    v=p[0].split('/')[0];src=f'\\def\\srcbook{{{v if v in("vol2","vol3") else "us"}}}\\def\\srcnum{{{num if num.isdigit() else 0}}}\n'
    q=f'{G}/{c:02d}-{99 if last else t:02d}.tex'
    if last and os.path.exists(q):q=f'{G}/{c:02d}-90.tex'
    old=f'{{{num}}}{{{ti}}}';z=s.index(old,m.end()) if old in s else None
    head=f'\\topic{{{"" if last else f"{c}.{t}"}}}{{{new or ti}}}'
    s=s[:m.start()]+head+(s[z+len(old):] if z is not None else s[m.end():])
    if first:s=f'\\chap{{{c}}}{{{chap}}}\n'+s;first=False
    open(q,'w').write(src+s);body.append(('t',q));ntop+=not last
body.append(('mix',c));subprocess.run(['python3','review.py','exams/'+b],check=True)
tight=set(open(D+'/tight.txt').read().split()) if os.path.exists(D+'/tight.txt') else set()
o=[r'\documentclass[11pt,twoside]{article}\newcommand{\edition}{us}\usepackage{exams/exams}\renewcommand{\brandhead}{'+J['brand']+r'}\begin{document}',f'\\input{{{D}/openers}}']
ic=''.join(f'\\node at ({i*1.12},0){{\\icon[.62in]{{{x}}}}};' for i,x in enumerate(J['icons'][:6]))
o.append(r'\examcover{%s}{%s}{%s}{%d chapters \quad %d topics \quad %s}{%s}'%(J['brand'],J['title'],J['sub'],c,ntop,J.get('note','Definitions, examples, practice, full practice tests'),','.join(f'{i}/{x}' for i,x in enumerate(J['icons'][:6]))))
o.append(r'\newif\ifclepbook\newif\ifmathbook'+(r'\clepbooktrue' if b.startswith('clep') else '')+(r'\mathbooktrue' if 'CALCULUS' in J['brand'] else ''));o.append(r'\input{exams/howto}');o.append(f'\\input{{{D}/exam}}');o.append(r'\examcontents\renewcommand{\lbfile}{none}')
seen=0
for k,x in body:
    if k=='t':
        base=os.path.basename(x);o.append(r'\renewcommand{\lbfile}{review/exams/%s/%s}'%(b,base));o.append(('\\tightlesson{' if base[:-4] in tight else '\\lesson{')+x+'}')
    elif os.path.exists(f'review/exams/{b}/mix{x:02d}.tex'):o.append(r'\renewcommand{\lbfile}{none}\tightlesson{review/exams/%s/mix%02d.tex}'%(b,x))
if os.path.exists(D+'/tests.tex'):o.append(f'\\input{{{D}/tests}}')
if os.path.exists(D+'/formulas.tex'):o.append(f'\\input{{{D}/formulas}}')
o.append(r'\printanswers\input{exams/end}\input{foundations/back/license}\end{document}');open(f'out/{b}.tex','w').write('\n'.join(o))
for i in range(n):r=subprocess.run(['pdflatex','-interaction=nonstopmode','-file-line-error','-output-directory=out',f'out/{b}.tex'],capture_output=True);L=r.stdout.decode('latin1')
open(f'out/{b}.txt','w').write(L)
print('\n'.join(sorted(set(re.findall(r'(?m)^(?:\S+:\d+:.*|!.*|.*[Uu]ndefined.*|.*not found.*|Overfull .hbox \((?:[5-9]|\d\d+)[.\d]*pt.*)$',L)))[:40]))
print(subprocess.run(f'pdfinfo out/{b}.pdf | grep Pages',shell=True,capture_output=True,text=True).stdout)
