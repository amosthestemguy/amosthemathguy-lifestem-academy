from sympy import Matrix as M, symbols, solve, sqrt, cos, sin, pi, expand
k=symbols('k'); d=lambda *r:expand(M(r).det())
assert d([1,2,3],[0,4,5],[1,0,6])==22 and d([2,-1,4],[3,0,1],[5,2,-2])==9 and solve(d([1,0,2],[3,k,1],[2,1,5])-10)==[5]
J=M([[0,-1],[1,0]]); assert [tuple(J*M(p)) for p in((1,1),(4,1),(4,3))]==[(-1,1),(-1,4),(-3,4)]
t=pi/3; assert M([[cos(t),-sin(t)],[sin(t),cos(t)]])*M([2,0])==M([1,sqrt(3)])
assert M([[1,0],[0,-1]])*M([[0,1],[1,0]])==M([[0,1],[-1,0]])
assert 5*abs(d([3,1],[2,4]))==50 and 7*abs(d([1,3],[4,2]))==70
# practice
assert d([1,1,1],[1,2,3],[1,4,9])==2 and d([2,0,1],[3,-1,4],[1,5,2])==-28 and solve(d([k,1,2],[0,3,1],[1,0,2])-13)==[3]
assert M([[2,1],[0,3]])*M([3,-2])==M([4,-6]) and 3*M([[1,0],[0,-1]])==M([[3,0],[0,-3]]) and 9*d([2,1],[1,3])==45
assert [v for v in solve(4*(4*k-2)-24)+solve(4*(4*k-2)+24) if v>0]==[2]
# by hand: (-1,0;0,-1) sends (x,y) to (-x,-y), a half turn
