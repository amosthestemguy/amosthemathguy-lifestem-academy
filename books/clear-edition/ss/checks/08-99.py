from sympy import Matrix as M, symbols, solve, Rational as R
x,y,k=symbols('x y k')
assert M([[4,0,7,1],[2,5,3,6]]).shape==(2,4)                                              #1 B
assert M([[3,-2],[1,5]])-M([[-1,4],[0,2]])==M([[4,-6],[1,3]])                             #2 C
assert 3*M([2,-1])+M([1,4])==M([7,1])                                                     #3 A
s=solve([x+1-5,y+6]);assert s[x]+s[y]==-2                                                 #4 D
assert M([[2,-3]])*M([5,1])==M([7])                                                       #5 B
assert (M.zeros(3,4)*M.zeros(4,2)).shape==(3,2)                                           #6 C
assert M([[1,2],[0,3]])**2==M([[1,8],[0,9]])                                              #7 A
assert M([[-4,3],[2,-5]]).det()==14                                                       #8 D
assert [M(a).det()==0 for a in([[2,1],[1,2]],[[3,6],[2,4]],[[1,0],[0,1]],[[4,1],[3,1]])]==[0,1,0,0] #9 B
assert M([[3,4],[2,3]]).inv()==M([[3,-4],[-2,3]])                                         #10 A
assert set(solve(k*(k-3)-10))=={5,-2}                                                     #11 C
assert M([[1,2],[1,-1]]).inv()*M([8,-1])==M([2,3])                                        #12 D
A,B=M([[2,-1],[3,4]]),M([[0,5],[-2,1]]);assert 2*A-3*B==M([[4,-17],[12,5]]) and A*B==M([[2,9],[-8,19]]) and (A*B).det()==110
N=M([[5,3],[4,3]]);assert N.det()==3 and N.inv()==R(1,3)*M([[3,-3],[-4,5]]) and N.inv()*M([19,17])==M([2,3])
P=M([[1,3],[2,0]]);assert set(solve(x*(x+1)-6))=={2,-3} and P**2-P==M([[6,0],[0,6]])
q=M([[12,20],[15,8]])*M([400,150]);assert q==M([7800,7200]) and q[0]+q[1]+10*400+10*150==20500
