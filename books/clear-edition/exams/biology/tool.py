#!/usr/bin/env python3
# python3 exams/biology/tool.py 01-01 01-02 ...  (or a path): turns \mc{question}{right}{wrong}{wrong}{wrong}{reason} into \pr with \opts (\mcv and \mqv: one more wrong choice, \optsv)
# (letters spread evenly; numbers go in order), \mq{topic file}{question}{right}{w}{w}{w}{reason} into \q, builds out/bio_NAME.pdf and a picture of the pages.
import sys,re,os,random,subprocess,glob
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../..')
def args(s,i,n):
    o=[]
    while len(o)<n:
        while s[i] in ' \n\t':i+=1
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
    m=re.match(r'\$?\s*(-?\s*[\d,]*\.?\d+)',x.replace('{,}',',').replace('\\$',''));return float(m[1].replace(',','').replace(' ','')) if m else None
def expand(path):
    s=open(path).read();R=random.Random(path);bag=[];n=0;U=[0]*5
    book=re.search(r'exams/books/([\w-]+)/tests',path);T={}
    if book:
        c=t=0
        for l in open(f'exams/books/{book[1]}/contents.tsv'):
            p=l.rstrip('\n').split('\t')
            if p[0]=='#':c+=1;t=0
            elif p[0] and '-99' not in p[0]:t+=1;T[os.path.basename(p[0])[:-4]]=f'{c}.{t}'
    while 1:
        m=re.search(r'\\m([cq])(v?)\s*(?=\{)',s)
        if not m:break
        k=m[1]=='q';c5=m[2]=='v';nc=5 if c5 else 4;a,e=args(s,m.end(),nc+(3 if k else 2));tp=a.pop(0) if k else ''
        q,o,why=a[0],a[1:nc+1],a[nc+1];assert len(set(o))==nc,q
        v=[num(x) for x in o]
        if c5:v=[99 if re.fullmatch(r'\d and \d',x) else y for x,y in zip(o,v)]       # '2 and 3' (picture labels) goes last
        if None not in v and len(set(v))==nc:p=[x for _,x in sorted(zip(v,o))]
        elif c5:                                    # five choices: the letter used least so far
            i=R.choice([j for j in range(5) if U[j]==min(U)]);w=o[1:];R.shuffle(w);p=w[:i]+[o[0]]+w[i:]
        else:
            if not bag:bag=[0,1,2,3];R.shuffle(bag)
            i=bag.pop();w=o[1:];R.shuffle(w);p=w[:i]+[o[0]]+w[i:]
        U[p.index(o[0])]+=1;L='ABCDE'[p.index(o[0])];body=q.rstrip()+(' \\optsv' if c5 else ' \\opts')+''.join('{'+x+'}' for x in p);ans=L+(f'. {why}' if why.strip() else '')
        s=s[:m.start()]+(f'\\q{{{T[tp]}}}{{{body}}}{{{ans}}}' if k else f'\\pr{{{body}}}{{{ans}}}')+s[e:];n+=1
    s=re.sub(r'\\tp\{(\d\d-\d\d)\}',lambda m:T.get(m[1],m[0]),s)
    open(path,'w').write(s);return n
def build(path):
    n='bio_'+(os.path.basename(path)[:-4] if 'books' not in path else path.split('/')[2]+'_'+os.path.basename(path)[:-4])
    s=open(path).read()
    pre='\\input{exams/biology/bio}' if 'bio}' not in s else ''
    open(f'out/{n}.tex','w').write('\\documentclass[11pt,twoside]{article}\\newcommand{\\edition}{us}\\usepackage{exams/exams}\\begin{document}\\colorlet{orange}{c1}'+pre+f'\\input{{{path}}}\\printanswers\\end{{document}}')
    for i in range(2):r=subprocess.run(['pdflatex','-interaction=nonstopmode','-file-line-error','-output-directory=out',f'out/{n}.tex'],capture_output=True)
    L=r.stdout.decode('latin1');print('\n'.join(sorted(set(re.findall(r'(?m)^(?:\S+:\d+:.*|!.*|.*[Uu]ndefined.*|.*not found.*|Overfull .hbox \((?:[3-9]|\d\d+)[.\d]*pt.*)$',L)))[:15]))
    for f in glob.glob(f'out/{n}-*.png'):os.remove(f)
    subprocess.run(f'pdftoppm -r 62 -png out/{n}.pdf out/{n} && montage $(ls out/{n}-*.png | head -n -1) -tile 5x -geometry +4+4 -background "#999" out/{n}.png && rm -f out/{n}-*.png',shell=True)
    ex=len(re.findall(r'\\(?:ex|bx|exfig|bfig)\b',s));pr=len(re.findall(r'\\pr\b|\\q\{',s));mc=len(re.findall(r'\\opts',s))
    pg=subprocess.run(f'pdfinfo out/{n}.pdf | grep Pages',shell=True,capture_output=True,text=True).stdout.split()[1]
    key=''.join(re.findall(r'\}\{([ABCDE])(?=[.}])',s))
    print(n,'pages',pg,'(with answers) examples',ex,'problems',pr,'mc',mc,{l:key.count(l) for l in 'ABCDE'})
def figs(P):
    o=''
    for p in P:
        s=open(p).read()
        for i,f in enumerate(re.findall(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}',s,re.S)):o+='\\fbox{\\vbox{\\hbox{\\tiny '+os.path.basename(p)[:5]+f' \\#{i+1}}}\\vskip3pt\\hbox{{'+f+'}}}\\hskip 6pt plus 1fil\\allowbreak\n'
    open('out/bio_figs.tex','w').write('\\documentclass[11pt]{article}\\newcommand{\\edition}{us}\\usepackage{exams/exams}\\begin{document}\\pdfpagewidth=15in\\textwidth=14in\\hsize=14in\\oddsidemargin=-.7in\\topmargin=-1in \\pagestyle{empty}\\colorlet{orange}{c1}\\input{exams/biology/bio}\\raggedright '+o+'\\end{document}')
    subprocess.run('timeout 60 pdflatex -interaction=nonstopmode -output-directory=out out/bio_figs.tex >/dev/null; rm -f out/bio_figs-*.png; pdftoppm -r 88 -png out/bio_figs.pdf out/bio_figs; ls out/bio_figs-*.png',shell=True)
if __name__=='__main__':
    if sys.argv[1]=='figs':figs([f'exams/biology/{a}.tex' if '/' not in a else a for a in sys.argv[2:]]);sys.exit()
    for a in sys.argv[1:]:
        p=a if a.endswith('.tex') else f'exams/biology/{a}.tex';expand(p);build(p)
