from vol2_04_common import *
ex,pr=load('04-032'); new=[ex.pop(i) for i in (16, 13, 12, 10)][::-1]; assert (len(ex)-1,len(pr)-1)==(12,15)
def side(r): # what to shade, from the inequality solved for y (or x)
    e,op=r; v=y if e.coeff(y)!=0 else x; up=(op[0]=='>')==(e.coeff(v)>0); return ('above' if up else 'below') if v==y else ('right' if up else 'left')
for k,(p,s,g) in enumerate(ex[1:],1):
    r=rels(p)[0]
    if k<=3: assert ('Yes' in s)==ok(r,pts(p)[0])
    else: assert 'shade '+side(r) in s and ('ashed' in s)==(r[1] in '<>') ; picture([r],g)
for k,(p,a) in enumerate(pr[1:],1):
    if k<=3: assert a==('yes' if ok(rels(p)[0],pts(p)[0]) else 'no')
    elif k<15:
        r=rels(p)[0]; assert a.endswith('shade '+side(r)) and a.startswith('dashed' if r[1] in '<>' else 'solid'),(p,a)
        assert all(r[0].subs({x:q[0],y:q[1]})==0 for q in pts(a)); L=rels(a.replace('line',''))
        assert (len(pts(a))==2 or sp.simplify(L[0][0]/r[0]).is_number),(p,a)
    else: assert a==', '.join(str(i) for i in range(-50,51) if 2<i+1 and i<=5)
print('ok')
# added examples: 10, 12, 13, 16
for (p,s,g),e in zip(new,['x+4y<4','x-y>2','-y<x+1',r'x\le 3']): r=rels('$'+e+'$')[0]; assert '$'+e+'$' in p and 'shade '+side(r) in s and ('dashed' in s)==(r[1] in '<>') and ('checkmark' in s)==ok(r,(0,0)); picture([r],g)
