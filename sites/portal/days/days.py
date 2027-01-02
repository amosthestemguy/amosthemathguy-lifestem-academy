# python3 days.py : checks lit7-1.txt and makes lit7-1.js. The meaning of each letter is on line 2 of the .txt file.
import re,json,html
B=open('pilgrim.js',encoding='utf-8').read();T=json.loads(B[B.index('TEXTS.pp=')+9:].rstrip().rstrip(';'))
norm=lambda x:re.sub(r'[^a-z0-9 ]','',re.sub(r'[\s—\n]+',' ',x.lower().replace('-',' ')))
sec=lambda a,b:' '.join(x[1]+' '+(x[2] if len(x)>2 else '') for n in range(a,b+1) for x in T.get(str(n),[]));ALL=norm(sec(1,404));bad=0;D={};d=None
def err(*a):
    global bad;bad+=1;print(*a)
for l in open('lit7-1.txt',encoding='utf-8'):
    l=l.rstrip('\n')
    if not l or l[0]=='#':continue
    if l[:2]=='==':k,t=l[3:].split(' ',1);d=D[k]={'t':t};continue
    c,x=l[0],l[2:];assert l[1]==' ',l
    for q in re.findall(r'"([^"]+)"',x):
        if norm(q).strip(' ') not in ALL:err(k,'quotation not in the book:',q)
    if c in'BDTN':d.setdefault(c,[]).append(x)
    elif c=='R':d[c]=[int(i) for i in x.split('-')]
    elif c=='S':d[c]=[[int(i) for i in (y.split('-')*2)[:2]] for y in x.split(', ')]
    elif c=='W':w=x.split(' = ',1);assert len(w)==2,l;d.setdefault(c,[]).append(w)
    elif c=='Q':w=x.split(' | ');assert len(w)==2,l;d.setdefault(c,[]).append(w)
    elif c=='Z':w=x.split(' | ');assert len(w)==6 and len(set(w[1:5]))==4,l;d.setdefault(c,[]).append(w)
    else:raise SystemExit(l)
for k,d in D.items():
    if 'R' in d:
        s=norm(sec(*d['R']));d['m']=max(5,5*round(len(s.split())/150/5))
        if 'S' in d:d['s']=max(5,5*round(sum(len(norm(sec(*r)).split()) for r in d['S'])/150/5))
        for w,_ in d.get('W',[]):
            for y in re.split(r' and |, ',w):
                if norm(y)[:max(4,len(y)-2)] not in s:err(k,'old word not in the reading:',w)
    if k[2]=='5' and len(d.get('Z',[]))!=10:err(k,'quiz',len(d.get('Z',[])))
r=[D[k]['R'] for k in D if 'R' in D[k] and k[0]!='8'];n=1
for a,b in r:
    if a!=n:err('gap at',a)
    n=b+1
if n!=405:err('ends at',n)
q=lambda o:html.escape(re.sub(r'"([^"]+)"',r'“\1”',o).replace("'",'’'),quote=False) if isinstance(o,str) else [q(x) for x in o] if isinstance(o,list) else {k:(q(v) if k in'tBDTNWQZ' else v) for k,v in o.items()} if isinstance(o,dict) else o
open('lit7-1.js','w').write('// Made by days/days.py from lit7-1.txt\nDAYS["lit7-1"]={text:"pp",days:'+json.dumps({k:q(v) for k,v in D.items()},ensure_ascii=False,separators=(',',':'))+'};\n')
print(len(D),'days',bad,'problems',{k:(d['m'],d.get('s')) for k,d in D.items() if 'm' in d})
