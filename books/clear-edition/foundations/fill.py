# python3 foundations/fill.py out/NAME.pdf  -> how full each page is; lists last pages of a topic that hold little (candidates to tighten)
import subprocess,re,sys
t=subprocess.run(['pdftotext','-bbox',sys.argv[1],'-'],capture_output=True,text=True).stdout
P=[]
for pg in t.split('<page ')[1:]:
    w=[(float(m[1]),float(m[2]),m[3]) for m in re.finditer(r'yMin="([\d.]+)" xMax="[\d.]+" yMax="([\d.]+)">(.*?)</word>',pg)]
    b=[x for x in w if 55<x[0]<725];foot=' '.join(x[2] for x in w if x[0]>=725);head=' '.join(x[2] for x in w if x[0]<=55)
    P.append((round(max([x[1] for x in b],default=0)),head,foot))
low=[(i+1,p) for i,p in enumerate(P) if p[0]<260]
print(len(P),'pages;',len(low),'less than about a quarter full')
for i,p in low:print(i,p[0],p[1][:70],'|',p[2][:40])
