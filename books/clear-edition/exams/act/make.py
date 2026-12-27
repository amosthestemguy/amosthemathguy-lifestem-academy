#!/usr/bin/env python3
"""python3 exams/act/make.py : exams/act/src/*.txt -> exams/act/CC-TT.tex, exams/books/act/tests.tex, exams/checks/act_*.py, exams/act/src/blind.txt
Line marks: 'T n Title' topic; 'D Term: def' ; 'K key' ; 'S skill' ; 'P n' / '/P' practice ; '@w'/'@m'/'@f' example (words, maths, maths+FIG) with rows 'left || note';
'Q text => answer' ; '?? text' then '*right', 3 lines '-wrong', '!reason' ('??=' keeps the order; 'No Change' stays first);
'= python' a check on the item above (a value is compared with the answer, a truth value must be True). Other lines are plain LaTeX."""
import re,os,glob,random
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../..')
def quo(s):
    n=[0]
    def f(m):n[0]^=1;return '``' if n[0] else "''"
    return re.sub('"',f,s)
class Let:
    def __init__(s,seed):s.r=random.Random('act7'+seed);s.c=[0]*4;s.last=[]
    def pick(s,al):
        if len(s.last)>1 and s.last[-1]==s.last[-2] and len(al)>1:al=[a for a in al if a!=s.last[-1]]
        m=min(s.c);w=[1/(1+s.c[a]-m)**2.5 for a in al];return s.r.choices(al,w)[0]
    def add(s,a):s.c[a]+=1;s.last.append(a)
def hopt(h):
    m=re.search(r'\\par A~~(.*?)\\quad B~~(.*?)\\quad C~~(.*?)(?:\\quad D~~(.*))?$',h,re.S)
    if not m or sum(vis(x or '') for x in m.groups())<=70:return h
    return h[:m.start()]+''.join('\\par\\hangindent=2.7em\\hangafter=1\\hspace*{1.4em}\\textsf{%s}~~%s'%(l,x.strip()) for l,x in zip('ABCD',m.groups()) if x)+'\\par\\vspace{2pt}'
vis=lambda t:len(re.sub(r'\\(?:dfrac|frac)\{([^}]*)\}\{([^}]*)\}',r'\1',t).replace('$','').replace('\\','').replace('{','').replace('}',''))
allc=[0]*4;blind=[];key=[];stats={}
def run(src):
    name=os.path.basename(src)[:-4];test=name[0]=='t';L=Let(name);out=['\\input{exams/act/act.sty}'];chk=[];lines=open(src).read().split('\n');i=0;cur=None;n=nm=ne=0;sec=''
    B=[];num=0
    while i<len(lines):
        l=lines[i];i+=1
        if l.startswith('%%'):continue
        if l.startswith('T '):
            m=re.match(r'T (\d+\.\d+ )?(.*)',l);out.append('\\topic{%s}{%s}'%((m[1] or '').strip(),m[2]));continue
        if l.startswith('D '):
            D=[l]
            while i<len(lines) and lines[i].startswith('D '):D.append(lines[i]);i+=1
            out.append('\\begin{definitions}\n'+'\n'.join('\\defn{%s}{%s}{}'%tuple(quo(d[2:]).split(': ',1)) for d in D)+'\n\\end{definitions}');continue
        if l.startswith('K '):out.append('\\key{'+quo(l[2:])+'}');continue
        if l.startswith('S '):out.append('\\skill{'+quo(l[2:])+'}');continue
        if re.match(r'P \d$',l):out.append('\\begin{practice}['+l[2]+']');continue
        if l=='/P':out.append('\\end{practice}');continue
        if re.match(r'@[wmf] ',l):
            k=l[1];h=l[3:];rows=[]
            while '||' not in lines[i]:assert lines[i].strip(),(src,i,l);h+=' '+lines[i];i+=1
            while i<len(lines) and lines[i].strip() and '||' in lines[i]:rows.append(lines[i].split('||'));i+=1
            fig=''
            if k=='f':
                assert lines[i].startswith('FIG'),(src,i,l);fig=lines[i][3:];i+=1
                while lines[i].strip() and not lines[i].startswith('= '):fig+='\n'+lines[i];i+=1
            body='\\\\\n'.join((quo(a.strip()) if k=='w' else ('\\fs ' if re.search(r'\\d?frac',a) else '')+a.strip())+' & '+quo(b.strip()) for a,b in rows)
            assert rows,(src,i,l)
            out.append({'w':'\\exw','m':'\\ex','f':'\\exfig'}[k]+'{'+quo(hopt(h))+'}{\n'+body+'}'+('{'+fig+'}' if k=='f' else ''));ne+=1;cur=('ex',None,h);continue
        if l.startswith('SEC '):sec=l[4:];num=0;out.append('\\startexam{%s}'%sec);L=Let(name+sec);B.append('### '+name+' '+sec);continue
        if l.startswith('Q '):
            q=l[2:]
            while '=>' not in q:q+='\n'+lines[i];i+=1
            q,a=q.rsplit('=>',1);out.append(('\\prn' if re.match(r'12-|13-0[1-8]',name) or name=='11-04' and re.match(r' ?\$?P\(|Are ',q) or 'in this lesson' in q else '\\pr')+'{%s}{%s}'%(quo(q.strip()),quo(a.strip())));n+=1;num+=1;cur=('pr',a.strip(),q);continue
        if l.startswith('??'):
            for u,v in (('{G}','Which choice makes the sentence most grammatically acceptable?'),('{C}','Which choice is least wordy and most clear in context?'),('{T}','Which transition word or phrase is most logical in context?'),('{P}','Which choice fits the style and tone of the essay best?')):l=l.replace(u,v)
            keep=l[2:3]=='=';q=l[3 if keep else 2:].strip()
            while not re.match(r'[*-]',lines[i]):q+='\n'+lines[i];i+=1
            o=[]
            while i<len(lines) and re.match(r'[*-]',lines[i]):o.append(lines[i]);i+=1
            why=''
            if i<len(lines) and lines[i].startswith('!'):why=lines[i][1:].strip();i+=1
            assert len(o)==4 and sum(x[0]=='*' for x in o)==1,(src,i,q,o)
            r=[x for x in o if x[0]=='*'][0][1:].strip();ot=[x[1:].strip() for x in o]
            assert len(set(ot))==4,(src,q,ot)
            nc=any(x=='No Change' for x in ot)
            if keep:a=ot.index(r);op=ot
            else:
                w=[x for x in ot if x!=r and x!='No Change'];L.r.shuffle(w)
                if nc:
                    if r=='No Change':a=0;op=[r]+w
                    else:a=L.pick([1,2,3]);op=['No Change']+w;op.insert(a,r)
                else:a=L.pick([0,1,2,3]);op=w;op.insert(a,r)
            L.add(a);allc[a]+=1;num+=1;n+=1;nm+=1
            tag=''
            if test:
                m=re.match(r'(\S+) (\w+)\|\s*',q);tag=m[1];stats[(sec,m[2])]=stats.get((sec,m[2]),0)+1;q=q[m.end():]
            B.append(f'{num}. {q}\n'+'\n'.join('   '+'ABCD'[j]+' '+x for j,x in enumerate(op)));key.append((name+sec,num,'ABCD'[a]))
            row=max(vis(x) for x in op)<=11 and sum(vis(x) for x in op)<=34
            O=('\\opts' if row else '\\optst')+''.join('{'+quo(x)+'}' for x in op);why=quo(why);q=quo(q)
            g='\\rule[-5pt]{0pt}{0pt} ' if row else ''
            out.append(('\\q{%s}{%s%s}{%s}' if test else '%s\\pr{%s%s}{%s}')%(tag,q,g+O,'ABCD'[a]+('. ' if test else ': ')*bool(why)+why));cur=('mc',r,q,[x for x in ot if x!=r]);continue
        if l.startswith('= '):
            chk.append((cur,l[2:]));continue
        out.append(quo(l) if not l.lstrip().startswith(('\\draw','\\node','\\addplot')) else l)
    s='\n'.join(out)+'\n'
    if not test:open(f'exams/act/{name}.tex','w').write(s)
    if B:blind.append(f'## {name}\n'+'\n'.join(B))
    if chk:
        f=open(f'exams/checks/act_{name}.py','w');f.write('# made by exams/act/make.py from exams/act/src/%s.txt: every check recomputes the answer from the question\nimport os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))\nfrom _act import *\n'%name)
        for c,e in chk:f.write('# '+re.sub(r'\s+',' ',c[2])[:150]+'\n'+(f'T({c[1]!r},lambda A:({e}),{c[3] if len(c)>3 else []!r})\n'))
        f.write("print('ok',N[0])\n");f.close()
    print(name,'ex',ne,'q',n,'mc',nm,'letters',L.c,'checks',len(chk));return s,n,nm
tot=[0,0];T=''
for f in sorted(glob.glob('exams/act/src/*.txt')):
    if os.path.basename(f)=='blind.txt':continue
    s,n,m=run(f);tot[0]+=n;tot[1]+=m
    if os.path.basename(f)[0]=='t':T+=s
if T:open('exams/books/act/tests.tex','w').write(T)
B=os.environ.get('BLIND')
if B:open(B,'w').write('\n\n'.join(blind));open(B+'.key','w').write('\n'.join(' '.join(map(str,k)) for k in key))
print('questions',tot,'letters',allc,stats)
