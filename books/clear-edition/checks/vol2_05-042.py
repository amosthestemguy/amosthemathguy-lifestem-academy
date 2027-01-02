from _v2ch56 import *
ex,pr=load('05-042'); new=[ex.pop(i-1) for i in (17, 12, 11, 5)][::-1]; h=steps(ex); assert [a for a,_ in h]==[11]  # vertical layout: rows 2x^2-6x+10 and x^3-3x^2+5x
assert eq(L(mth(ex[10][0])[0]),L('x^3-x^2-x+10')) and eq(L('2(x^2-3x+5)'),L('2x^2-6x+10')) and eq(L('x(x^2-3x+5)'),L('x^3-3x^2+5x'))
answers(pr); print(len(ex),len(pr))
# added examples: 5, 11, 12, 17
first=lambda e:[('$'+mth(q)[0]+'$',b) for q,b in e]

a,b=[L(m) for m in mth(new[0][0])]; assert all(eq(a*b,L(r.replace('\\text{ ft}^2','').strip('='))) for r in rows(new[0][1]))
assert not steps(first(new[1:]))
