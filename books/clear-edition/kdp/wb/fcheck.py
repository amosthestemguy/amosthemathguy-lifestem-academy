"""python3 kdp/wb/fcheck.py SRC  -> fills the blanks of every Finish the Example, tests each plain-number equality, prints what fails; --rest prints the lines it could not test"""
import sys,re
import build as b, math
src=sys.argv[1]; rest='--rest' in sys.argv
def sel(s):
    while True:
        m=re.search(r'\\ifng\s*(?=\{)',s)
        if not m: return s
        a=b.args(s,m.end(),2); i=m.end(); 
        full='{'+a[0]+'}'; j=s.index(full,i)+len(full); k=s.index('{'+a[1]+'}',j)+len(a[1])+2
        s=s[:m.start()]+a[1]+s[k:]
def py(e):
    e=re.sub(r'\\(text|textbf|mathrm)\{([^{}]*)\}',lambda m:'' if re.fullmatch(r'\s*(cm|mm|km|m|g|kg|mg|L|mL|s|h|min|N|J|W|years?|days?|hours?|minutes?|meters?|liters?|units?|square \w+|cubic \w+|cm/s|m/s|km/h|and|)\s*',m[2]) else '@',e)
    e=e.replace(r'\naira','').replace('$','').replace(r'\$','').replace('{,}','').replace(r'\left','').replace(r'\right','').replace(r'\displaystyle','')
    e=re.sub(r'\^\{?\\circ\}?','',e); e=re.sub(r'\\[;,!: ]|\\q?quad|~|&|\\enspace','',e); e=re.sub(r'(?<=\d),(?=\d{3})','',e)
    e=re.sub(r'(?<=\d)\s*\\d?t?frac\{(\d+)\}\{(\d+)\}',r'+(\1/\2)',e) if re.search(r'(?<![\d.])\d+\s*\\d?t?frac\{\d+\}\{\d+\}',e) and '(' not in e and '-' not in e and '^' not in e and 'times' not in e and 'div' not in e else e
    for _ in range(6):
        e=re.sub(r'\\[dt]?frac\s*(\d)\s*(\d)(?!\d)',r'((\1)/(\2))',e)
        e=re.sub(r'\\[dt]?frac\{((?:[^{}]|\{[^{}]*\})*)\}\{((?:[^{}]|\{[^{}]*\})*)\}',r'((\1)/(\2))',e); e=re.sub(r'\\sqrt\{([^{}]*)\}',r'math.sqrt(\1)',e); e=re.sub(r'\\sqrt\[3\]\{([^{}]*)\}',r'(\1)**(1/3)',e)
    e=e.replace(r'\times','*').replace(r'\cdot','*').replace(r'\div','/').replace('{','(').replace('}',')').replace('^','**').replace(r'\pi','math.pi').replace(r'\%','/100').replace('[','(').replace(']',')')
    e=re.sub(r'(?<=[\d)])\s*(?=\(|math)','*',e.replace('sqrt(','SQ(')).replace('SQ(','sqrt(')
    e=re.sub(r'(?<![\d.])0+(?=\d)','',e)
    return e.strip()
ok=bad=0
for t in b.load(src,[]).values():
    q,st,bl=t['F']; bl=[sel(x) for x in bl]; lines=[]
    for m,n in st:
        def f(_): return '{'+bl.pop(0).strip('$')+'}'
        lines.append((re.sub(r'\\blkl?(?![a-z])',f,sel(m)),re.sub(r'\\blkl?(?![a-z])',f,sel(n))))
    un=[]
    for m,n in lines:
        got=False
        for part in re.split(r'\\q?quad|,\s|;',m):
            v=[]
            for s in re.split(r'(?<![<>\\])=',part):
                try: v.append(float(eval(py(s),{'math':math,'__builtins__':{}})))
                except Exception: v.append(None)
            for u,w in zip(v,v[1:]):
                if u is None or w is None: continue
                got=True
                if abs(u-w)>1e-6*max(1,abs(u)): bad+=1; print('  ??',t['key'],m,'|',n)
                else: ok+=1
        if not got: un.append((m,n))
    if rest and un: print(t['key'],'#',sel(q)[:300]); [print('     ',m,'|',n) for m,n in lines]
print(src,'equalities right:',ok,'to look at:',bad)
