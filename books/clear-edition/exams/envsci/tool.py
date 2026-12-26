#!/usr/bin/env python3
# python3 exams/envsci/tool.py 01-01 01-02 ...  (or a path): turns \mc{question}{right}{wrong}{wrong}{wrong}{reason} into \pr with \opts
# (letters spread evenly; numbers go in order), \mq{topic file}{question}{right}{w}{w}{w}{reason} into \q, builds out/env_NAME.pdf and a picture of the pages.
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
    s=open(path).read();R=random.Random(path);bag=[];n=0
    book=re.search(r'exams/books/([\w-]+)/tests',path);T={}
    if book:
        c=t=0
        for l in open(f'exams/books/{book[1]}/contents.tsv'):
            p=l.rstrip('\n').split('\t')
            if p[0]=='#':c+=1;t=0
            elif p[0] and '-99' not in p[0]:t+=1;T[os.path.basename(p[0])[:-4]]=f'{c}.{t}'
    while 1:
        m=re.search(r'\\m([cq])\s*(?=\{)',s)
        if not m:break
        k=m[1]=='q';a,e=args(s,m.end(),7 if k else 6);tp=a.pop(0) if k else ''
        q,o,why=a[0],a[1:5],a[5];assert len(set(o))==4,q
        v=[num(x) for x in o]
        if None not in v and len(set(v))==4:p=sorted(o,key=num)
        else:
            if not bag:bag=[0,1,2,3];R.shuffle(bag)
            i=bag.pop();w=o[1:];R.shuffle(w);p=w[:i]+[o[0]]+w[i:]
        L='ABCD'[p.index(o[0])];body=q.rstrip()+' \\opts'+''.join('{'+x+'}' for x in p);ans=L+(f'. {why}' if why.strip() else '')
        s=s[:m.start()]+(f'\\q{{{T[tp]}}}{{{body}}}{{{ans}}}' if k else f'\\pr{{{body}}}{{{ans}}}')+s[e:];n+=1
    s=re.sub(r'\\tp\{(\d\d-\d\d)\}',lambda m:T.get(m[1],m[0]),s)
    open(path,'w').write(s);return n
def build(path):
    n='env_'+(os.path.basename(path)[:-4] if 'books' not in path else path.split('/')[2]+'_'+os.path.basename(path)[:-4])
    s=open(path).read()
    pre='\\input{exams/envsci/env}' if 'envsci/env}' not in s else ''
    open(f'out/{n}.tex','w').write('\\documentclass[11pt,twoside]{article}\\newcommand{\\edition}{us}\\usepackage{exams/exams}\\begin{document}\\colorlet{orange}{c1}'+pre+f'\\input{{{path}}}\\printanswers\\end{{document}}')
    for i in range(2):r=subprocess.run(['pdflatex','-interaction=nonstopmode','-file-line-error','-output-directory=out',f'out/{n}.tex'],capture_output=True)
    L=r.stdout.decode('latin1');print('\n'.join(sorted(set(re.findall(r'(?m)^(?:\S+:\d+:.*|!.*|.*[Uu]ndefined.*|.*not found.*|Overfull .hbox \((?:[3-9]|\d\d+)[.\d]*pt.*)$',L)))[:15]))
    for f in glob.glob(f'out/{n}-*.png'):os.remove(f)
    subprocess.run(f'pdftoppm -r 80 -png out/{n}.pdf out/{n} && montage out/{n}-*.png -tile 3x -geometry +4+4 -background "#999" out/{n}.png && rm -f out/{n}-*.png',shell=True)
    ex=len(re.findall(r'\\(?:ex|bx|exfig|bfig)\b',s));pr=len(re.findall(r'\\pr\b|\\q\{',s));mc=len(re.findall(r'\\opts',s))
    pg=subprocess.run(f'pdfinfo out/{n}.pdf | grep Pages',shell=True,capture_output=True,text=True).stdout.split()[1]
    key=''.join(re.findall(r'\}\{([ABCD])(?=[.}])',s))
    chk(path,s);print(n,'pages',pg,'(with answers) examples',ex,'problems',pr,'mc',mc,{l:key.count(l) for l in 'ABCD'})
def ev(x):
    x=x.replace('{,}','').replace('\\%','').replace('\\$','').replace('\\,','').replace('\\ ','').replace('$','')
    x=re.sub(r'(?<=\d),(?=\d{3})','',x)
    for i in range(4):x=re.sub(r'\\(?:text|un|cu|mathrm|textbf|cancel)\{[^{}]*\}','',x)
    x=re.sub(r'\\ten\{([^{}]*)\}',r'*10**(\1)',x)
    for i in range(4):x=re.sub(r'\\d?frac\{([^{}]*)\}\{([^{}]*)\}',r'((\1)/(\2))',x)
    x=re.sub(r'\^\{([^{}]*)\}',r'**(\1)',x);x=re.sub(r'\^(\d)',r'**\1',x)
    x=x.replace('\\times','*').replace('\\div','/').replace('\\left','').replace('\\right','').replace('\\quad','').replace('\\;','').strip(' .,;~')
    x=re.sub(r'\)\s*\(',')*(',x);x=re.sub(r'(\d)\s*\(',r'\1*(',x)
    if not re.fullmatch(r'[\d+\-*/(). ]+',x) or not re.search(r'\d',x) or re.search(r'\d\s+\d',x):return None
    try:return float(eval(re.sub(r'(?<![\d.])0+(?=\d)','',x)))
    except Exception:return None
def chk(path,s):
    from itertools import pairwise
    n=0;s=re.sub(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}','',s,flags=re.S);s=re.sub(r'&[^\n]*\\\\\s*(?=\\approx|=)','',s)
    for ln in re.split(r'\$|\n|&|\\\\|(?<!\\text)\{(?=\$)',s):
        if '=' not in ln and 'approx' not in ln:continue
        ln=re.sub(r'\\text\{(?: ?and ?|:|, )\}','|',ln);p=[ev(re.sub(r'^\s*\\?quad','',q)) for q in re.split(r'=|\\approx',re.sub(r'\}\s*$','',ln) if ln.count('}')>ln.count('{') else ln)]
        for a,b in pairwise(p):
            if a is None or b is None:continue
            n+=1
            if abs(a-b)>.006*max(abs(a),abs(b)):print('  CHECK',a,b,ln[:110])
    for m in re.findall(r'\\world\{[^}]*\}\{([^}]*)\}',s):
        if not os.path.exists(f'foundations/icons/{m}.pdf'):print('  NO ICON',m)
    for w in re.findall(r'(?i)\b(?:simple|simply|easy|easily|notice that|alcoholic|casino)\b',s):print('  WORD',w)
    if 'books' not in path and '99' not in path:
        miss=[k for k in('definitions','\\key','\\world','\\storynote','\\begin{practice}','\\skill') if k not in s]
        if miss:print('  MISSING',miss)
    print('  equations checked',n)
def figs(P):
    o=''
    for p in P:
        s=open(p).read()
        for i,f in enumerate(re.findall(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}',s,re.S)):o+='\\fbox{\\begin{tabular}{@{}c@{}}\\tiny '+os.path.basename(p)[:5]+f' \\#{i+1}\\\\'+f+'\\end{tabular}}\\hskip 6pt plus 1fil\\allowbreak\n'
    open('out/env_figs.tex','w').write('\\documentclass[11pt]{article}\\newcommand{\\edition}{us}\\usepackage{exams/exams}\\begin{document}\\pdfpagewidth=15in\\textwidth=14in\\hsize=14in\\oddsidemargin=-.7in\\topmargin=-1in \\pagestyle{empty}\\colorlet{orange}{c1}\\input{exams/envsci/env}\\raggedright '+o+'\\end{document}')
    subprocess.run('pdflatex -interaction=nonstopmode -output-directory=out out/env_figs.tex >/dev/null; rm -f out/env_figs-*.png; pdftoppm -r 88 -png out/env_figs.pdf out/env_figs; ls out/env_figs-*.png',shell=True)
if __name__=='__main__':
    if sys.argv[1]=='figs':figs([f'exams/envsci/{a}.tex' if '/' not in a else a for a in sys.argv[2:]]);sys.exit()
    for a in sys.argv[1:]:
        p=a if a.endswith('.tex') else f'exams/envsci/{a}.tex';expand(p);build(p)
