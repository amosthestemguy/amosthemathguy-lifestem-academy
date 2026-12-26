from _v2ch56 import *
ex,pr=load('06-047'); new=[ex.pop(i-1) for i in (17, 15, 11, 6)][::-1]; x=Symbol('x'); acsteps(ex,(13,))
for s in ('x^2+5x+7','x^2+4x+6'): assert Poly(L(s),x).is_irreducible
assert [(p,20//p,p+20//p) for p in (1,2,4)]==[(1,20,21),(2,10,12),(4,5,9)]
facs(pr,(11,16)); assert {p+12//p for p in (1,2,3,4,6,12,-1,-2,-3,-4,-6,-12)}=={7,-7,8,-8,13,-13}
print(len(ex),len(pr))
# added examples: 6, 11, 15, 17
first=lambda e:[('$'+mth(q)[0]+'$',b) for q,b in e]

acsteps(first(new[:3])); assert Poly(L('x^2+3x-6'),x).is_irreducible and {p-6//p for p in (1,2,3,6)}=={5,-5,1,-1}
