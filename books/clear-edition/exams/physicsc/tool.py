#!/usr/bin/env python3
# python3 exams/physicsc/tool.py 01-01 ... (or a path): turns \mc{question}{right}{wrong}{wrong}{wrong}{reason} into \pr with \opts (letters spread evenly,
# numbers in order) and \mq{topic file}{...} into \q, writes and runs exams/checks/physicsc_NAME.py, builds out/pc_NAME.pdf and pictures of the pages.
# Check lines in the .tex file:  %! 19.6 ~ .5*g*2**2 ; x=3 ; assert x>2      19.6 is the printed number, and it must stand in the text just before.
import sys,re,os,random,subprocess,glob
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../..')
def args(s,i,n):
    o=[]
    while len(o)<n:
        while 1:
            while s[i] in ' \n\t':i+=1
            if s[i]=='%':i=s.index('\n',i);continue
            break
        assert s[i]=='{',('argument missing',s[i-200:i+80])
        d=0;j=i
        while 1:
            if s[j]=='\\':j+=2;continue
            d+=(s[j]=='{')-(s[j]=='}')
            if d==0:break
            j+=1
        o.append(s[i+1:j]);i=j+1
    return o,i
def num(x):
    x=x.replace('{,}','').strip();m=re.match(r'^\$?\s*(-?\s*[\d]*\.?\d+)(\\ten\{(-?\d+)\})?\s*\$?\s*(?:\\un\{[^{}]*\}|\\oh|\\%|s|°)?\s*\$?$',x)
    return float(m[1].replace(' ',''))*10**int(m[3] or 0) if m else None
def tops(path):
    b=re.search(r'exams/books/([\w-]+)/',path);T={}
    if b:
        c=t=0
        for l in open(f'exams/books/{b[1]}/contents.tsv'):
            p=l.rstrip('\n').split('\t')
            if p[0]=='#':c+=1;t=0
            elif p[0] and '-99' not in p[0]:t+=1;T[os.path.basename(p[0])[:-4]]=f'{c}.{t}'
    return T
def expand(path):
    s=open(path).read();T=tops(path);R=random.Random(path);bag=[];n=0
    while 1:
        m=re.search(r'\\m([cq])\s*(?=\{)',s)
        if not m:break
        k=m[1]=='q';a,e=args(s,m.end(),7 if k else 6);tp=a.pop(0) if k else '';a=[x.strip() for x in a]
        q,o,why=a[0],a[1:5],a[5];assert len(set(o))==4,q
        v=[num(x) for x in o]
        if None not in v:assert len(set(v))==4,q;p=sorted(o,key=num)
        else:
            if not bag:bag=[0,1,2,3];R.shuffle(bag)
            i=bag.pop();w=o[1:];R.shuffle(w);p=w[:i]+[o[0]]+w[i:]
        L='ABCD'[p.index(o[0])];body=q+' \\opts'+''.join('{'+x+'}' for x in p);ans=L+(f'. {why}' if why else '')
        s=s[:m.start()]+(f'\\q{{{T[tp]}}}{{{body}}}{{{ans}}}' if k else f'\\pr{{{body}}}{{{ans}}}')+s[e:];n+=1
    while 1:  # a picture that stands before the question text goes after it
        m=re.search(r'(\\pr|\\q\{[\d.]+\})\{\s*\\qp(?=\{)',s)
        if not m:break
        a,e=args(s,m.end(),1);j=s.index('\\opts',e);s=s[:m.start()]+m[1]+'{'+s[e:j].strip()+' \\qp{'+a[0]+'}'+s[j:];n+=1
    s=re.sub(r'\\tp\{(\d\d-\d\d)\}',lambda m:T.get(m[1],m[0]),s)
    U=r'(?:km|cm|mm|nm|m|s|ms|kg|g|N|J|kJ|W|kW|V|A|mA|C|T|H|F|Pa|rad|rev|Hz|h|min|L|N/m|m/s|rad/s|kg/m)'
    z='\n'.join(l if l.lstrip().startswith('%') or 'draw' in l else re.sub(r'(?<=\d) (?='+U+r'(?![A-Za-z]))','~',l) for l in s.split('\n'))
    if n or z!=s:open(path,'w').write(z)
H='''# Made by exams/physicsc/tool.py from the %%! lines in %s. Each near(printed, computed) recomputes a printed number.
from math import *
import sympy as sp
from sympy import symbols,diff,integrate,Rational,simplify
from mpmath import quad,findroot
g=10.0;k=9e9;e0=8.85e-12;mu0=4e-7*pi;G=6.67e-11;qe=1.6e-19;me=9.11e-31;mp=1.67e-27;ME=5.97e24;RE=6.37e6
def near(p,v,loose=0):
    m=p.lower().split('e')[0];d=len(m.split('.')[1]) if '.' in m else 0;ex=int(p.lower().split('e')[1]) if 'e' in p.lower() else 0
    t=.5*10**(ex-d)*1.03 if d or loose else abs(float(p))*.004+1e-9
    assert abs(float(p)-float(v))<=t,(p,float(v))
'''
def checks(path):
    s=open(path).read();o=[H%path];prev=0;bad=0
    for m in re.finditer(r'(?m)^\s*%!(.*)$',s):
        txt=s[max(0,min(prev,m.start()-500)):m.start()];prev=m.end()
        for st in m[1].split(';'):
            st=st.strip()
            if not st:continue
            z=re.match(r'^(-?[\d.]+(?:e-?\d+)?)\s*(~~?)\s*(.*)$',st)
            if z:
                a=z[1].lower().split('e')[0].lstrip('-')
                b=re.sub(r'\{,\}|(?<=\d)\\?,(?=\d{3})','',txt)
                if not re.search(r'(?<![\d.])'+re.escape(a)+r'(?![\d]|\.\d)',b):print('  NOT PRINTED:',st);bad+=1
                o.append(f'near({z[1]!r},{z[3]}{",1" if z[2]=="~~" else ""})')
            else:o.append(st)
    n=name(path);c=f'exams/checks/physicsc_{n}.py';o.append(f"print('{n} ok')");open(c,'w').write('\n'.join(o)+'\n')
    r=subprocess.run(['python3',c],capture_output=True,text=True)
    if r.returncode:print('  CHECK FAILED',' | '.join(r.stderr.strip().split('\n')[-3:]))
    return len(o)-2
def name(path):return os.path.basename(path)[:-4] if 'books' not in path else path.split('/')[2]+'_'+os.path.basename(path)[:-4]
def build(path):
    n='pc_'+name(path);s=open(path).read();nc=checks(path)
    pre='' if '\\input{exams/physicsc/pc}' in s else '\\input{exams/physicsc/pc}'
    open(f'out/{n}.tex','w').write('\\documentclass[11pt,twoside]{article}\\newcommand{\\edition}{us}\\usepackage{exams/exams}\\begin{document}\\colorlet{orange}{c1}'+pre+f'\\input{{{path}}}\\printanswers\\end{{document}}')
    for i in range(1 if 'books' not in path else 2):r=subprocess.run(['pdflatex','-interaction=nonstopmode','-file-line-error','-output-directory=out',f'out/{n}.tex'],capture_output=True)
    L=r.stdout.decode('latin1');e='\n'.join(sorted(set(re.findall(r'(?m)^(?:\S+:\d+:.*|!.*|.*Undefined.*|.*not found.*|Overfull .hbox \((?:[5-9]|\d\d+)[.\d]*pt.*)$',L)))[:12])
    if e:print(e)
    for f in glob.glob(f'out/{n}-*.png'):os.remove(f)
    subprocess.run(f'pdftoppm -r 64 -png out/{n}.pdf out/{n}',shell=True)
    ex=len(re.findall(r'\\(?:ex|fx|wx|wf)\b',s));pr=len(re.findall(r'\\prx?\b|\\q\{',s));mc=len(re.findall(r'\\opts',s))
    pg=len(glob.glob(f'out/{n}-*.png'));key=''.join(re.findall(r'\}\{([ABCD])(?=[.}])',s))
    fl=' '.join(x for x,y in((f'FEW EX',ex<10),('FEW PR',pr<20),('FEW MC',mc<8)) if y and '-99' not in path and 'books' not in path)
    print(n,'pages',pg,'ex',ex,'pr',pr,'mc',mc,{l:key.count(l) for l in 'ABCD'},'checks',nc,fl)
if __name__=='__main__':
    for a in sys.argv[1:]:
        p=a if a.endswith('.tex') else f'exams/physicsc/{a}.tex'
        try:expand(p);build(p)
        except AssertionError as x:print(p,'ERROR',x)
    P=[x for a in sys.argv[1:] for x in sorted(glob.glob('out/pc_'+name(a if a.endswith('.tex') else a+'.tex')+'-*.png'))[:None if '-99' in a or 'books' in a else -1]]
    for f in glob.glob('out/pcm_*.png'):os.remove(f)
    for i in range(0,len(P),8):subprocess.run(['montage']+P[i:i+8]+['-tile','4x','-geometry','+3+3','-background','#999',f'out/pcm_{i//8}.png'])
