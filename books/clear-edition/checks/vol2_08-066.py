from tex_v2c78 import *
no=lambda a:'greater' in a or 'student' in a
radical_topic('08-066',skip=no)
for k,a,b in items('08-066'):

    if 'greater' in a:
        p,q=maths(a)[:2]; g=p if val(p)>val(q) else q
        assert (b.startswith('$'+g+'$') if k=='pr' else rows(b)[-1].startswith(g+'>')),a
assert 10**2==100 and 5**3==125 and 3**3>5**2 and 3**2>2**3
# added examples
q=S.symbols('q',positive=True); z=lambda e:abs(S.N(e,30))<1e-25
assert S.simplify(S.root(25*q**2,4)**2-5*q)==0 and S.simplify(S.root(q**5,6)/S.sqrt(q)-S.cbrt(q))==0
assert z(S.root(5,4)*S.sqrt(2)-S.root(20,4)) and z(S.cbrt(2)*S.sqrt(5)-S.root(500,6)) and not z(S.cbrt(2)*S.sqrt(5)-S.root(10,6))
