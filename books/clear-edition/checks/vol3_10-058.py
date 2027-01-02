# Pairs: angle k -> (side of t, between?, above/below its line). 1 TL,2 TR,3 BL,4 BR at m; 5..8 same at n.
def name(a,b):
    pos=lambda k:(k-1)%4; left=lambda k:k%2==1; inside=lambda k:k in(3,4,5,6)
    assert (a<5)!=(b<5)
    if pos(a)==pos(b): return 'corr'
    if inside(a)and inside(b): return 'CI' if left(a)==left(b) else 'AI'
    if not inside(a)and not inside(b) and left(a)!=left(b): return 'AE'
for p,n in {(3,6):'AI',(1,5):'corr',(2,7):'AE',(4,6):'CI',(4,8):'corr',(4,5):'AI',(1,8):'AE',(3,5):'CI',(2,6):'corr'}.items(): assert name(*p)==n
# Box: parallel = same direction, perpendicular = share a vertex, skew = the rest.
def box(names,edge):
    c=dict(zip(names,[(0,0,0),(1,0,0),(1,1,0),(0,1,0),(0,0,1),(1,0,1),(1,1,1),(0,1,1)])); ax=lambda e:[c[e[0]][i]!=c[e[1]][i] for i in range(3)].index(True)
    E=[a+b for a in names for b in names if a<b and sum(c[a][i]!=c[b][i] for i in range(3))==1 and a+b!=edge]
    s=lambda l:sorted(''.join(sorted(x)) for x in l)
    return s(e for e in E if ax(e)==ax(edge)),s(e for e in E if ax(e)!=ax(edge) and set(e)&set(edge)),s(e for e in E if ax(e)!=ax(edge) and not set(e)&set(edge))
assert box('ABCDEFGH','AB')==(['CD','EF','GH'],['AD','AE','BC','BF'],['CG','DH','EH','FG'])
assert box('JKLMNPQR','JN')==(['KP','LQ','MR'],['JK','JM','NP','NR'],['KL','LM','PQ','QR'])
assert 'KL' in box('JKLMNPQR','NR')[0] and 'LQ' in box('JKLMNPQR','NP')[2] and 'CG' in box('ABCDEFGH','AE')[0]
# Postulate questions checked by hand: Ex 9-11, Pr 13, 14.
# added examples
_A,_D,_C,_G=(0,0,0),(0,1,0),(1,1,0),(1,1,1)
_u=[b-a for a,b in zip(_A,_D)];_v=[b-a for a,b in zip(_C,_G)];_w=[b-a for a,b in zip(_A,_C)]
import sympy as _sp; assert _sp.Matrix([_u,_v,_w]).det()!=0
