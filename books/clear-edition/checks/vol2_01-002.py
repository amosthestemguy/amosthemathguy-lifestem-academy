from vol2_ch01_02_tools import *
ex,pr=solve_topic('01-002')
x=Symbol('x'); assert solve(5*x-8-2)[0]**2+1==5   # practice 16
# added examples: 4, 5, 9, 16
assert solve(9-3*x-15)==[-2]
