from tex_v2c78 import *
no=lambda a:'Solve' in a
simplify_topic('08-065',excluded=False,skip=no)
for k,a,b in items('08-065'):
    if no(a):
        l,r=maths(a)[0].split('='); e=dict(SY); v=[int(t) for t in re.findall(r'=(\d+)(?=\s*(?:&|\$|$))','\n'.join(re.sub('&.*','',q) for q in rows(b)) if k=='ex' else b)][-1]
        assert re.search(r'x=.*%d'%v,b); e['x']=S.Integer(v); assert S.simplify(P(l,e).all()-sym(r))==0,a
        assert v>=0
