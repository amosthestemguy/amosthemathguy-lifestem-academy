from _v2ch56 import *
ex,pr=load('05-039'); new=[ex.pop(i-1) for i in (20, 19, 15, 10)][::-1]; assert not steps(ex); answers(pr)
assert [8,4,2,1,Rational(1,2),Rational(1,4),Rational(1,8)]==[Integer(2)**k for k in range(3,-4,-1)]
print(len(ex),len(pr))
# added examples: 10, 15, 19, 20
first=lambda e:[('$'+mth(q)[0]+'$',b) for q,b in e]
assert len(new)==4 and not steps(first(new))
