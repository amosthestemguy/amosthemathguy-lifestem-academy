from vol2_ch01_02_tools import *
ex,pr=items('02-011'); new=[ex.pop(i-1) for i in (4,)]; n=0
for kind,L in(('ex',ex),('pr',pr)):
    for p,s in L:
        P=pts(p); ms=re.findall(r'\$([^$]*=[^$]*)\$',p); a=s if kind=='pr' else left(s)[-1]; n+=1
        if p.startswith('Find the slope and'):
            N=norm(ms[0]); b=-N[2]/N[1]; assert expr(re.search(r'm=([^,]*),',a)[1])==slope(ms[0]) and pts(a)==[(0,b)],(p,s)
        elif p.startswith('Write $'):
            w=norm(ms[0]); f=a if kind=='pr' else [l for l in left(s) if re.match(r'y=',l)][-1]
            assert norm(f)==w and f.replace('$','').startswith('y='),(p,s)
            if kind=='ex':
                assert line_steps(s)==w
                if 'm=' in a: assert expr(re.search(r'm=([^,]*),',a)[1])==slope(ms[0]) and pts(a)[0][1]==-w[2]/w[1]
        elif 'with slope' in p:
            m=expr(re.search(r'slope \$?(.*?)\$? and',p)[1]); assert norm(a)==thru(P[0],m=m),(p,s)
        elif 'equation of the line through' in p: assert norm(a)==thru(*P),(p,s)
        elif p.startswith('The line'):
            e=eqs(ms[0])[0].subs({X:P[0][0],Y:P[0][1]}); v,=e.free_symbols; assert eqs(a.replace('$',''))[0].rhs==solve(e,v)[0]
            if kind=='ex': assert all(solve(eqs(l)[0],v)==solve(e,v) for l in left(s))
        elif p.startswith('Graph'):
            e=eqs(ms[0] if ms else re.search(r'\$(.*)\$',p)[1])[0]; q=pts(s); assert len(q)>=2 and all(e.subs({X:u,Y:v})==True for u,v in q),(p,s)
            if kind=='ex': assert expr([l for l in left(s) if l.startswith('m=')][0].split('=')[1])==slope(re.search(r'\$(.*)\$',p)[1])
        else: assert p.startswith('Does') and slope(ms[0])>0 and s=='up'
assert n==len(ex)+len(pr); print('02-011 examples',len(ex),'practice',len(pr))
# added examples: 4, 9, 13, 17
assert slope('y=4-3x')==-3 and norm('y=4-3x')==norm('y=-3x+4')
