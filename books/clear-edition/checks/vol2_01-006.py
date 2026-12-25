from vol2_ch01_02_tools import *
ex,pr=solve_topic('01-006'); v=Symbol('v',real=True)
assert solveset(Abs(v-500)-8,v,S.Reals)=={492,508}   # practice 16
