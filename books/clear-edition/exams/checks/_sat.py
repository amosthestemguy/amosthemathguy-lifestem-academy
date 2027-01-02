"""Shared tool for the SAT book checks (exams/sat, exams/books/sat/tests.tex). Built on _alg.py.
  M(question, right, [3 wrong], v, why)  four choices, maths    P(question, answer, v)  typed or open answer
  R(passage, stem, right, [3 wrong], why)  reading or writing question; stem is a letter from STEM or a full question
  G(question, answer)  short open grammar item, solved by hand
v: see _alg.py. Every maths v is computed from the problem.
finish(FILE): the .tex must hold exactly these problems. `python3 exams/checks/NAME.py write` writes them.
Every R question also goes to exams/checks/sat_src/NAME.json, from which sat_blind.py makes the second solving (choices in a new order, no key)."""
import _alg,json
from _alg import *
import re,sys,os,random
from fractions import Fraction as Fr
STEM=dict(w='Which word or phrase fits the blank best?',g='Which choice makes the text correct in standard English?',t='Which choice links the ideas best?',m='Which choice gives the main idea of the text?',p='What is the main purpose of the text?',s='Which choice describes how the text is built?',f='What is the job of the sentence in bold?',i='Which choice finishes the text most logically?')
RW=[]
def tb(rows,title='',al=None):
    """A small table for a passage."""
    n=len(rows[0]);al=al or 'l'+'c'*(n-1)
    return (f'{{\\footnotesize\\sffamily\\textbf{{{title}}}\\par}}' if title else '')+'{\\footnotesize\\sffamily\\setlength{\\tabcolsep}{4pt}\\renewcommand{\\arraystretch}{1.15}\\begin{tabular}{@{}'+al+'@{}}\\toprule '+' & '.join(f'\\textbf{{{u}}}' for u in rows[0])+'\\\\\\midrule '+'\\\\ '.join(' & '.join(map(str,r)) for r in rows[1:])+'\\\\\\bottomrule\\end{tabular}\\par}'
def barc(labels,vals,yl,title='',top=None,w='6.6cm',h='4cm'):
    """Bar graph. vals: a list, or a dict {series: list} for two series."""
    S=vals if isinstance(vals,dict) else {'':vals};top=top or max(max(v) for v in S.values())*1.18
    p=''.join('\\addplot[draw=none,fill=%s]coordinates{%s};'%(c,''.join(f'({{{l}}},{u})' for l,u in zip(labels,v))) for (k,v),c in zip(S.items(),('navy!75','orange!60')))
    leg='\\legend{'+','.join(S)+'}' if isinstance(vals,dict) else ''
    return (f'{{\\footnotesize\\sffamily\\textbf{{{title}}}\\par}}' if title else '')+'\\begin{tikzpicture}\\begin{axis}[ybar,width=%s,height=%s,ymin=0,ymax=%s,symbolic x coords={%s},xtick=data,enlarge x limits=%s,bar width=%s,ylabel={%s},ylabel style={font=\\scriptsize\\sffamily},tick label style={font=\\scriptsize\\sffamily},x tick label style={align=center},nodes near coords,every node near coord/.append style={font=\\tiny\\sffamily,black},ymajorgrids,grid style={rulec},axis lines*=left,legend style={font=\\scriptsize\\sffamily,draw=none,at={(.5,-.22)},anchor=north,legend columns=2},satleg]%s%s\\end{axis}\\end{tikzpicture}'%(w,h,top,','.join('{%s}'%l for l in labels),'.2' if len(labels)>2 else '.45','9pt' if isinstance(vals,dict) else '14pt',yl,p,leg)
def linec(xs,S,xl,yl,title='',w='6.6cm',h='4.2cm',top=None,extra=''):
    """Line graph. S: dict {series: list}."""
    top=top or max(max(v) for v in S.values())*1.15;st=('navy,thick,mark=*,mark size=1.6pt','orange,thick,dashed,mark=square*,mark size=1.6pt,mark options={solid}')
    p=''.join('\\addplot[%s]coordinates{%s};'%(c,''.join(f'({a},{b})' for a,b in zip(xs,v))) for v,c in zip(S.values(),st))
    leg='\\legend{'+','.join(S)+'}' if len(S)>1 else ''
    return (f'{{\\footnotesize\\sffamily\\textbf{{{title}}}\\par}}' if title else '')+'\\begin{tikzpicture}\\begin{axis}[width=%s,height=%s,ymin=0,ymax=%s,xtick={%s},xlabel={%s},ylabel={%s},label style={font=\\scriptsize\\sffamily},tick label style={font=\\scriptsize\\sffamily,/pgf/number format/1000 sep={}},grid=both,grid style={rulec},axis lines*=left,legend style={font=\\scriptsize\\sffamily,draw=none,at={(.5,-.38)},anchor=north,legend columns=2}%s]%s%s\\end{axis}\\end{tikzpicture}'%(w,h,top,','.join(map(str,xs)),xl,yl,extra,p,leg)
def R(psg,stem,right,wrong,why='',topic=''):
    assert len(wrong)==3 and len(set([right]+wrong))==4,(psg,right)
    if psg:
        n=len(re.sub(r'\\begin\{(tikzpicture|tabular)\}.*?\\end\{(tikzpicture|tabular)\}|\\[a-z]+|[{}$~]','',psg,flags=re.S).split());assert n<=160,(n,psg[:80])
    q=(f'\\psg{{{psg}}}' if psg else '')+f'\\ask{{{STEM.get(stem,stem)}}}'
    L.append((q,right,wrong,why,topic));RW.append((topic,psg,STEM.get(stem,stem),right,wrong))
def G(q,a,topic=''):L.append((q,a,None,'',topic))
def T(topic,q,right,wrong,v,why=''):M(q,right,wrong,v,why,topic)
def TP(topic,q,ans,v,why=''):
    chk(q,ans,v);L.append((q+'\\typeans',ans+(('. '+why) if why else ''),None,'',topic))
def TR(topic,psg,stem,right,wrong,why=''):R(psg,stem,right,wrong,why,topic)
def plainlen(s):
    s=re.sub(r'\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}',r'\1',s)
    return len(re.sub(r'\\[a-zA-Z]+|[{}$\\]','',s))
def lay(items,seed,cmd):
    X=random.Random(seed);nm=sum(1 for q in items if q[2]);lt=[]
    while len(lt)<nm:
        b=list('ABCD');X.shuffle(b)
        if lt and lt[-1]==b[0]:continue
        lt+=b
    o=[];g=0
    for q,s,w,why,tp in items:
        if w is None:an=s;Q=q
        else:
            l=lt[g];g+=1;w=w[:];X.shuffle(w);w.insert('ABCD'.index(l),s);rd='\\psg{' in q or '\\ask{' in q
            long=max(map(plainlen,w))>(30 if rd else 34) or any('tikz' in u for u in w) and False
            if rd and sum(map(plainlen,w))>50:long=True
            Q=q+('' if rd else '\\rule[-11pt]{0pt}{0pt}' if 'dfrac' in q[-45:] else '\\rule[-5pt]{0pt}{0pt}')+(' \\optsl' if long else ' \\opts')+''.join('{%s}'%u for u in w);an=l+(('. ' if cmd=='q' else ': ')+why if why else '')
        o.append(f'\\q{{{tp}}}{{{Q}}}{{{an}}}' if cmd=='q' else f'\\pr{{{Q}}}{{{an}}}')
    return o
def dump(name):
    d=ROOT+'exams/checks/sat_src';os.makedirs(d,exist_ok=True)
    if RW:json.dump(RW,open(f'{d}/{name}.json','w'),ensure_ascii=False,indent=0)
def letters(s):return {k:len(re.findall(r'\}\{'+k+r'(?:[.:][^{}]*|)\}?\n?',s)) for k in 'ABCD'}
def finish(file,seed=1,cols=2,key=''):
    f=ROOT+file;blk='\\begin{practice}'+('' if cols==2 else f'[{cols}]')+'\n'+'\n'.join(lay(L,seed,'pr'))+'\n\\end{practice}'
    if file.endswith('-99.tex'):new='\\topic{}{Exam Practice}\n\n\\key{'+key+'}\n'+blk+'\n'
    else:
        blk=blk.replace('Which choice makes the text correct in standard English?','Which choice is correct standard English?')
        s=open(f).read();assert '%PRACTICE' in s or '\\begin{practice}' in s,file
        blk=('\\Needspace{3.5in}\n' if RW and not any(q[2] is None for q in L) else '')+blk;new=re.sub(r'(\\[nN]eedspace\{3.5in\}\n)?\\begin\{practice\}.*?\\end\{practice\}|%PRACTICE',lambda m:blk,s,flags=re.S)
    if not RW:new=bars(re.sub(r'(?m)^(?!\\fs)(?=[^&\n]*\\frac[^&\n]*&)(?!\\(pr|ex|world|key|defn))',r'\\fs ',new.replace('\\begin{tabular}','\\begin{tabular}')))
    if 'write' in sys.argv[1:]:open(f,'w').write(new)
    elif open(f).read()!=new:say(file,'is not the same as this list')
    dump(os.path.basename(file)[:5]);b=_alg.bad
    print(file,len(L),'questions,',sum(1 for q in L if q[2]),'with choices;',f'{b} PROBLEMS' if b else 'all right');sys.exit(bool(b))
