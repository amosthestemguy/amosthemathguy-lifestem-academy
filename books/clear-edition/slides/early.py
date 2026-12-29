# Slides for the Early Years lessons (11 decks). python3 slides/early.py WORK_FOLDER   -> WORK_FOLDER/slides/e-1.pdf ... Needs the topics in early/topics.
import sys,re,pathlib
W=sys.argv[1];C=pathlib.Path(__file__).resolve().parents[1]
sys.argv=['x',W,str(C),str(C)]
sys.path.insert(0,str(C/'slides'))
import nigeria as N
from concurrent.futures import ThreadPoolExecutor
T=[]
for i in range(1,12):
    src=f'early/topics/01-{i:02}.tex';t=re.search(r'\\topic\{[\d.]+\}\{(.*?)\}',(C/src).read_text())[1]
    T.append(dict(id=f'e-{i}',course='early',label=f'1.{i}',title=t,src=src,a=2*i,b=2*i+1))
N.T=T;N.order=[t['id'] for t in T];N.by={t['id']:t for t in T};N.STY['e']=('primary/primary',C,'Early Years')
with ThreadPoolExecutor(4) as p:
    for r in p.map(N.best,N.order):print(*r)
