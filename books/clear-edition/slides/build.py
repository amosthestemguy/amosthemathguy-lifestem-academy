# Slides (PDF) for any textbook topic, straight from its source file.   python3 slides/build.py OUTDIR 1:2.3 2:44 3:7 ...   or  all / 1 / 2 / 3
# Topics are volume:number. Volume 1 topics 1.1 to 1.14 have their own editable decks (lessons/), so "all" leaves them out.
import sys,re,subprocess,pathlib,shutil
from concurrent.futures import ThreadPoolExecutor
B=pathlib.Path(__file__).resolve().parents[1];sys.path.insert(0,str(B.parents[1]/'sites/portal'));import materials as bk
OUT=pathlib.Path(sys.argv[1]).resolve();OUT.mkdir(parents=True,exist_ok=True)
WIDE=[r'\newcommand{\keywid}{%s}\newcommand{\exwid}{%s}\newcommand{\figwid}{%s}'%((x,)*3) for x in('165,175','185,205')]
def best(k): # try again with wider lines when something runs off the slide, and keep the best result
    r=one(k)
    for w in WIDE:
        if not r[3]:break
        q=one(k,w)
        if sum(map(float,q[3]))<sum(map(float,r[3])):r=q
        else:r=one(k)
    return r
def tex(s):return s.replace('&','\\&').replace('%','\\%').replace('’',"'")
def one(k,wide=''):
    v,t=k;x=bk.book[k];n=f'{v}-{t}';i=bk.order.index(k);nx=bk.order[i+1] if i+1<len(bk.order) else None
    nxt=(f'Next: {bk.show(nx)} {tex(bk.book[nx]["title"])}' if nx else 'You have reached the end of the book.')
    s=(r'\documentclass['+('10pt' if k==(2,'84') else '12pt')+r']{article}\newcommand{\edition}{us}\usepackage{'+('foundations/foundations' if v==1 else 'ctc')+r'}'+wide+r'\usepackage{slides/slides}'
      r'\newcommand{\coverline}{Volume '+f'{v}, topic {t}'+r'}\newcommand{\footline}{Volume '+f'{v}, topic {t}, pages {x["a"]} to {x["b"]}'+r'}\newcommand{\nextline}{'+nxt+r'}\begin{document}\input{'+x['src']+r'}\finish\end{document}')
    (OUT/f'{n}.tex').write_text(s)
    r=subprocess.run(['pdflatex','-interaction=nonstopmode','-file-line-error',f'-output-directory={OUT}',str(OUT/f'{n}.tex')],cwd=B,capture_output=True,text=True,errors='replace')
    log=(OUT/f'{n}.log').read_text(errors='replace');bad=re.findall(r'^\S+:\d+: .*|^! .*',log,re.M);wide=[w for w in re.findall(r'Overfull \\hbox \(([\d.]+)pt',log) if float(w)>17];shr=re.findall(r'SHRUNK.*',log);pg=re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',str(OUT/f'{n}.pdf')],capture_output=True,text=True).stdout)
    for e in('aux','out','ans','tex','toc','log'):(OUT/f'{n}.{e}').unlink(missing_ok=True)
    return n,int(pg[1]) if pg else 0,bad[:3],wide,shr
if __name__=='__main__':
    want=[];own={(1,f'1.{i}') for i in range(1,15)}|{(1,'10.4')}
    for a in sys.argv[2:]:
        if ':' in a:v,t=a.split(':');want.append((int(v),t))
        else:want+=[k for k in bk.order if (a=='all' or k[0]==int(a)) and k not in own]
    with ThreadPoolExecutor(4) as p:R=list(p.map(best,want))
    for n,pg,bad,wide,shr in R:
        if bad or wide or shr or not pg:print(n,pg,bad,'wide',wide,shr)
    print(len(R),'decks',sum(r[1] for r in R),'slides')
