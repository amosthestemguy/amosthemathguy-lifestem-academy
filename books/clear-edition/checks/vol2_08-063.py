from tex_v2c78 import *
radical_topic('08-063',skip=lambda a:'student' in a)
# added examples
q=S.symbols('q',positive=True); r=S.sqrt
assert (3*r(5))**2==45 and S.simplify(8*r(45*q**3)/(2*r(5*q))-12*q)==0 and S.simplify(r(60)/r(5)-2*r(3))==0
assert S.expand((r(7)+r(2))**2)==9+2*r(14)
