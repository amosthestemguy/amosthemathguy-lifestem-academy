from vol2_04_common import *
ex,pr=load('04-034'); new=[ex.pop(i) for i in (16, 15, 12, 4)][::-1]; assert (len(ex)-1,len(pr)-1)==(12,14)
col=lambda s:'$'+'$ $'.join(l.split('&')[0] for l in s.split(r'\\'))+'$'
for k,(p,s,g) in enumerate(ex[1:],1):
    r=rels(p)
    if k<=3: assert ('Yes' in s)==all(ok(q,pts(p)[0]) for q in r)
    elif k<=10: picture(r,g)
    if k in(9,10): assert corners(r)<=set(pts(s)) and len(corners(r))==(3 if k==9 else 4)
    if k in(5,7): assert solve(r) in pts(s)
    if k in range(4,10): t=[q for q in pts(col(s))][-1]; assert all(ok(q,t) for q in r),(k,t)   # the test point
picture([q for q in rels(col(ex[11][1])) if q[1]!='='],ex[11][2]); picture([q for q in rels(col(ex[12][1])) if q[1]!='='],ex[12][2])
for k,(p,a) in enumerate(pr[1:],1):
    r=rels(p)
    if k<=4: assert a==('yes' if all(ok(q,pts(p)[0]) for q in r) else 'no')
    elif k<=10:
        assert pts(a)==[solve(r)]
        for q,part in zip(r,a.split(';')[0].split(' and ',1) if ' and on' not in a else re.split(r' and (?=on or)',a.split(';')[0])):
            v=y if q[0].coeff(y)!=0 else x; up=(q[1][0]=='>')==(q[0].coeff(v)>0)
            assert ({(y,True):'above',(y,False):'below',(x,True):'right',(x,False):'left'}[v,up] in part) and (('on or' in part)==(q[1] in('<=','>='))),(k,part)
            assert sp.simplify(rels(part)[0][0]/q[0]).is_number
    elif k<=12: assert set(pts(a))==corners(r)
    else: picture(rels(a),p)
print('ok')
# added examples: 4, 12, 15, 16
q=rels(new[0][0]); assert [ok(t,(2,5)) for t in q]==[True,False]
r=rels(new[1][0]); picture(r,new[1][2]); assert corners(r)=={(1,0),(5,0),(1,4)}<=set(pts(new[1][1])) and all(ok(t,(2,1)) for t in r)
r=[t for t in rels(col(new[2][1])) if t[1]!='=']; picture(r,new[2][2]); assert all(ok(t,(0,0)) for t in r)
assert [ok(t,(3,6)) for t in [(x+y-8,'<='),(x-2,'>='),(y,'>=')]]==[False,True,True]
