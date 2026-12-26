from vol2_ch01_02_tools import *
ex,pr=solve_topic('01-001')
x=Symbol('x'); assert 3*solve(x-7-12)[0]==57 and solve(4*x-20)[0]+9==14   # practice 15, 16
# added examples: 6, 7, 14, 15
assert solve(x+6+2)==[-8] and solve(x/6+3)[0]+20==2
