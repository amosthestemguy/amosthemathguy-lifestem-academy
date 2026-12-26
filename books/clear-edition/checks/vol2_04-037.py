from vol2_04_common import *
ex,pr=load('04-037'); new=[ex.pop(i) for i in (15, 12, 11, 4)][::-1]; assert (len(ex)-1,len(pr)-1)==(11,13)
def obj(p): return E(re.search(r'\$[PC]=([^$]*)\$',p)[1])
num=lambda t:int(re.search(r'(\d+)',t)[1])
def table(s,f): # every "(a,b): value" line
    n=0
    for a,b,v in re.findall(r'\((\d+),(\d+)\)\\text\{: \} (\d+)',s): n+=1; assert f.subs({x:int(a),y:int(b)})==int(v),(a,b,v)
    return n
def given(p,mode):
    f=obj(p); v={q:f.subs({x:q[0],y:q[1]}) for q in pts(p)}; b=(max if mode=='max' else min)(v.values()); return b,[q for q in v if v[q]==b]
for k in(1,2,3):
    p,s,_=ex[k]; b,q=given(p,'min' if 'minimum' in p else 'max'); m=re.search(r'\\text\{m\w+ \} (\d+) \\text\{ at \} (.*?)&',s); assert int(m[1])==b and pts(m[2])==q
    assert k==1 or table(s,obj(p))==len(pts(p))
for k in range(4,10):
    p,s,g=ex[k]; r=[q for q in rels(p)]; f=obj(p); picture(r,g); assert table(s,f)==len(corners(r))
    for w in('max','min'):
        for line in s.split(r'\\'):
            if w+'.' in line: b,q=value(r,f,w); assert num(line)==b and set(pts(line))==q,(k,line)
J=[(2*x+3*y-24,'<='),(4*x+y-28,'<='),(x,'>='),(y,'>=')]; assert value(J,9*x+6*y,'max')==(78,{(6,4)}) and table(ex[10][1],9*x+6*y)==4 and '78' in ex[10][1]; picture(J,ex[10][2])
D=[(2*x+y-8,'>='),(x+3*y-9,'>='),(x,'>='),(y,'>=')]; assert value(D,3*x+2*y,'min')==(13,{(3,2)}) and table(ex[11][1],3*x+2*y)==3 and '13' in ex[11][1]; picture(D,ex[11][2])
for k in(1,2,3): b,q=given(pr[k][0],'min' if 'minimum' in pr[k][0] else 'max'); assert num(pr[k][1])==b and pts(pr[k][1])==q
for k in range(4,11):
    p,a=pr[k]; r=rels(p); f=obj(p)
    if k==8: assert a.split(';')[0].startswith('minimum %s at'%value(r,f,'min')[0]) and set(pts(a.split(';')[0]))==value(r,f,'min')[1] and 'maximum %s at'%value(r,f,'max')[0] in a and set(pts(a.split(';')[1]))==value(r,f,'max')[1]
    else: b,q=value(r,f,'min' if 'minimum' in p else 'max'); assert num(a)==b and set(pts(a))==q,(k,b,q)
q1=[(x,'>='),(y,'>=')]
for k,r,f,m in((11,[(2*x+3*y-24,'<='),(x+y-10,'<=')],5*x+6*y,'max'),(12,[(3*x+6*y-24,'>='),(x+y-6,'>=')],2*x+3*y,'min'),(13,[(2*x+2*y-16,'<='),(x+3*y-18,'<=')],30*x+50*y,'max')):
    b,q=value(r+q1,f,m); (a1,b1),=q; assert [int(t) for t in re.findall(r'\d+',pr[k][1])]==[b,a1,b1],k
print('ok')
# added examples: 4, 11, 12, 15
b,q=given(new[0][0].split('. \\;')[0],'max'); assert b==17 and q==[(4,3)] and table(new[0][1],2*x+3*y)==4
for (p,s,g),w,v in zip(new[1:3],('max','min'),((68,{(4,4)}),(18,{(3,2)}))): r=rels(p); picture(r,g); assert table(s,obj(p))==len(corners(r)) and value(r,obj(p),w)==v and w+'. } %d'%v[0] in s
J=[(3*x+y-15,'<='),(x+y-7,'<='),(x,'>='),(y,'>=')]; assert value(J,8*x+5*y,'max')==(47,{(4,3)}) and table(new[3][1],8*x+5*y)==4==len(corners(J)); picture(J,new[3][2])
