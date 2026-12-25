from _v2ch56 import *
ex,pr=load('05-042'); h=steps(ex); assert [a for a,_ in h]==[11]  # vertical layout: rows 2x^2-6x+10 and x^3-3x^2+5x
assert eq(L(mth(ex[10][0])[0]),L('x^3-x^2-x+10')) and eq(L('2(x^2-3x+5)'),L('2x^2-6x+10')) and eq(L('x(x^2-3x+5)'),L('x^3-3x^2+5x'))
answers(pr); print(len(ex),len(pr))
