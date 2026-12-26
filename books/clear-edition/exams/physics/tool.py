#!/usr/bin/env python3
# python3 exams/physics/tool.py 01-01 ...   src/CC-TT.txt -> exams/physics/CC-TT.tex, exams/checks/physics_CC-TT.py, a trial pdf and picture out/ph_CC-TT.png
# python3 exams/physics/tool.py ap-physics-1/tests : src/ap-physics-1_tests.txt -> exams/books/ap-physics-1/tests.tex
# Line tags of a source file (a line that starts with 2 spaces continues the line before it; fields are split by " | "):
# T title | D term | meaning | KEY text | G (g = 10 line) | S skill | E problem | k l s n c (known law solve numbers check) or m (maths) or t (words): left | why
# P picture | W place | icon | problem | solution | H story | used today | Q problem | answer | M question | right | wrong | wrong | wrong | reason
# X topic | question | right | wrong | wrong | wrong | reason | R raw LaTeX | F question | answer | = expression = value ; ...
# [unit] prints a unit.  "=" lines become the check file, and the value must also be printed in the item above.
import sys,re,os,random,subprocess,glob
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../..')
U=re.compile(r'[ ~]*(?<![\\a-z])(?<!sqrt)\[((?:[A-Za-zΩµ·/^°%0-9{}\- ]|\\circ|\\mu|\\Omega|\\cdot|/\([A-Za-z·]+\))+)\]')
def unit(s):
    def f(m):
        u=m[1].replace('Ω','\\mbox{$\\Omega$}').replace('µ','\\mbox{$\\mu$}').replace('·','{\\cdot}').replace('°','{}^\\circ ').replace('%','\\%')
        u=re.sub(r'\^(-?\d+)',r'^{\1}',u);return '\\ensuremath{\\,\\mathrm{'+u+'}}'
    return U.sub(f,s)
def sp(s,n=None):
    p=[x.strip() for x in re.split(r' \|(?: |$)',s)]
    if n and len(p)!=n:
        if len(p)==n-1:p.append('')
        else:raise SystemExit(f'fields {len(p)} not {n}: {s}')
    return p
def num(x):
    m=re.match(r'^\$?\s*(-?\s*[\d,]*\.?\d+)',x.replace('{,}',','));e=re.search(r'10\^\{?(-?\d+)',x)
    return float(m[1].replace(',','').replace(' ',''))*10**(int(e[1]) if e else 0) if m else None
LAB={'k':'Known','l':'Law','s':'Solve','n':'Numbers','c':'Check','m':'','t':''}
def read(f):
    L=[]
    for l in open(f):
        l=l.rstrip('\n')
        if not l.strip() or l.startswith('#'):continue
        if l.startswith('  ') and L:L[-1][1]+=('\n' if L[-1][0] in 'PR' else ' ')+l.strip()
        else:
            t,_,r=l.strip().partition(' ')
            L.append([t,r])
    return L
def topics(book):
    c=t=0;T={}
    for l in open(f'exams/books/{book}/contents.tsv'):
        p=l.rstrip('\n').split('\t')
        if p[0]=='#':c+=1;t=0
        elif p[0] and '-99' not in p[0]:t+=1;T[os.path.basename(p[0])[:-4]]=f'{c}.{t}'
    return T
def conv(name):
    tst='/' in name;src='exams/physics/src/'+name.replace('/','_')+'.txt';L=read(src);R=random.Random(name);bag=[];o=[];chk=[];hand=[];last='';lastk='';T=topics(name.split('/')[0]) if tst else {}
    noc=[]
    if tst:
        # shuffle each run of X items (with the picture and check lines that belong to them)
        N=[];run=[]
        for l in L+[['END','']]:
            if l[0]=='X':run.append([l])
            elif l[0] in 'P=' and run:run[-1].append(l)
            else:
                R.shuffle(run);N+=[y for x in run for y in x];run=[]
                if l[0]!='END':N.append(l)
        L=N
    i=0;inp=False;ex=pr=mc=0;state={'c':0};key=''
    def mcq(p):
        nonlocal bag,mc,key
        q,o4,why=p[0],p[1:5],p[5];assert len(set(o4))==4,q
        v=[num(x) for x in o4]
        full=tst or name.endswith('-99');N4=len([1 for l in L if l[0] in 'MX'])/4*(0.5 if tst else 1)
        kk=key[-(mc%42):] if tst and mc%42 else '' if tst else key
        if None not in v and len(set(v))==4 and not(full and kk.count('ABCD'[sorted(o4,key=num).index(o4[0])])>=N4+.6):z=sorted(o4,key=num)
        elif full:
            m=min(kk.count(l) for l in 'ABCD');j=R.choice([i for i in range(4) if kk.count('ABCD'[i])==m]);w=o4[1:]
            if None not in v:w.sort(key=num)
            else:R.shuffle(w)
            z=w[:j]+[o4[0]]+w[j:]
        else:
            if not bag:bag=[0,1,2,3];R.shuffle(bag)
            j=bag.pop();w=o4[1:];R.shuffle(w);z=w[:j]+[o4[0]]+w[j:]
        A='ABCD'[z.index(o4[0])];mc+=1;key+=A
        return z,A+(f'. {why}' if why else '')
    if not tst:o.append('\\input{exams/physics/phys}')
    while i<len(L):
        t,r=L[i];i+=1;raw=r;r=unit(r) if t not in 'P' else r
        if t not in ('=','P'):last=raw;lastk=t
        pic=''
        def getpic():
            nonlocal i
            if i<len(L) and L[i][0]=='P':
                i+=1;w='';p=L[i-1][1]
                m=re.match(r'\((\.\d+)\)\s*',p)
                if m:w=m[1];p=p[m.end():]
                return p,w
            return '',''
        if t=='T':
            a=sp(r);o.append(f'\\topic{{{a[0]}}}{{{a[1]}}}\n')
        elif t=='D':
            if o[-1][:5]!='\\defn':o.append('\\begin{definitions}')
            a=sp(r,2);o.append(f'\\defn{{{a[0]}}}{{{a[1]}}}{{}}')
            if L[i][0]!='D':o.append('\\end{definitions}\n')
        elif t=='KEY':o.append(f'\\key{{{r}}}')
        elif t=='G':o.append('\\gten')
        elif t=='S':o.append(f'\n\\skill{{{r}}}')
        elif t=='R':o.append(r)
        elif t=='E':
            ex+=1;rows=[];p,w=getpic();lab=False;full=raw
            while i<len(L) and L[i][0] in ('k','l','s','n','c','m','t'):
                k,x=L[i];i+=1;full+=' '+x;a=sp(unit(x),2);c=a[0];lab|=k in 'klsnc'
                if k in 'tk' and k=='t' or c.startswith('"'):c=c.lstrip('"').strip()
                else:
                    f='\\pfs' if re.search(r'\\d?frac|\\sqrt\{\\',c) else '';c=f+'$\\displaystyle '+c+'$'
                rows.append((LAB[k],c,a[1]))
            if not p:p,w=getpic()
            full+=p
            prob=r
            if lab:
                b=' \\\\\n'.join((f'\\leavevmode\\phl{{{a}}}' if a else '')+f' & {c} & {n}' for a,c,n in rows)
                o.append((f'\\phf[{w or ".34"}]{{{prob}}}{{\n{b}}}{{{p}}}') if p else f'\\phx{{{prob}}}{{\n{b}}}')
            else:
                b=' \\\\\n'.join(f'{c} & {n}' for a,c,n in rows)
                o.append((f'\\bfig[{w or ".36"}]{{{prob}}}{{\n{b}}}{{{p}}}') if p else f'\\bx{{{prob}}}{{\n{b}}}')
            last=full;lastk='E'
            if not(i<len(L) and L[i][0]=='='):hand.append('E '+raw[:110])
        elif t=='W':a=sp(r,4);o.append(f'\n\\world{{{a[0]}}}{{{a[1]}}}{{{a[2]}}}{{{a[3]}}}')
        elif t=='H':a=sp(r,2);o.append(f'\\storynote{{{a[0]}}}{{{a[1]}}}')
        elif t in 'QMXF':
            if not tst and not inp:o.append('\n\\begin{practice}');inp=True
            if not tst and t=='F' and inp!='F':o.append('\\end{practice}\n\n\\skill{Written questions}');inp='F'
            p,w=getpic();pp=(f'\\par\\vspace{{3pt}}{{\\centering {p}\\par}}\\vspace{{2pt}}') if p else ''
            pr+=1;nx=i<len(L) and L[i][0]=='='
            if t in 'MX':
                a=sp(r,7 if t=='X' else 6);tp=a.pop(0) if t=='X' else ''
                z,ans=mcq(a);body=a[0]+pp+' \\opts'+''.join('{'+x+'}' for x in z)
                if not nx:(noc if any(num(x) is not None and not re.search('[A-Za-z]{4}',x) for x in z) else hand).append(t+' '+raw[:100])
            else:
                a=sp(r,3 if tst else 2);tp=a.pop(0) if tst else '';body=a[0]+pp;ans=a[1]
                if not nx:(noc if re.match(r'^[^A-Za-z]*\d',ans) and 'left' not in ans else hand).append(t+' '+raw[:100])
            m=re.search(r'\\sco\{(\d+)\}',raw)
            if m and sum(map(int,re.findall(r'\\pt(\d)',raw)))!=int(m[1]):print('  SCORING SUM',raw[:60],sum(map(int,re.findall(r'\\pt(\d)',raw))))
            last=raw
            if tst:
                tp=', '.join(T.get(x.strip(),x.strip()) for x in tp.split(','))
                o.append(f'\\q{{{tp}}}{{{body}}}{{{ans}}}')
            else:o.append(f'\\pr{{{body}}}{{{ans}}}')
        elif t=='=':
            for e in raw.split(' ; '):
                a,_,v=e.rpartition(' = ');v=v.strip();chk.append((a.strip(),v,last[:70]))
                s=last.replace('{,}','').replace('{','').replace('}','').replace('\\,','').replace(',','')
                if 'e' in v:
                    m,x=v.split('e');ok=re.search(re.escape(m)+r'(?!\d)',s) and re.search(r'10\^'+str(int(x))+r'(?!\d)',s)
                else:ok=re.search(r'(?<![\d.])'+re.escape(v.lstrip('-'))+r'(?!\d|\.\d)',s)
                if not ok and '(' not in v and '#' not in v:print('  VALUE NOT PRINTED',name,v,'|',last[:90])
        elif t=='P':o.append('\\pic{'+r+'}')
        else:raise SystemExit(f'{name}: bad tag {t} {r[:60]}')
    if inp and inp!='F':o.append('\\end{practice}')
    out=f'exams/books/{name}.tex' if tst else f'exams/physics/{name}.tex'
    open(out,'w').write('\n'.join(o)+'\n')
    cf=f'exams/checks/physics_{name.replace("/","_")}.py'
    q=lambda s:s.replace('\\','/').replace('"',"'")
    open(cf,'w').write('from _phys import *\n'+'\n'.join(f'c({a},{v.lstrip("#")},{v!r})  # {q(n)}' for a,v,n in chk)+f'\nprint("ok physics_{name}",{len(chk)})\n# Idea answers, solved again by hand:\n'+'\n'.join('#  '+q(h) for h in hand)+'\n')
    r=subprocess.run(['python3',cf],capture_output=True,text=True,cwd='.')
    print(r.stdout.strip(),r.stderr.strip()[-600:])
    if noc:print('  NO CHECK:',*noc,sep='\n    ')
    print(' ',name,'examples',ex,'problems',pr,'mc',mc,{l:key.count(l) for l in 'ABCD'})
    return out
def build(path,name):
    n='ph_'+name.replace('/','_');ch=int(name[:2])%15 if name[:2].isdigit() else 1
    open(f'out/{n}.tex','w').write('\\documentclass[11pt,twoside]{article}\\newcommand{\\edition}{us}\\usepackage{exams/exams}\\begin{document}\\colorlet{orange}{c%d}'%ch+('\\input{exams/physics/phys}' if '/' in name else '')+f'\\input{{{path}}}\\printanswers\\end{{document}}')
    for i in range(2 if '/' in name else 1):r=subprocess.run(['pdflatex','-interaction=nonstopmode','-file-line-error','-output-directory=out',f'out/{n}.tex'],capture_output=True)
    L=r.stdout.decode('latin1');print('\n'.join(sorted(set(re.findall(r'(?m)^(?:\S+:\d+:.*|!.*|.*[Uu]ndefined.*|.*not found.*|Overfull .hbox \((?:[2-9]|\d\d+)[.\d]*pt.*)$',L)))[:15]))
    for f in glob.glob(f'out/{n}-*.png'):os.remove(f)
    subprocess.run(f'pdftoppm -r 62 -png out/{n}.pdf out/{n} && montage out/{n}-*.png -tile 5x -geometry +4+4 -background "#999" out/{n}.png && rm -f out/{n}-*.png',shell=True)
    print('  pages',subprocess.run(f'pdfinfo out/{n}.pdf | grep Pages',shell=True,capture_output=True,text=True).stdout.split()[1])
if __name__=='__main__':
    for a in sys.argv[1:]:build(conv(a),a)
