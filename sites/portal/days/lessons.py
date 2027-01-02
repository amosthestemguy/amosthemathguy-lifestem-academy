# python3 lessons.py pfin-1 [folder of source books] : checks pfin-1.txt and makes pfin-1.js, for courses that need no set book.
# The number after the dash is the term. Every sum is worked out again. With a folder of .txt books, every quotation in straight double quotes is looked up in them.
import re,json,html,sys,glob,os
K=sys.argv[1];M=int(K.split('-')[1]);bad=0;D={};d=None
norm=lambda x:re.sub(r'\s+',' ',re.sub(r'[^a-z ]','',re.sub(r'[\s—\-\n]+',' ',re.sub(r'\d+:\d+','',x.lower()))))
SRC=' '.join(norm(open(f,encoding='utf-8').read()) for f in glob.glob(os.path.join(sys.argv[2],'*.txt'))) if len(sys.argv)>2 else ''
def err(*a):
    global bad;bad+=1;print(*a)
num=lambda s:float(re.sub(r'[$₦£%,]','',s))
def sums(k,x):
    n=0
    for a,b in re.findall(r'(?<![\d.])((?:\(?[$₦£]?\d[\d,]*\.?\d*\)?)(?: [×÷+−] \(?[$₦£]?\d[\d,]*(?:\.\d+)?\)?)+) = ([$₦£]?\d[\d,]*(?:\.\d+)?)',x):
        e=re.sub(r'[$₦£,]','',a).replace('×','*').replace('÷','/').replace('−','-')
        if e.count('(')!=e.count(')'):e=e.replace('(','').replace(')','')
        v=eval(e);b2=num(b);dp=len(b.split('.')[1]) if '.' in b else 0;n+=1
        if abs(v-b2)>.5*10**-dp+1e-9 or (dp==0 and abs(v-b2)>1e-6):err(k,'sum:',a,'=',b,'but',v)
    return n
S=P=0;TEXT={};BOOK=None;SUBJ=re.match('[a-z]+',K)[0];MATH=SUBJ in('pfin','ent','acc','eco','mgt','mkt','mon','biz')
for l in open(K+'.txt',encoding='utf-8'):
    l=l.rstrip('\n')
    if l.startswith('# text: '):
        BOOK=l[8:].split(' | ');b=open(BOOK[0]+'.js',encoding='utf-8').read();TEXT=json.loads(b[b.index('=',b.index('TEXTS.'))+1:].rstrip().rstrip(';'))
        sec=lambda a,b:' '.join(x[1]+' '+(x[2] if len(x)>2 else '') for n in range(a,b+1) for x in TEXT[str(n)]);SRC+=' '+norm(sec(1,len(TEXT)))
    if l.startswith('# part '):n,t=l[7:].split(' ',1);BOOK[2:]=[{**(BOOK[2] if len(BOOK)>2 else {}),n:t}]
    if not l or l[0]=='#':continue
    if l[:2]=='==':k,t=l[3:].split(' ',1);d=D[k]={'t':t};continue
    c,x=l[0],l[2:];assert l[1]==' ',l
    if SRC and c!='C':
        for q in re.findall(r'"([^"]+)"',x):
            if norm(q).strip() not in SRC:err(k,'quotation not found:',q)
    S+=sums(k,x);w=x.split(' | ')
    if c in'BDTN':d.setdefault(c,[]).append(x)
    elif c=='W':w=x.split(' = ',1);assert len(w)==2,l;d.setdefault(c,[]).append(w)
    elif c=='R':d[c]=[int(i) for i in (x.split('-')*2)[:2]]
    elif c=='S':d[c]=[[int(i) for i in (y.split('-')*2)[:2]] for y in x.split(', ')]
    elif c=='E':
        assert len(w)>=2,l;d.setdefault(c,[]).append(w)
        for y in w[1:]:
            for z in re.split(r' ?(?:\. \. \.|…) ?',y.replace(' / ',' ')):
                if SRC and norm(z).strip() not in SRC:err(k,'passage not found:',z[:80])
    elif c=='F':assert len(w)==3,l;d.setdefault(c,[]).append(w)
    elif c in'QLC':assert len(w)==2,l;d.setdefault(c,[]).append(w)
    elif c=='G':
        g=[y.split(' ; ') for y in w[1:]];assert len(g)>=2,l
        if len({len(y) for y in g})!=1:err(k,'table rows are not the same length:',w[0])
        cell=lambda t:num(t.replace('−','-')) if re.fullmatch(r'[−-]?[$₦£]?\d[\d,]*(\.\d+)?%?',t) else None
        if g[-1][0].startswith('Total'):
            for j in range(1,len(g[0])):
                t=cell(g[-1][j]);v=[cell(y[j]) for y in g[1:-1]]
                if t is not None and abs(sum(a or 0 for a in v)-t)>.0051:err(k,'table total:',w[0],g[0][j],'is',sum(a or 0 for a in v))
        d.setdefault(c,[]).append([w[0],g])
    elif c=='X':assert len(w)>=3,l;d.setdefault(c,[]).append(w)
    elif c=='P':
        assert len(w)==4,l;v=eval(w[3]);P+=1
        if abs(v-num(w[1]))>.0051:err(k,'answer:',w[0],w[1],'but',v)
        d.setdefault(c,[]).append(w[:3])
    elif c=='Z':
        assert len(w)==6,l
        if len(set(w[1:5]))!=4:err(k,'choices repeat',w)
        d.setdefault(c,[]).append(w)
    else:raise SystemExit(l)
if list(D)!=[f'{w}.{n}' for w in range(8*M-7,8*M+1) for n in range(1,6)]:err('days are missing or out of order')
for k,d in D.items():
    if k[-1]=='5' and len(d.get('Z',[]))!=10:err(k,'quiz',len(d.get('Z',[])))
    if (MATH and k[-1]=='3' or SUBJ=='sci' and k[-1]=='4') and len(d.get('P',[]))+len(d.get('F',[]))<8:err(k,'practice',len(d.get('P',[])))
    if d.get('P') and d.get('F'):err(k,'use P or F on one day, not both')
    if SUBJ=='eng' and k[-1]=='2' and len(d.get('F',[]))+len(d.get('Z',[]))<10:err(k,'practice',len(d.get('F',[])))
    if d.get('E') and not d.get('C'):err(k,'a passage needs a source line C')
    if 'R' in d:
        d['m']=max(5,5*round(len(sec(*d['R']).split())/150/5))
        if 'S' in d:d['s']=max(5,5*round(sum(len(sec(*r).split()) for r in d['S'])/150/5))
        if len(sec(*d['R']).split())>3000:err(k,'the reading is too long:',len(sec(*d['R']).split()),'words')
    if not d.get('B'):err(k,'no opening line B')
    if MATH and k[-1]=='2' and not d.get('C') and not re.search(r'\b\d+:\d+',json.dumps(d)):err(k,'a story day needs a source line C or a Bible reference')
    m=re.search(r'\b(dice|poker|casino|lottery|gambl\w*|betting|roulette|coin toss)\b',json.dumps(d),re.I)
    if m:err(k,'do not use:',m[0])
q=lambda o:html.escape(re.sub(r'"([^"]+)"',r'“\1”',o).replace("'",'’'),quote=False) if isinstance(o,str) else [q(x) for x in o] if isinstance(o,list) else {a:q(b) for a,b in o.items()} if isinstance(o,dict) else o
out={k:{f:([[q(a),b] for a,b in v] if f=='C' else v if f in'RSms' else q(v)) for f,v in d.items()} for k,d in D.items()}
open(K+'.js','w',encoding='utf-8').write(f'// Made by days/lessons.py from {K}.txt\nDAYS["{K}"]={{'+(f'text:{json.dumps(BOOK[0])},book:{json.dumps(q(BOOK[1]),ensure_ascii=False)},names:{json.dumps(q(BOOK[2]) if len(BOOK)>2 else 0,ensure_ascii=False)},' if BOOK else '')+'days:'+json.dumps(out,ensure_ascii=False,separators=(',',':'))+'};\n')
W=sum(len(re.findall(r'\w+',l)) for l in open(K+'.txt',encoding='utf-8') if l[0] not in '#C')
print(K,len(D),'days,',P+sum(len(d.get('F',[])) for d in D.values()),'practice problems,',S,'sums checked,',W,'words,',bad,'problems')
