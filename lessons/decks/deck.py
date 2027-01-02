# Makes slide decks straight from the textbook source, so the examples, steps and answers match the book.
# Usage: WORK=/tmp/decks python lessons/decks/deck.py 1.7 1.8 ...     Writes lessons/decks/1.7.pptx (editable text; figures are pictures).
# Look of the decks: same as the dictated lessons. Needs python-pptx, playwright (node), pdflatex, pdftocairo.
# Before a new topic: add its line to INFO. ANS lists the rows shown in gold when it is not simply the last row.
import sys,os,re,json,html,subprocess,pathlib,tempfile
from concurrent.futures import ThreadPoolExecutor
H=pathlib.Path(__file__).resolve().parent;R=H.parents[1];B=R/'books/clear-edition';sys.path.insert(0,str(R/'sites/portal'));import materials as bk
W=pathlib.Path(os.environ.get('WORK') or tempfile.mkdtemp());W.mkdir(exist_ok=True)
# topic: (what you can do now, ten practice numbers, table titles in order, figure titles in order for pictures that are not beside an example)
INFO={
'1.7':('You can undo × with ÷, and ÷ with ×.',[1,2,4,5,6,7,9,10,13,15],[],[]),
'1.8':('You can find the mean, median, mode and range.',[1,2,4,5,6,8,9,12,13,15],[],[]),
'1.9':('You can round any number and estimate an answer.',[1,2,3,5,6,8,9,10,13,16],[],[]),
'1.10':('You can read and write Roman numerals.',[1,2,3,4,5,7,8,9,11,14],['The seven letters'],[]),
'1.11':('You can tell what divides a number without dividing.',[1,2,4,5,7,8,9,10,12,15],['The rules'],[]),
'1.12':('You can tell a GCF problem from an LCM problem.',[1,2,3,4,5,6,7,9,10,12],['GCF or LCM?'],[]),
'1.13':('You can choose the operation and solve in steps.',[1,2,4,5,6,8,9,11,14,15],['Which operation?'],[]),
'1.14':('You can find squares, cubes and their roots.',[1,3,4,5,6,8,9,11,14,15],['Learn these'],['Why we say “squared” and “cubed”']),
}
ALL=range(9)
ANS={'1.7':{1:[2]},'1.8':{9:ALL,10:ALL,11:ALL,12:[1,2,3,4],13:[1,2]},'1.9':{15:ALL},'1.11':{6:ALL,7:ALL,8:ALL,10:[1]},'1.14':{4:[2],8:ALL,11:ALL,13:ALL,14:[1,2]}}
ANS['1.11']={1:[1],2:[1],8:ALL,10:[1]}
# ---- reading the LaTeX ----
def grp(t,i):
    while t[i] in ' \n%\t':i+=1
    assert t[i]=='{',t[i-30:i+30];d=0;j=i
    while 1:
        if t[j]=='\\':j+=2;continue
        d+=(t[j]=='{')-(t[j]=='}')
        if d==0:return t[i+1:j],j+1
        j+=1
def split(t,sep):
    o=[];d=0;i=a=0;env=0
    while i<len(t):
        if t.startswith(sep,i) and d==0:o.append(t[a:i]);i+=len(sep);a=i;continue
        if t[i]=='\\':i+=2;continue
        d+=(t[i]=='{')-(t[i]=='}');i+=1
    return o+[t[a:]]
def run(s,c):return f'<span class="r {c}">{html.escape(s)}</span>' if s else ''
SYM={'times':' × ','div':' ÷ ','cdot':' · ','ge':' ≥ ','approx':' ≈ ','quad':'    ','qquad':'      ','ldots':'…','cdots':'⋯','square':'□','naira':'₦',';':' ',',':' ',' ':' ','$':'$','%':'%','phantom':''}
def math(s,c='m'):
    k=re.fullmatch(r'\s*(?:\\(times|div|approx|cdot)|([+-]))\s*',s)
    if k:return run(SYM[k[1]].strip() if k[1] else k[2].replace('-','−'),c)
    o='';i=0
    def arg(i):
        while s[i]==' ':i+=1
        return grp(s,i) if s[i]=='{' else (s[i],i+1)
    while i<len(s):
        ch=s[i]
        if ch=='\\':
            m=re.match(r'\\([A-Za-z]+|.)',s[i:]);k=m[1];i+=len(m[0])
            if k=='rule':
                if s[i]=='[':i=s.index(']',i)+1
                _,i=grp(s,i);_,i=grp(s,i)
            elif k in('dfrac','frac','tfrac'):
                a,i=arg(i);b,i=arg(i);o+=f'<span class="cx frac"><span class="l">{math(a,c)}</span><span class="rule"></span><span class="l">{math(b,c)}</span></span>'
            elif k=='sqrt':
                n=''
                if s[i]=='[':n=s[i+1:s.index(']',i)];i=s.index(']',i)+1
                a,i=arg(i);tall=' tall' if 'frac' in a else ''
                o+=f'<span class="cx root{tall}">'+(f'<span class="l idx">{run(n,c)}</span>' if n else '')+f'<span class="l sg">{run("√",c)}</span><span class="rad"><span class="rule"></span><span class="l">{math(a,c)}</span></span></span>'
            elif k in('text','textbf','mathrm'):a,i=grp(s,i);o+=text(a,c+(' b' if k=='textbf' else ''))
            elif k=='underline':a,i=arg(i);o+=math(a,c+' u')
            elif k=='cancel':a,i=arg(i);o+=math(a,c+' s')
            elif k=='boxed':a,i=arg(i);o+=f'<span class="cx bx"><span class="l">{math(a,c)}</span></span>'
            elif k in('left','right'):o+=f'<span class="cx big"><span class="l">{run(s[i],c)}</span></span>';i+=1
            elif k=='phantom':_,i=grp(s,i)
            elif k in SYM:
                o+=run(SYM[k],c)
                while k.isalpha() and i<len(s) and s[i]==' ':i+=1
            else:raise ValueError('math: \\'+k+' in '+s)
        elif ch=='{':a,i=grp(s,i);o+=run(',',c) if a==',' else math(a,c)
        elif ch=='^':a,i=arg(i+1);o+=run(re.sub(r'\s','',a),c+' sup')
        elif ch in '+-=<>':o+=run({'+':' + ','-':' − ','=':' = ','<':' < ','>':' > '}[ch],c);i+=1
        elif ch==' ' or ch=='\n':i+=1
        elif ch==',':o+=run(', ' if s[i-1:i]!='{' else ',',c);i+=1
        elif ch.isalpha():o+=run(ch,c+' i');i+=1
        else:o+=run(ch,c);i+=1
    return o
def text(s,c=''):
    s=re.sub(r'(?<!\\)%.*','',s) if '\n' in s else s
    s=s.replace('``','“').replace("''",'”').replace('---','—').replace('--','–').replace("'",'’').replace('\n',' ').replace('\\H o','ő').replace("\\’o",'ó')
    o='';i=0;buf=''
    def fl():
        nonlocal buf,o
        o+=run(buf,c);buf=''
    while i<len(s):
        ch=s[i]
        if ch=='$':fl();j=i+1
        if ch=='$':
            while s[j]!='$' or s[j-1]=='\\':j+=1
            o+=math(s[i+1:j].replace('’',"'"),(c+' m').strip());i=j+1
        elif ch=='\\':
            m=re.match(r'\\([A-Za-z]+|.)',s[i:]);k=m[1];i+=len(m[0])
            if k in('textbf','emph','textit'):fl();a,i=grp(s,i);o+=text(a,c+(' b' if k=='textbf' else ' i'))
            elif k=='naira':buf+='₦'
            elif k=='\\':buf+=' '
            elif k in SYM:
                buf+=SYM[k]
            else:raise ValueError('text: \\'+k+' in '+s)
        elif ch=='{':fl();a,i=grp(s,i);o+=text(a,c)
        elif ch=='~':buf+=' ';i+=1
        else:buf+=ch;i+=1
    fl();return re.sub(r'  +(?=</span>|\S)',lambda k:k[0] if len(k[0])>3 else ' ',o)
def plain(h):return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',h))).strip()
P=lambda h,c='':f'<div class="box {c}">{h}</div>'
def source(t):
    c,n=t.split('.');f=f'{int(c):02}-{int(n):02}'
    p=B/f'vol1/{f}.tex';p=p if p.exists() else B/f'foundations/topics/{f}.tex';s=p.read_text()
    w=B/f'foundations/world/vol1/{f}.tex'
    if w.exists():s+='\n'+w.read_text()
    h=B/f'history/vol1/{f}.note.tex'
    if h.exists():s+='\n'+h.read_text()
    x=re.search(r'\\story\{(vol[23]/[^}]+)\}',s)
    if x:s+='\n'+(B/f'history/{x[1]}.note.tex').read_text()
    return s
figs=[]
def fig(t,code):
    n=f'{t}-{len(figs)}';figs.append((n,code));return f'<div class="card"><img class="fig" src="file://{W}/{n}.png" alt="Figure from the textbook"></div>'
def table(code):
    body=code[code.index(r'\hline'):code.index(r'\end{tabular}')];rows=[x for x in split(body.replace(r'\hline','').replace(r'\rowcolor{tint}',''),'\\\\') if x.strip()]
    cells=[split(x.strip(),'&') for x in rows]
    if len(cells[0])>9: # a long, thin table: cut it into two
        n=(len(cells[0])-1)//2;return ''.join(tab([[x[0]]+x[1+k*n:1+(k+1)*n] for x in cells]) for k in(0,1))
    return tab(cells)
def tab(rows):
    return '<table>'+''.join('<tr>'+''.join(f'<td class="{"th" if i==0 else ""}">{P(text(x.strip()))}</td>' for x in r)+'</tr>' for i,r in enumerate(rows))+'</table>'
def slides(t):
    s=re.sub(r'(?m)(?<!\\)%.*$','',source(t));title=re.search(r'\\topic\{[^}]*\}',s);name,_=grp(s,title.end());can,pick,tt,ft=INFO[t];tt=list(tt);ft=list(ft)
    a,b=bk.pages[t];ref=f'Volume 1, topic {t}, pages {a} to {b}.';S=[];skill='';ex=0;prac=[]
    def add(h,body,top='',note='',cls=''):S.append(dict(title=plain(text(h)),top=top,body=body,note=f'{ref} {note}'.strip(),cls=cls))
    add(name,P(text(f'Lesson {t}'),'big')+P(text('with Amos Tarfa'),'note'),cls='title')
    i=0;pat=re.compile(r'\\(defn|key|skill|exfig|ex|world|storynote|note|pr)\s*(?=\{)|\\begin\{center\}|\\begin\{practice\}');defs=[];seen_tail={}
    def flush():
        nonlocal defs
        n=3 if len(defs)!=4 else 2
        for k in range(0,len(defs),n):add('Words to know',''.join(defs[k:k+n]))
        defs=[]
    while (m:=pat.search(s,i)):
        k=m[1];i=m.end()
        def A(n):
            nonlocal i
            o=[]
            for _ in range(n):x,i=grp(s,i);o.append(x)
            return o
        if k!='defn':flush()
        if k=='defn':
            x=A(3);defs.append('<div class="def">'+P(text(x[0],'g b'))+P(text(x[1])+(run('  ('+plain(text(x[2]))+')','q') if x[2] else ''))+'</div>')
        elif k=='key':
            x=A(1)[0];L=[q for p in split(x,'\\\\') for q in split(p,r'\quad') if q.strip()];add(('Key idea: '+skill) if skill else 'Key idea',''.join(P(text(q.strip())) for q in L),cls='key')
        elif k=='skill':skill=A(1)[0]
        elif k in('ex','exfig'):
            ex+=1;x=A(3 if k=='exfig' else 2);rows=[split(r,'&') for r in split(x[1],'\\\\') if r.strip()];rows=[r for r in rows if ''.join(r).strip()]
            gold=ANS.get(t,{}).get(ex,[len(rows)-1]);g=''
            for n,r in enumerate(rows):g+=f'<div class="st">{P(math(r[0].strip(),"m g" if n in gold else "m"),"nw")}</div><div class="why">{P(text(r[1].strip()),"q") if len(r)>1 and r[1].strip() else ""}</div>'
            c=f'<div class="ask">{P(text(x[0].strip()))}</div>';steps=f'<div class="steps">{g}</div>'
            tail=re.match(r'\s*\\begin\{center\}(.*?)\\end\{center\}',s[i:],re.S)
            if k=='exfig':c+=f'<div class="two">{steps}{fig(t,x[2])}</div>'
            elif tail and 'tikzpicture' in tail[1]:i+=tail.end();c+=steps+fig(t,tail[1])
            else:c+=steps
            add(skill,c,f'Example {ex}',f'Example {ex}.')
        elif k=='world':
            x=A(4);ic=W/f'{x[1]}.png';src=B/f'foundations/icons/{x[1]}.pdf';assert src.exists(),x[1];subprocess.run(['pdftocairo','-png','-transp','-scale-to','700','-singlefile',str(src),str(ic)[:-4]],check=True);im=f'<img class="fig icon" src="file://{ic}" alt="{x[1].replace("-"," ")}">' if ic.exists() else '';q=P(text(x[2]))
            add('Out in the world: '+x[0],f'<div class="world">{im}<div>{q}</div></div>','','Real-life problem.')
            add('Out in the world: '+x[0],f'<div class="ask small">{q}</div>'+P(text(x[3]),'gold'),'Solution','Solution to the real-life problem.')
        elif k in('storynote','note'):
            x=A(2);add('The story',P(text(x[0])));add('Used today',P(text(x[1])))
        elif k=='pr':x=A(2);prac.append(x)
        elif m[0]==r'\begin{center}':
            j=s.index(r'\end{center}',i);c=s[i:j];i=j
            if 'tikzpicture' in c:add(ft.pop(0),fig(t,c))
            else:add(tt.pop(0),table(c))
    assert not tt and not ft and ex and len(prac)>=10,(t,tt,ft)
    # order: the story and the real-life problem come after the examples, then practice
    Q=[(n,*prac[n-1]) for n in pick];assert len(set(pick))==10
    hd=lambda q:text(('Find ' if t=='1.14' and q.startswith(('$\\left','$\\sqrt','$9^','$3^3')) else 'Solve: ' if t=='1.7' else '')+q)
    short=max(len(plain(text(q))) for _,q,_ in Q)<48
    for lab,ans in(('Your turn',0),('Answers',1)):
        for part in([Q] if short else [Q[:5],Q[5:]]):
            it=[f'<div class="q"><div class="n">{P(run(str(Q.index(z)+1)+".","g b"),"nw")}</div><div>{P(hd(z[1]))}{P(text(z[2],"g"),"an") if ans else ""}</div></div>' for z in part]
            add(lab,(f'<div class="c2"><div>{"".join(it[:5])}</div><div>{"".join(it[5:])}</div></div>' if short else ''.join(it)),'' if short else ('1 to 5' if part[0] is Q[0] else '6 to 10'),'Practice numbers in the book: '+', '.join(str(z[0]) for z in part)+'.')
    ids=[z[0] for z in bk.toc];nx=ids[ids.index(t)+1]
    nxt=f'Next: {nx} {bk.names[nx]}' if nx.split('.')[0]==t.split('.')[0] else 'Next: the chapter review'
    add('Keep practicing',P(text(can))+P(text(f'Practice: Volume 1, pages {a} to {b}'))+P(text('9 or 10 right out of 10 means you are ready to move on.','g'))+P(text(nxt)),cls='key')
    return S
F=H.parent/'assets'
CSS='''*{box-sizing:border-box;margin:0}body{width:1920px;height:1080px;background:#0B2470;color:#fff;font:400 56px/1.24 "Liberation Sans";overflow:hidden;position:relative}
.r{white-space:pre-wrap}.m{font-family:Caladea;font-size:1.08em}.i{font-style:italic}.b{font-weight:700}.u{text-decoration:underline}.s{text-decoration:line-through;color:#9fb0e6}.g{color:#F5B70A}.q,.q .r{color:#dbe3ff}.r.q{font-size:.62em}
.sup{font-size:.68em;line-height:0;vertical-align:.5em}h1{position:absolute;left:120px;top:76px;font-size:64px;line-height:1.15;max-width:1370px}.top{position:absolute;right:120px;top:88px;font-size:42px;color:#dbe3ff}.brand{position:absolute;left:120px;bottom:48px;font-size:30px;color:#dbe3ff}
main{position:absolute;left:120px;right:120px;top:210px;height:750px;display:flex;flex-direction:column;justify-content:safe center;gap:.62em}.key main{gap:.75em}
.nw,.nw .r{white-space:pre}.box{max-width:100%}.ask{background:#16317f;border-radius:18px;padding:.42em .7em;align-self:flex-start;max-width:100%}.small{font-size:.74em}.gold .r{color:#F5B70A}
.steps{display:grid;grid-template-columns:auto minmax(0,1fr);gap:.42em 1.5em;align-items:center;padding-left:.7em}.why{font-size:.7em}.two{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:1em;align-items:center}
.card{background:#fff;border-radius:14px;padding:26px;align-self:center}.fig{display:block;max-width:1500px;max-height:420px}.two .fig{max-width:640px;max-height:400px}.icon{height:230px}.world{display:grid;grid-template-columns:auto 1fr;gap:1.3em;align-items:center}
table+table{margin-top:.6em}table{font:inherit;color:inherit;align-self:flex-start;border-collapse:separate;border-spacing:5px}td{background:#16317f;padding:.3em .6em;vertical-align:middle}td.th{background:#F5B70A}td.th .r{color:#0B2470;font-weight:700}
.cx{display:inline-block;vertical-align:middle;position:relative}.l{display:block;text-align:center;white-space:nowrap}.frac{font-size:.92em;margin:0 .12em;line-height:1.12}.frac .rule{display:block;height:4px;background:currentColor;margin:3px 0}.g+.x,.rule{color:#fff}
.root{white-space:nowrap}.root>.sg,.root>.idx,.root>.rad{display:inline-block;vertical-align:middle}.root>.rad>.rule{position:absolute;left:0;right:0;top:0;height:4px;background:currentColor}.rad{position:relative;padding:3px .06em 0}.idx{font-size:.55em;margin-right:-.35em;position:relative;top:-.45em}.tall .sg{font-size:1.95em;line-height:1}.root.tall .rad{padding-top:.2em}.big{font-size:1.8em;line-height:1}
.bx{border:4px solid #F5B70A;border-radius:6px;padding:0 .22em}.gr .rule{background:#F5B70A}.q .rule{background:#dbe3ff}
.c2{display:grid;grid-template-columns:1fr 1fr;gap:2em}.c2>div,.key{display:flex;flex-direction:column;gap:.6em}main .q{color:inherit}.q{display:grid;grid-template-columns:auto minmax(0,1fr);gap:.55em;align-items:start}.q>div>.box:not(.an) .r:not(.g){color:#fff}.c2 .q>div:last-child{display:flex;gap:.2em 1.3em;align-items:center;flex-wrap:wrap}
.title h1{position:static;font-size:118px;max-width:none}.title main{top:120px;justify-content:center;gap:40px}.big.box{font-size:92px}.note{font-size:44px;color:#dbe3ff}.note .r{color:#dbe3ff}.n .r,.an .r{color:#F5B70A!important}.an .rule{background:#F5B70A!important}.q>div:last-child{display:flex;gap:.2em 1.3em;align-items:center;flex-wrap:wrap}.def{display:flex;flex-direction:column;gap:.15em}'''
CSS=CSS.replace('.q{display:grid','.q:not(.r):not(.box){display:grid')
JS=r'''const{chromium}=require('playwright'),fs=require('fs');(async()=>{const P=JSON.parse(fs.readFileSync(process.argv[2])),b=await chromium.launch(),p=await b.newPage({viewport:{width:1920,height:1080}});fs.writeFileSync(P.out+'/x.html','x');await p.goto('file://'+P.out+'/x.html');const out=[];
for(const [n,h] of P.pages.entries()){await p.setContent('<style>'+P.css+'</style>'+h);await p.evaluate(()=>Promise.all([document.fonts.ready,...[...document.images].map(i=>i.decode())]));
const g=await p.evaluate(()=>{const M=document.querySelector('main'),rc=e=>{const r=e.getBoundingClientRect();return[r.x,r.y,r.width,r.height]};let f=document.body.classList.contains('title')?1:1.33;
 const bad=()=>M.scrollHeight>M.clientHeight+1||[...M.querySelectorAll('.box,.card,td')].some(e=>{const r=e.getBoundingClientRect();return r.right>1801||r.bottom>962||r.top<195&&!document.body.classList.contains('title')||e.scrollWidth>e.clientWidth+2})||[...M.querySelectorAll('.nw')].some(e=>e.scrollWidth>e.clientWidth+1||(()=>{const w=e.closest('.st')?.nextElementSibling;return w&&w.firstElementChild&&w.getBoundingClientRect().width<230})());
 const base=parseFloat(getComputedStyle(M).fontSize);M.style.fontSize=base*f+'px';while(bad()&&f>.5){f-=.03;M.style.fontSize=base*f+'px';document.querySelectorAll('.card .fig').forEach(i=>{i.style.maxHeight=(i.closest('.two')?400:420)*Math.max(f,.6)+'px'})}
 const col=e=>getComputedStyle(e).color,sz=e=>parseFloat(getComputedStyle(e).fontSize),R=e=>{const c=getComputedStyle(e),k=e.classList;return{t:e.textContent,m:k.contains('m'),i:c.fontStyle==='italic',b:+c.fontWeight>600,u:k.contains('u'),s:k.contains('s'),sup:k.contains('sup'),c:c.color,z:k.contains('sup')?0:sz(e)}},T=[],Z=[];
 document.querySelectorAll('.card,.ask,td').forEach(e=>Z.push({k:'fill',r:rc(e),c:getComputedStyle(e).backgroundColor,round:!e.matches('td')}));
 document.querySelectorAll('.bx').forEach(e=>Z.push({k:'line',r:rc(e),c:'rgb(245, 183, 10)'}));document.querySelectorAll('.rule').forEach(e=>{const l=e.parentElement.querySelector('.r');Z.push({k:'fill',r:rc(e),c:l?col(l):'rgb(255, 255, 255)'})});
 document.querySelectorAll('.fig').forEach(e=>Z.push({k:'pic',r:rc(e),src:decodeURIComponent(e.src.slice(7)),alt:e.alt}));
 document.querySelectorAll('.box').forEach(B=>{const rs=[...B.querySelectorAll('.r')];if(!rs.length)return;
  if(!B.querySelector('.cx')){const q=rc(B),lh=parseFloat(getComputedStyle(B).fontSize)*1.24;T.push({r:q,runs:rs.map(R),wrap:q[3]>lh*1.6,lh});return}
  const st=document.createElement('style');for(const e of rs){if(e.classList.contains('sup'))continue;const w=e.textContent.match(/\S+\s*|\s+/g)||[];if(w.length>1&&!B.classList.contains('nw')&&!e.closest('.cx')){const c=w.map(x=>{const s=e.cloneNode();s.textContent=x;return s});e.replaceWith(...c)}}
  let g=null;for(const e of B.querySelectorAll('.r')){const r=e.getBoundingClientRect(),sup=e.classList.contains('sup'),pp=e.previousElementSibling;if(g&&g.p===e.parentElement&&pp&&pp.classList.contains('r')&&(sup||Math.abs(r.top-g.t)<g.h*.5)){g.runs.push(R(e));g.x2=Math.max(g.x2,r.right);if(!sup){g.b=Math.max(g.b,r.bottom);g.t=Math.min(g.t,r.top)}}else{g={p:e.parentElement,runs:[R(e)],x:r.left,x2:r.right,t:r.top,b:r.bottom,h:r.height};T.push(g)}}});
 return{f,bad:bad(),T:T.map(g=>g.p?{r:[g.x,g.t,g.x2-g.x,g.b-g.t],runs:g.runs,wrap:false}:g),Z,h1:document.querySelector('h1')&&{r:rc(document.querySelector('h1')),z:sz(document.querySelector('h1'))},top:document.querySelector('.top')&&rc(document.querySelector('.top'))}});
if(g.bad||g.f<.56)console.log('TIGHT',P.ids[n],g.f.toFixed(2),g.bad);out.push(g)}fs.writeFileSync(P.out+'/geo.json',JSON.stringify(out));await b.close()})().catch(e=>{console.error(e.message.slice(0,900));process.exit(1)})'''
def draw(x):
    n,c=x;(W/f'{n}.tex').write_text(r'\documentclass[border=2pt]{standalone}\usepackage[T1]{fontenc}\usepackage[utf8]{inputenc}\usepackage{amsmath,amssymb,mathpazo}\usepackage[scaled=.9]{helvet}\usepackage{tikz}\usetikzlibrary{calc,arrows.meta,positioning,decorations.pathreplacing}\definecolor{navy}{HTML}{14335C}\definecolor{orange}{HTML}{C8641C}\definecolor{side}{HTML}{3F5F86}\definecolor{tint}{HTML}{F3F6FA}\begin{document}'+c+r'\end{document}')
    r=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error',f'-output-directory={W}',str(W/f'{n}.tex')],capture_output=True,text=True);assert r.returncode==0,n+r.stdout[-900:]
    subprocess.run(['pdftocairo','-png','-r','420','-singlefile',str(W/f'{n}.pdf'),str(W/n)],check=True)
from pptx import Presentation
from pptx.util import Emu,Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR
E=6350;U=lambda v:Emu(int(v*E));rgb=lambda c:RGBColor(*map(int,re.findall(r'\d+',c)[:3]))
def save(t,S,G):
    D=Presentation();D.slide_width=U(1920);D.slide_height=U(1080);D.core_properties.title=f'{t} {bk.names[t]}';D.core_properties.author='Amos Tarfa'
    def put(X,r,runs,wrap=False,lh=0,shape=None):
        b=shape or X.shapes.add_textbox(0,0,0,0);b.left,b.top,b.width,b.height=U(r[0]),U(r[1]),U(r[2]+(14 if wrap else 30+r[2]*.05)),U(r[3])
        F=b.text_frame;F.margin_left=F.margin_right=F.margin_top=F.margin_bottom=0;F.word_wrap=True;F.vertical_anchor=MSO_ANCHOR.MIDDLE;p=F.paragraphs[0];p.alignment=1
        if wrap:p.line_spacing=Pt(round(lh*.5,1))
        m=[]
        for q in runs:
            if m and all(m[-1][k]==q[k] for k in q if k!='t'):m[-1]['t']+=q['t']
            else:m.append(dict(q))
        z=next((q['z'] for q in m if q['z']),50)
        for q in m:
            if q['z']:z=q['z']
            f=p.add_run();f.text=q['t'];f=f.font;f.size=Pt(round(z*.5,1));f.name='Cambria' if q['m'] else 'Arial';f.bold=q['b'];f.italic=q['i'];f.color.rgb=rgb(q['c'])
            if q['u']:f.underline=True
            if q['s']:f._element.set('strike','sngStrike')
            if q['sup']:f._element.set('baseline','30000')
    W1='rgb(255,255,255)';dim='rgb(219,227,255)';base=dict(m=False,i=False,b=False,u=False,s=False,sup=False)
    for s,g in zip(S,G):
        X=D.slides.add_slide(D.slide_layouts[5]);X.background.fill.solid();X.background.fill.fore_color.rgb=RGBColor(11,36,112)
        h=g['h1'];put(X,h['r'],[dict(base,t=s['title'],b=True,c=W1,z=h['z'])],h['r'][3]>h['z']*1.7,h['z']*1.15,X.shapes.title)
        for z in g['Z']:
            if z['k']=='pic':q=X.shapes.add_picture(z['src'],*map(U,z['r']));q._element.nvPicPr.cNvPr.set('descr',z['alt']);continue
            q=X.shapes.add_shape(5 if z.get('round') or z['k']=='line' else 1,*map(U,z['r']));q.shadow.inherit=False
            if z['k']=='line':q.fill.background();q.line.color.rgb=rgb(z['c']);q.line.width=Pt(2);q.adjustments[0]=.1
            else:
                q.fill.solid();q.fill.fore_color.rgb=rgb(z['c']);q.line.fill.background()
                if z.get('round'):q.adjustments[0]=min(.5,18/min(z['r'][2:]))
        for x in g['T']:put(X,x['r'],x['runs'],x['wrap'],x.get('lh',0))
        if s['top']:put(X,g['top'],[dict(base,t=s['top'],c=dim,z=42)])
        put(X,[120,995,600,37],[dict(base,t='Counting to Calculus',c=dim,z=28)]);X.notes_slide.notes_text_frame.text=s['note']
    D.save(H/f'{t}.pptx');print(t,len(S),'slides')
if __name__=='__main__':
    A={t:slides(t) for t in sys.argv[1:]}
    with ThreadPoolExecutor(4) as x:list(x.map(draw,figs))
    L=[(t,k,s) for t,S in A.items() for k,s in enumerate(S)]
    def pg(s):
        h=f'<h1>{html.escape(s["title"])}</h1>';ti=s['cls']=='title';b=re.sub(r'class="cx (?=[^>]*>(?:<[^>]*>)*<span class="r m g)','class="cx gr ',s['body'])
        return f'<body class="{s["cls"]}">{"" if ti else h}<div class="top">{html.escape(s["top"])}</div><main>{h if ti else ""}{b}</main></body>'
    json.dump(dict(css=CSS,pages=[pg(s) for *_,s in L],ids=[f'{t}#{k+1}' for t,k,_ in L],out=str(W)),open(W/'p.json','w'));(W/'r.js').write_text(JS);subprocess.run(['node',str(W/'r.js'),str(W/'p.json')],check=True)
    G=json.load(open(W/'geo.json'))
    for t,S in A.items():save(t,S,[g for g,(q,*_) in zip(G,L) if q==t])
