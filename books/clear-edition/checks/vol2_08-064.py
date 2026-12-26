from tex_v2c78 import *
radical_topic('08-064',skip=lambda a:'student' in a)
# added examples
r=S.sqrt; c=S.cbrt; z=lambda e:abs(S.N(e,30))<1e-25
assert z(3/r(5)-3*r(5)/5) and not z(3/r(5)-S.Rational(3,5)) and z(4/c(2)-2*c(4))
assert z(3/(r(10)+1)-(r(10)-1)/3) and z(r(3)/(5-r(3))-(5*r(3)+3)/22)
