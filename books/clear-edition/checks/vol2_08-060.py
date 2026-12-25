from tex_v2c78 import *
no=lambda a:'which $x$' in a or 'sqrt{-' in a
radical_topic('08-060',skip=no)
x=SY['x']
for k,a,b in items('08-060'):
    if 'which $x$' in a:                                   # domain: radicand >= 0
        r=sym(re.search(r'sqrt\{(.*?)\}',a)[1]); t=re.findall(r'x\\([gl])eq (-?\d+)',b)[-1]
        s=S.solve_univariate_inequality(r>=0,x,relational=False)
        assert s==(S.Interval(int(t[1]),S.oo) if t[0]=='g' else S.Interval(-S.oo,int(t[1]))),a
    elif no(a): assert 'ot a real number' in b and sym(re.search(r'sqrt\{(.*?)\}',a)[1])<0
