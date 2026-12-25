from tex_v2c78 import *
simplify_topic('08-068',excluded=False,problem=lambda a:maths(a)[0],skip=lambda a:'i^{23}' in a)
assert S.I**23==-S.I and divmod(23,4)==(5,3)
