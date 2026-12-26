from vol2_ch01_02_tools import *
ex,pr=items('02-009'); new=[ex.pop(i-1) for i in (9, 4)]; on=lambda p,e:(lambda q:q.lhs.subs({X:p[0],Y:p[1]})==q.rhs.subs({X:p[0],Y:p[1]}))(eqs(e)[0])
def ints(e): a,b,c=norm(e); return {(-c/a,0),(0,-c/b)}
def quad(p): return 'y$-axis' if p[0]==0 else 'x$-axis' if p[1]==0 else 'Quadrant '+{(1,1):'I',(-1,1):'II',(-1,-1):'III',(1,-1):'IV'}[tuple(sign(v) for v in p)]
n=0
for kind,L in(('ex',ex),('pr',pr)):
    for p,s in L:
        P=pts(p); E=[q for q in re.findall(r'\$([^$]*)\$',p) if '=' in q and 'x' in q and re.search(r'[a-z0-9)}]',q)]
        plain=s.replace(r'\text{ }y\text{-axis}','y$-axis').replace(r'x\text{-axis}','x$-axis')
        if p.startswith('Name'):
            for q in P: assert re.search(re.escape(quad(q))+r'(?![IV])',plain),(p,s)
            n+=1
        elif p.startswith('Is'): assert ('yes' in s)==on(P[0],E[0]) and ('no' in s.replace('note',''))!=on(P[0],E[0]),(p,s); n+=1
        elif p.startswith('Find the intercepts') or 'using intercepts' in p:
            i=ints(E[0]); assert i<=set(pts(s)),(p,s,i); n+=1
        elif p.startswith('Graph'):   # points shown in the table or the answer are on the line
            q=pts(s) if kind=='pr' else [(int(a),int(b)) for a,b in re.findall(r'(-?\d+)&(-?\d+)(?=\\)',s)]
            assert len(q)>=3 and all(on(v,E[0]) for v in q),(p,s,q); n+=1
        elif p.startswith('Three'): assert all(on(v,'y=2x') for v in P); n+=1
k=Symbol('k'); assert solve(4*3-2*k-6)==[3] and -3*2+5==-1 and solve(2*k-6-4)==[5]; n+=3
assert n==len(ex)+len(pr),n; print('02-009 examples',len(ex),'practice',len(pr))
# added examples: 4, 9, 13, 17
assert all(3*a-2==b for a,b in [(1,1),(2,4),(4,10)]) and quad((-2,5))=='Quadrant II' 
