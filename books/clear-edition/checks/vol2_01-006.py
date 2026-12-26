from vol2_ch01_02_tools import *
ex,pr=solve_topic('01-006'); v=Symbol('v',real=True)
assert solveset(Abs(v-500)-8,v,S.Reals)=={492,508}   # practice 16
# added examples: 7, 8, 13, 17
assert solveset(Abs(v-40)-Rational(1,2),v,S.Reals)=={Rational(79,2),Rational(81,2)} and solveset(Abs(v+2)-5,v,S.Reals)=={3,-7}
