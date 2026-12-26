from vol2_ch01_02_tools import *
ex,pr=solve_topic('01-003')
x,k=symbols('x k'); assert solve(expand(3*(x+k)-3*x-12),k)==[4] and solve(4*x+k-4*x-9,k)==[9]   # practice 15, 16
# added examples: 4, 9, 13, 14
assert solve(5-2*(x-3)-1)==[5] and solve(expand(2*(x+k)-2*x-14),k)==[7]
