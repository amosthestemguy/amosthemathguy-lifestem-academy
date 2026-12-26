from vol2_04_common import *
ex,pr=load('04-035'); new=[ex.pop(i) for i in (15, 11, 6, 5)][::-1]; assert (len(ex)-1,len(pr)-1)==(11,16)
col=lambda s:'$'+'$ $'.join(l.split('&')[0] for l in s.split(r'\\'))+'$'
for k,(p,s,g) in enumerate(ex[1:],1):
    if k<=9:
        r=rels(p); picture(r,g); assert ('no solution' in s)==(figure(g)[1] is None)
        if k in(4,9): assert corners(r)==set(pts(s))
picture([q for q in rels(col(ex[10][1])) if q[1]!='='],ex[10][2])
# 11: x+3 <= y <= x+c needs 3 <= c.   Practice 14: 2x+1 < y < 2x+c needs 1 < c.
assert r'c\ge 3' in ex[11][1] and pr[14][1]=='$c>1$'
W=[(x+20,'>='),(x-20,'<='),(y+20,'>='),(y-20,'<=')]
def area(rs): # area of the overlap inside a big window
    c=list(corners(rs+W))
    if len(c)<3: return 0
    m=(sum(p[0] for p in c)/len(c),sum(p[1] for p in c)/len(c)); c.sort(key=lambda p:float(sp.atan2(p[1]-m[1],p[0]-m[0])))
    return abs(sum(c[i][0]*c[i-1][1]-c[i-1][0]*c[i][1] for i in range(len(c))))/2
for k,(p,a) in enumerate(pr[1:],1):
    r=rels(p)
    if k in(4,5,13): assert set(pts(a))==corners(r)
    elif k==6: assert a.split()[0]==str(area(r))
    elif k==7: assert [sp.diff(sp.solve(q[0],y)[0],x) for q in r]==[3,3] and a.startswith('yes')
    elif k in(15,16): picture(rels(a),p)
    elif k==14: pass
    elif a=='no solution': assert area(r)==0 and solve(r)=='no solution'
    else:                                            # the answer describes the same region: same area as problem, answer, and both together
        q=rels(a)
        if any(o=='=' for _,o in q): assert len(q)==2 and all(any(sp.simplify(e/f).is_number for f,_ in r) for e,_ in q) and area(r)>0 and a.count('dashed')==sum(o in'<>' for _,o in r) and a.count('solid')==sum(o not in'<>' for _,o in r)
        else: assert area(r)==area(q)==area(r+q)>0
print('ok')
# added examples: 5, 6, 11, 15
for p,s,g in (new[0],new[2]): picture(rels(p),g)
assert area(rels(new[1][0]))==20 and area(rels(new[2][0]))==area([(y-x-1,'>=')])>0
for c in (1,2,3): assert (area([(y-3*x-2,'<='),(y-3*x-c,'>=')])>0)==(c<2)   # c=2 leaves the line itself
