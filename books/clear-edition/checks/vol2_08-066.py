from tex_v2c78 import *
no=lambda a:'greater' in a
radical_topic('08-066',skip=no)
for k,a,b in items('08-066'):
    if no(a):
        p,q=maths(a)[:2]; g=p if val(p)>val(q) else q
        assert (b.startswith('$'+g+'$') if k=='pr' else rows(b)[-1].startswith(g+'>')),a
assert 10**2==100 and 5**3==125 and 3**3>5**2 and 3**2>2**3
