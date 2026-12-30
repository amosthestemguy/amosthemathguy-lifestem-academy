# Slides for the Nursery 1 and 2 lessons (14 decks). python3 slides/nursery.py WORK_FOLDER   -> WORK_FOLDER/slides/n-1.pdf ... Needs the topics in nursery/topics.
import sys,re,pathlib
W=sys.argv[1];C=pathlib.Path(__file__).resolve().parents[1]
sys.argv=['x',W,str(C),str(C)]
sys.path.insert(0,str(C/'slides'))
import nigeria as N
from concurrent.futures import ThreadPoolExecutor
T=[]
for i in range(1,15):
    src=f'nursery/topics/01-{i:02}.tex';t=re.search(r'\\topic\{[\d.]+\}\{(.*?)\}\n',(C/src).read_text())[1]
    T.append(dict(id=f'n-{i}',course='nursery',label=f'1.{i}',title=t,src=src,a=2*i,b=2*i+1))
N.T=T;N.order=[t['id'] for t in T];N.by={t['id']:t for t in T};N.STY['n']=('nursery/nursery',C,'Nursery 1 and 2')
# a block as wide as the page is a slide of its own
N.EXTRA+=r'''\renewcommand{\wide}[2]{\slide{#1}{}\fit{179}{#2}}
\let\howmanybook\howmany\renewcommand{\howmany}[2]{\howmanybook{#1}{\scalebox{.78}{#2}}}
\patchcmd{\finish}{Keep practicing}{Keep practising}{}{\errmessage{finish changed}}'''
with ThreadPoolExecutor(1) as p:
    for r in p.map(N.best,N.order):print(*r)
