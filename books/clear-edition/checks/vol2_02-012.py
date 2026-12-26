from vol2_ch01_02_tools import *
ex,pr=items('02-012'); new=[ex.pop(i-1) for i in (6, 5)]; n=0
for kind,L in(('ex',ex),('pr',pr)):
    for p,s in L:
        P=pts(p); sl=re.search(r'slope \$?(-?[\d]+|-?\\dfrac\{\d\}\{\d\})\$?',p); n+=1
        if 'horizontal' in p: w=(0,1,-P[0][1])
        elif 'vertical' in p: w=(1,0,-P[0][0])
        elif len(P)==2: w=thru(*P)
        elif sl: w=thru(P[0],m=expr(sl[1]))
        elif 'same slope' in p: w=thru(P[0],m=slope('3x+y=7'))
        else: w=norm(re.search(r'\$(.*)\$',p)[1])
        if kind=='pr': assert norm(s)==w,(p,s,w)
        else:
            f=[l for l in left(s) if 'Check' not in l][-1]; assert norm(f)==w,(p,f,w)
            if 'x' in f and 'y' in f: assert line_steps(s)==w
            for l in left(s):
                if l.startswith('m=') and '{0}' not in l: assert all(expr(q)==-w[0]/w[1] for q in l.split('=')[1:])
                if l.startswith(r'\text{Check: }'): assert eqs(l[14:])[0]==True
        if 'tandard form' in p:   # integers, A not negative, no common factor
            q=eqs((s if kind=='pr' else left(s)[-1]).replace('$',''))[0]; c=Poly(q.lhs,X,Y); A,B,C=c.coeff_monomial(X),c.coeff_monomial(Y),q.rhs
            assert all(v.is_integer for v in(A,B,C)) and A>0 and gcd(gcd(A,B),C)==1
assert n==len(ex)+len(pr); print('02-012 examples',len(ex),'practice',len(pr))
# added examples: 5, 6, 13, 17
assert norm('y=2x-8')==thru((2,-4),m=slope('2x-y=1'))==norm('y+4=2(x-2)') and norm('y=2x+7')==thru((-3,1),m=2)==norm('y-1=2(x+3)')
