# Collects each topic's history and applications from the textbook source (The Story, Used Today, Out in the World)
# and writes history.json for the private bucket. Usage: python history.py OUTPUT_FOLDER   (needs pandoc)
import re,sys,json,html,pathlib,subprocess
import materials as m
B=m.R/'books/clear-edition'
def args(t,i,n):
    o=[]
    for _ in range(n):
        while t[i] in ' \n%\t': i+=1
        assert t[i]=='{',t[i-20:i+20]
        d=0;j=i
        while True:
            if t[j]=='\\': j+=2;continue
            d+=(t[j]=='{')-(t[j]=='}')
            if d==0: break
            j+=1
        o.append(t[i+1:j]);i=j+1
    return o
def find(files,cmd,n):
    r={}
    for f in files:
        k=re.search(r'(\d\d)-(\d\d)',f.name);t=f.read_text()
        for x in re.finditer(r'\\'+cmd+r'\s*(?=\{)',t):
            k2=f'{int(k[1])}.{int(k[2])}';assert k2 not in r,k2;r[k2]=args(t,x.end(),n)
    return r
note=find((B/'history/vol1').glob('*.note.tex'),'note',2)
topics=list((B/'foundations/topics').rglob('*.tex'))
note|=find(topics,'storynote',2)
for k,(ref,_) in find(topics,'story',2).items(): t=(B/f'history/{ref}.note.tex').read_text();note[k]=args(t,t.index('{'),2)
world=find([*(B/'foundations/world').rglob('*.tex'),*topics],'world',4)
ids=[a[0] for a in m.toc];assert set(note)==set(ids)==set(world),(set(ids)-set(note),set(ids)-set(world))
FIX=[(r'\\degree\b(\{\})?',r'^\\circ'),(r'\\naira\b(\{\})?\s*','₦'),(r'\\pounds\b(\{\})?\s*','£'),(r'\\inb\b(\{\})?',r'\\text{ in.}'),(r'\\textasciicircum(\{\})?','^')]
parts=[]
for k in ids: parts+=[note[k][0],note[k][1],world[k][0],world[k][2],world[k][3]]
V={} # Volumes 2 and 3: story and use, no "out in the world" problem
for k,x in m.book.items():
    if k[0]>1: t=(B/'history'/x['src'].replace('.tex','.note.tex')).read_text();V[m.pid(k)]=args(t,t.index('{',t.index('\\note')),2);parts+=V[m.pid(k)]
src='\n\n'.join(f'\\section{{Q{i}Q}}\n\n{p}' for i,p in enumerate(parts))
for a,b in FIX: src=re.sub(a,b,src)
out=subprocess.run(['pandoc','-f','latex','-t','html','--mathml','--wrap=none'],input=src,capture_output=True,text=True,check=True);print(out.stderr[:800])
bits=re.split(r'<h1[^>]*>Q\d+Q</h1>\s*',out.stdout)[1:];assert len(bits)==len(parts)==725+2*236
bits=[re.sub(r'<annotation[^>]*>.*?</annotation>','',b.strip(),flags=re.S) for b in bits]
def tidy(b):
    b=re.sub(r'</?semantics>| xmlns="[^"]*"| display="inline"','',b)
    while (c:=re.sub(r'<mn>([\d,]+)</mn><mo>,</mo><mn>(\d{3})</mn>',r'<mn>\1,\2</mn>',b))!=b: b=c
    return b
bits=[tidy(b) for b in bits]
assert all(re.sub('<[^>]+>','',b).strip() for b in bits)
left=[b for b in bits if '\\' in b];print('leftover LaTeX:',left[:5])
J={k:dict(zip(('story','used','place','ask','solve'),bits[i*5:i*5+5])) for i,k in enumerate(ids)}
for v in J.values(): v['place']=re.sub('</?p>','',v['place'])
for i,k in enumerate(V): J[k]=dict(story=bits[725+2*i],used=bits[726+2*i])
o=pathlib.Path(sys.argv[1])/'text';o.mkdir(parents=True,exist_ok=True);(o/'history.json').write_text(json.dumps(J,ensure_ascii=False,separators=(',',':')))
print(len(J),'topics',(o/'history.json').stat().st_size)
