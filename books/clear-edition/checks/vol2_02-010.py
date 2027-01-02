from vol2_ch01_02_tools import *
ex,pr=items('02-010'); new=[ex.pop(i-1) for i in (14, 10, 6, 5)]; n=0
def last(s): return re.findall(r'-?\\dfrac\{-?\d+\}\{\d+\}|-?\d+',s)[-1]
for kind,L in(('ex',ex),('pr',pr)):
    for p,s in L:
        a=s if kind=='pr' else left(s)[-1]; P=pts(p)
        if p.startswith('Find the slope through'):
            (x1,y1),(x2,y2)=P; m=None if x1==x2 else (y2-y1)/(x2-x1)
        elif p.startswith('Find the slope of'):
            e=re.search(r'\$(.*)\$',p)[1]; m=slope(e)
            if kind=='ex': assert all(slope(l)==m for l in left(s) if 'x' in l)
        else: continue
        n+=1
        if m is None: assert 'undefined' in a
        else: assert expr(last(a.split('=')[-1]))==m,(p,a,m)
        if kind=='ex' and m is not None:   # every fraction written in the steps equals the slope
            for l in left(s):
                if '_' in l or 'y' in l: continue
                for e in l.split('=')[1:]: assert expr(e)==m,(p,l)
k=Symbol('k'); R=Rational
assert solve((11-k)/3-3)==[2] and solve(R(8)/(4-k)-4)==[2] and solve((k-1)/R(-8)+R(3,4))==[7]
assert solve((k-1)/6-R(1,2))==[4] and solve(R(10)/(6-k)-5)==[4] and R(2,24)==R(1,12); n+=7
assert n==len(ex)+len(pr),n; print('02-010 examples',len(ex),'practice',len(pr))
# added examples: 5, 6, 10, 14
assert R(40,500)==R(2,25)==R(8,100) and R(9-3,5-2)==2 and R(9-3,2-5)==-2 and slope('y=-5')==0 and slope('x=2')==zoo and abs(slope('y=-4x+1'))>abs(slope('y=3x+1'))
