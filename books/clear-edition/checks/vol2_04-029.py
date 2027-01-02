from vol2_04_common import *
import sys
def run(name,ne,np,extra=()):   # extra: examples checked by hand-written asserts, returned
    ex,pr=load(name); new=[ex.pop(i) for i in sorted(extra,reverse=True)][::-1]; assert (len(ex)-1,len(pr)-1)==(ne,np)
    for p,a in [(e[0],e[1]) for e in ex[1:]]+pr[1:]:
        r=rels(p); assert len(r)==2,p; t=solve(r)
        assert (t in a if isinstance(t,str) else t in pts(a)),(p,t,a)
    # every equation printed as a step is true at the solution (skips the no-solution and same-line examples)
    for p,s,_ in ex[1:]:
        t=solve(rels(p))
        if isinstance(t,str): continue
        for line in re.split(r'\\\\',plain(re.sub(r'\\begin\{array\}.*?\\end\{array\}',lambda m:m[0].replace('&','').replace(r'\;',''),s,flags=re.S))):
            line=line.split('&')[0]
            if 'array' in line or '}r@{}' in line or r'\hline' in line: continue
            for f in re.split(r'\\longrightarrow|\\qquad|\\;\\checkmark',line):
                f=f.replace(r'\;','').replace(r'\checkmark','').replace(r'\div','/').strip()
                if '=' in f and not f.startswith('('):
                    q=[E(u).subs({x:t[0],y:t[1]}) for u in f.split('=')]; assert all(v==q[0] for v in q),(p,f)
        for A in re.findall(r'\\begin\{array\}\{.*?r@\{\}\}(.*?)\\end\{array\}',s,flags=re.S):
            for row in A.split(r'\\'):
                row=row.replace('&','').replace(r'\hline','').replace('{}','').strip()
                u,v=row.split('='); assert (E(u)-E(v)).subs({x:t[0],y:t[1]})==0,row
    print('ok'); return new
if __name__=='__main__': new=run('04-029',14,16,(8,))
# added examples: 8, 11, 14, 15
if __name__=='__main__': assert solve([(x-4-y,'='),(3*x-2*y-10,'=')])==(2,-2)==pts(new[0][1])[-1]
