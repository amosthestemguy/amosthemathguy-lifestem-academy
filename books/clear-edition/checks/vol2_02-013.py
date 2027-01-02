from vol2_ch01_02_tools import *
ex,pr=items('02-013'); new=[ex.pop(i-1) for i in (15, 5)]; n=0
inv=lambda m: 0 if m==zoo else zoo if m==0 else -1/m
def E(p): return [q for q in re.findall(r'\$([^$]*)\$',p) if '=' in q]
def rel(a,b):
    m,k=slope(a),slope(b); return 'parallel' if m==k and norm(a)!=norm(b) else 'perpendicular' if k==inv(m) else 'neither'
for kind,L in(('ex',ex),('pr',pr)):
    for p,s in L:
        a=s.replace('$','') if kind=='pr' else left(s)[-1]; e=E(p); n+=1
        if p.startswith('Find the slope'):
            m=slope(e[0])
            if ', and of' in p: assert expr(left(s)[0][2:])==m and expr(left(s)[1].split('}',1)[1])==m and expr(a.split('}',1)[1])==inv(m)
            else:
                w=inv(m) if 'perpendicular' in p else m
                assert ('undefined' in a) if w==zoo else expr(a)==w,(p,a,w)
        elif p.startswith('Are'):
            assert a.replace(r'\text{','').strip('}')==rel(*e),(p,a,rel(*e))
            if kind=='ex':
                for l in left(s):
                    if l.startswith('y='): assert norm(l) in map(norm,e),l
                    elif 'cdot' in l: assert eqs(l)[0]==True,l
        elif p.startswith('Write'):
            m=slope(e[0]); w=thru(pts(p)[0],m=inv(m) if 'perpendicular' in p else m); assert norm(a)==w,(p,a)
            if kind=='ex':
                for l in left(s):
                    if l.startswith('m='): assert expr(l[2:])==-w[0]/w[1]
                    else: assert norm(l) in (w,norm(e[0])),l
        else: assert a=='k=2' and slope('6x-3y=9')==2
assert n==len(ex)+len(pr); print('02-013 examples',len(ex),'practice',len(pr))
# added examples: 4, 5, 10, 15
assert inv(Rational(2,3))==Rational(-3,2) and inv(slope('x+2y=6'))==2
