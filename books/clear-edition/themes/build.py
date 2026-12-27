#!/usr/bin/env python3
"""python3 themes/build.py SLUG [passes]  -> out/theme-SLUG.pdf   One theme from end to end: every lesson, then its two workbook pages.
Lessons are read from the volumes; workbook sheets from kdp/wb (every answer there is checked by code)."""
import sys,re,os,glob,pickle,subprocess,importlib.util
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..');sys.path[:0]=['kdp/wb','kdp']
spec=importlib.util.spec_from_file_location('wbb',os.getcwd()+'/kdp/wb/build.py');wb=importlib.util.module_from_spec(spec);cwd=os.getcwd();spec.loader.exec_module(wb);os.chdir(cwd)
sys.path.append(cwd+'/themes');from series import T
args=wb.args
def path(c):
    k,n=c[0],c[1:]
    if k=='f': p=glob.glob(f'vol1/{n}.tex')+glob.glob(f'foundations/topics/{n}.tex')
    elif k in 'ag': p=glob.glob(f"{'vol2' if k=='a' else 'vol3'}/*-{n}.tex")
    elif k=='s': p=[f'ss/topics/{n}.tex']
    else: p=[f"exams/{dict(c='calculus',p='precalculus',l='algebra',t='statistics',m='collegemath')[k]}/{n}.tex"]
    assert len(p)==1 and os.path.exists(p[0]),c
    return p[0]
SHEETS={}
def sheetof(c):
    src=dict(f='foundations',a='vol2',g='vol3',s='ss').get(c[0])
    if not src: return None
    if src not in SHEETS:
        fs=glob.glob(f'kdp/wb/{src}/*.py')+['kdp/wb/api.py'];h=str(sorted((f,os.path.getmtime(f)) for f in fs));pk=f'out/sheets-{src}.pickle'
        try: k,d=pickle.load(open(pk,'rb'));assert k==h
        except Exception: d=dict(wb.load(src,[]));pickle.dump((h,d),open(pk,'wb'))
        SHEETS[src]=d
    return SHEETS[src].get(os.path.basename(path(c))[:-4])
from fresh import make,norm
TAG=r'\enspace{\footnotesize\sffamily\color{side}(%s)}'
def printed(p):
    """every problem already printed in a lesson file"""
    s=open(p).read();return {norm(wb.args(s,m.end(),1)[0]) for m in re.finditer(r'\\(?:pr|ex|exfig)\s*(?=\{)',s) if wb.args(s,m.end(),1)}
US={'centre':'center','centres':'centers','metre':'meter','metres':'meters','kilometre':'kilometer','kilometres':'kilometers','centimetres':'centimeters','litre':'liter','litres':'liters','colour':'color','colours':'colors','trapezium':'trapezoid'}
def clean(s):
    """one voice for the whole series: no exam labels, American spelling"""
    s=re.sub(r'\((?:Exam|WAEC|JAMB|NECO|JSC|BECE|WASSCE|Common Entrance) style\)[ ~]*','',s)
    for a,z in (('On the exam','On a test'),('Exam work','Harder Problems'),('In exams a new one','A new one'),('The other \\textbf{divisibility rules} are at the back of this book.','The other \\textbf{divisibility rules} work the same way.')):s=s.replace(a,z)
    f=lambda m:US[m[0].lower()].capitalize() if m[0][0].isupper() else US[m[0]]
    return re.sub(r'(?i)(?<![\\{=,a-z])\b('+'|'.join(sorted(US,key=len,reverse=True))+r')\b(?![}=])',f,s)
def lesson(c,num,q,first):
    """the lesson file with its new number, without its old chapter heading"""
    s=clean(open(path(c)).read())
    if c[0]=='f':s=s.replace('\\ftab','\\ftabf')   # two source books use one name for two tables
    if c=='a106':s=re.sub(r'\\fr(?![a-z])',r'\\frm',s)
    m=re.search(r'(?m)^[^%\n]*?(\\chap\s*(?:\[[^]]*\])?\s*)(?=\{)',s)
    if m:
        a=m.end();j=a
        for _ in 1,2:
            while s[j]!='{':j+=1
            d=0
            while 1:
                if s[j]=='\\':j+=2;continue
                d+=(s[j]=='{')-(s[j]=='}');j+=1
                if d==0:break
        s=s[:m.start(1)]+s[j:]
    m=re.search(r'\\topic\s*(?=\{)',s);old,ti=args(s,m.end(),2);w='{%s}{%s}'%(old,ti);z=s.index(w,m.end())+len(w)
    v={'a':'vol2','g':'vol3','s':'ss'}.get(c[0],'us')
    open(q,'w').write(f'\\def\\srcbook{{{v}}}\\def\\srcnum{{{old if old.isdigit() else 0}}}\n'+first+s[:m.start()]+f'\\topic{{{num}}}{{{ti}}}'+s[z:])
    return ti
def main(b,n,mode=''):
    J=T[b];G=f'themes/gen/{b}';os.makedirs(G,exist_ok=True)
    for f in glob.glob(G+'/*.tex'):os.remove(f)
    L=[]
    for ci,(ct,big,ls) in enumerate(J['ch'],1):
        for ti,c in enumerate(ls.split(),1):
            c,_,par=c.partition('~');num=f'{ci}.{ti}';q=f'{G}/{ci:02d}-{ti:02d}.tex'
            L.append(dict(c=c,par=par,num=num,q=q,ci=ci,t=lesson(c,num,q,f'\\chap{{{ci}}}{{{ct}}}\n' if ti==1 else ''),sh=sheetof(c)))
    codes=[x['c'] for x in L];assert len(set(codes))==len(codes),'a lesson is in twice'
    subprocess.run(['python3','review.py','themes/'+b],check=True)
    seen=set()
    for x in L:
        seen|=printed(x['q'])
        if x['sh']: seen|={norm(z[0]) for k in 'PMWX' for z in x['sh'][k]}
    # Power Practice (one set per chapter) and the Mastery Test: new problems
    for x in L: x['new']=make(x['c'],13,seen,b);seen|={norm(z[0]) for z in x['new']}
    power={}
    for ci in range(1,len(J['ch'])+1):
        X=[x for x in L if x['ci']==ci and x['new']]
        if not X: continue
        k=min(10,max(4,36//len(X)));P=[(q+TAG%x['num'],a) for x in X for q,a in x['new'][:k]];power[ci]=len(P)
        open(f'{G}/power{ci:02d}.tex','w').write('\\topic{}{Power Practice}\n\\key{Every problem here is new. Work quickly and neatly. The number in brackets is the lesson. If you miss two from the same lesson, read its examples again.}\n\\begin{practice}\n'+'\n'.join(r'\pr{%s}{%s}'%z for z in P)+'\n\\end{practice}\n')
    back=[[] for _ in range(len(L)+20)]
    for i,x in enumerate(L):
        if x['sh']:
            for d,k in ((2,0),(6,1)):back[i+d].append((x['num'],)+tuple(x['sh']['X'][k][:2]))
    # macros of the workbook, without its page set-up
    mac=[l for l in open('kdp/wb/wb.sty').read().split('\n') if not re.match(r'\\(ProvidesPackage|geometry|setlength\{\\headwidth|fancyhead|hypersetup)',l)]
    mac='\n'.join(mac).replace('black!75','navy').replace('colback=black!5,colframe=black!5','colback=tint,colframe=tint').replace('black!70}','navy}')
    i=mac.index(r'\newcommand{\wbtopic}');j=mac.index(r'\newcommand{\wbchap}');mac=mac[:i]+mac[j:]
    open(G+'/wbmac.sty','w').write(mac)
    tight=set(open(f'themes/tight/{b}.txt').read().split()) if os.path.exists(f'themes/tight/{b}.txt') else set()
    allt=mode=='all';job=f'theme-{b}'+('-'+mode if mode else '')
    esc=J['title'];icons=J['icons']
    o=[r'\documentclass[11pt,twoside]{article}\newcommand{\edition}{us}\usepackage{exams/exams}\usepackage{%s/wbmac}\usepackage{themes/theme}\begin{document}'%G]
    nex=0
    for ci,(ct,big,ls) in enumerate(J['ch'],1):
        items=''.join(r'\item[%s] %s'%(x['num'],x['t']) for x in L if x['ci']==ci);ic=','.join(icons[(ci-1+k)%len(icons)] for k in range(3))
        o.append(r'\thopener{%d}{%s}{%s}{%s}'%(ci,ic,big,items))
    pool=[]
    o.append('%%FRONT%%')
    # where to begin: the third saved problem of every lesson that has one
    st=[(x['num'],)+tuple(x['sh']['X'][2][:2] if x['sh'] else x['new'][12]) for x in L if x['sh'] or len(x['new'])>12]
    if len(st)>24: st=[st[round(k*(len(st)-1)/23)] for k in range(24)]
    o.append(r'\thstart{'+'\n'.join(r'\q{%s}{%s}{%s}'%z for z in st)+'}')
    o.append(r'\examcontents');count=0
    for i,x in enumerate(L):
        base=os.path.basename(x['q']);o.append(r'\renewcommand{\lbfile}{review/themes/%s/%s}'%(b,base));o.append(('\\tightlesson{' if allt or (mode!='none' and base[:-4] in tight) else '\\lesson{')+x['q']+'}')
        if x['sh']:
            s,_a,nq=wb.sheet(dict(x['sh'],key=x['num']),x['num'],x['t'],back[i],'theme');s=re.sub(r'\\wbtopic\{.*?\}\{\}(?=\n|$)',lambda m:r'\thsheet{%s}{%s}'%(x['num'],x['t']),s,count=1)
            s=re.sub(r'If you missed more than 3, study lesson \S+ in the textbook\.',f'If you missed more than 3, study the examples in {x["num"]} once more.',s)
            t=x['sh'];an=[('Example','; '.join(t['F'][2]))]+[(str(k+1),z[1]) for k,z in enumerate(t['P']+t['M']+t['W'])];k=len(an)
            an+=[(str(k+r),z[2]) for r,z in enumerate(back[i])];assert len(an)-1==nq
            o.append(s+r'\immediate\write\ansfile{\unexpanded{\answb '+''.join(r'\ans{%s}{%s}'%z for z in an)+'}}');count+=nq
        if (i+1==len(L) or L[i+1]['ci']!=x['ci']) and x['ci'] in power:o.append(r"\renewcommand{\lbfile}{none}\lesson{%s/power%02d.tex}"%(G,x['ci']))
        if (i+1==len(L) or L[i+1]['ci']!=x['ci']) and os.path.exists(f"review/themes/{b}/mix{x['ci']:02d}.tex"):o.append(r"\renewcommand{\lbfile}{none}\tightlesson{review/themes/%s/mix%02d.tex}"%(b,x['ci']))
    # mastery test: from the matching sheet of another volume, or a practice problem this book has not used elsewhere
    mt=[]
    for x in L:
        p=sheetof(x['par']) if x['par'] else None
        if p:
            z=[q for q in p['P'] if len(q[0])<170 and 'grid' not in q[0]];mt+=[(x['num'],)+tuple(z[len(z)//2][:2])]
        for y in x['new'][10:12] if len(L)<26 else x['new'][10:11]: mt.append((x['num'],)+y)
    mt+=[y for z in back[len(L):] for y in z];mt.sort(key=lambda y:[int(k) for k in y[0].split('.')])
    J['mt']=len(mt)
    if len(mt)>=10:o.append(r'\thtest{%d}{'%len(mt)+'\n'.join(r'\q{%s}{%s}{%s}'%z for z in mt)+'}')
    o.append(r'\printanswers'+(r'\thtestans' if len(mt)>=10 else '')+r'\thend\input{foundations/back/license}\end{document}')
    txt='\n'.join(o);np=sum(len(re.findall(r'\\pr\s*\{',open(x['q']).read())) for x in L);nx=sum(len(re.findall(r'\\ex(?:fig)?\s*\{',open(x['q']).read())) for x in L);np+=sum(len(re.findall(r'\\pr\s*\{',open(f).read())) for f in glob.glob(f'review/themes/{b}/*.tex'));tot=np+count+len(st)+len(mt)+sum(power.values())
    open(f'out/theme-{b}.stat','w').write(f'{len(J["ch"])} {len(L)} {nx} {tot} {sum(1 for x in L if x["sh"])}')
    fr=r'\def\nsheets{%d}'%sum(1 for x in L if x['sh'])+r'\thcover{%s}{%s}{%d chapters\quad %d lessons\quad %s examples\quad %s problems with answers}{%s}'%(J['title'],J['sub'],len(J['ch']),len(L),f'{nx:,}',f'{tot//10*10:,}',','.join(f'{k}/{v}' for k,v in enumerate(icons[:6])))+r'\def\nsheets{%d}\input{themes/howto}'%sum(1 for x in L if x['sh'])
    txt=clean(txt.replace('%%FRONT%%',fr))
    open(f'out/{job}.tex','w').write(txt)
    for _ in range(n):r=subprocess.run(['pdflatex','-interaction=nonstopmode','-file-line-error','-output-directory=out',f'out/{job}.tex'],capture_output=True);G2=r.stdout.decode('latin1')
    if mode:
        k0=None;d={}
        for k,p in re.findall(r'(?:LASTPAGE|SHEET) (\S+) (\d+)',G2):d[k]=int(p)-(k0 or 0);k0=int(p)
        return {os.path.basename(k)[:-4]:v for k,v in d.items() if '/gen/' in k and 'power' not in k}
    open(f'out/theme-{b}.txt','w').write(G2)
    print(b,len(L),'lessons,',nx,'examples,',np,'practice and review +',sum(power.values()),'new +',count,'workbook problems, start',len(st),'test',len(mt),'| no sheet:',[x['c'] for x in L if not x['sh']],(re.findall(r'\((\d+) pages',G2) or ['NO PDF'])[-1],'pages')
    prev=None;last=dict(re.findall(r'(LASTPAGE \S+|SHEET \S+) (\d+)',G2));seq=re.findall(r'(?:LASTPAGE|SHEET) (\S+) (\d+)',G2)
    for (k0,p0),(k1,p1) in zip(seq,seq[1:]):
        if not '/' in k1 and int(p1)-int(p0)!=2:print('  SHEET',k1,int(p1)-int(p0),'pages')
    print('\n'.join('  '+l for l in sorted(set(re.findall(r'(?m)^(?:\S+:\d+:.*|!.*|.*[Uu]ndefined.*|.*not found.*|Overfull .hbox \((?:[5-9]|\d\d+)[.\d]*pt.*)$',G2)))[:20]))
if __name__=='__main__':
    b=sys.argv[1]
    if sys.argv[2:]==['tight']:   # find the lessons that lose a page when set a little tighter
        import concurrent.futures as cf
        A=main(b,1,'none');Z=main(b,1,'all');os.makedirs('themes/tight',exist_ok=True)
        t=sorted(k for k in A if Z.get(k,99)<A[k]);open(f'themes/tight/{b}.txt','w').write('\n'.join(t)+'\n');print(b,'tight:',len(t),'of',len(A))
    else: main(b,int((sys.argv+['3'])[2]) if len(sys.argv)>2 else 3)
