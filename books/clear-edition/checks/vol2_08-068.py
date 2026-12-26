from tex_v2c78 import *
simplify_topic('08-068',excluded=False,problem=lambda a:maths(a)[0],skip=lambda a:'i^{23}' in a or 'student' in a)
assert S.I**23==-S.I and divmod(23,4)==(5,3)
# added examples
r=S.sqrt; I=S.I
assert S.expand(r(-50)+r(-8)-7*I*r(2))==0 and r(-2)*r(-8)==-4 and S.expand(3*I*(2+7*I))==-21+6*I and S.expand((3+I)**2)==8+6*I
