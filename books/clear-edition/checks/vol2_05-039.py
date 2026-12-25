from _v2ch56 import *
ex,pr=load('05-039'); assert not steps(ex); answers(pr)
assert [8,4,2,1,Rational(1,2),Rational(1,4),Rational(1,8)]==[Integer(2)**k for k in range(3,-4,-1)]
print(len(ex),len(pr))
