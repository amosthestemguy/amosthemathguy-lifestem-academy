from tex_v2c78 import *
no=lambda a:'Solve' in a
simplify_topic('08-065',excluded=False,skip=lambda a:no(a) or 'student' in a)
for k,a,b in items('08-065'):
    if no(a):
        l,r=maths(a)[0].split('='); e=dict(SY); v=[int(t) for t in re.findall(r'=(\d+)(?=\s*(?:&|\$|$))','\n'.join(re.sub('&.*','',q) for q in rows(b)) if k=='ex' else b)][-1]
        assert re.search(r'x=.*%d'%v,b); e['x']=S.Integer(v); assert S.simplify(P(l,e).all()-sym(r))==0,a
        assert v>=0
# added examples
R=S.Rational; q=S.symbols('q',positive=True)
assert R(4,9)**R(3,2)==R(8,27) and S.Integer(16)**R(1,2)==4!=8 and S.simplify(1/S.root(q**2,3)-q**R(-2,3))==0
assert S.Integer(32)**R(2,5)==4 and S.Integer(4)**R(5,2)==32
