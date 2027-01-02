from tex_v2c78 import *
T=items('07-052'); ONLYX=[a for k,a,b in T if 'Find the excluded' in a]+[a for k,a,b in T if k=='pr'][:3]
simplify_topic('07-052',skip=lambda a:a in ONLYX or 'student' in a)
for k,a,b in T:                          # excluded values only
    if a in ONLYX:
        d=[]; sym(max(maths(a),key=len),d); assert conds(d)==printed(CONDS(k,b)),a
# added examples
x=S.Symbol('x')
assert set(S.solve(x**2-2*x-8,x))=={4,-2} and S.cancel((3*x**2+7*x+2)/(x**2+2*x)-(3*x+1)/x)==0
assert S.Rational(6+6,6)==2!=6 and S.simplify((x+6)/6-x)!=0 and S.cancel((6-2*x)/(x**2-3*x)+2/x)==0
