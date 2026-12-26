from sympy import *
x,a=symbols('x a',real=True); A=Abs
def V(e):  # corner: smallest or largest value, and where
    X=[Rational(i,2) for i in range(-40,41)]; Y=[e.subs(x,t) for t in X]; up=Y[0]>Y[20*2] ; b=min(Y) if up else max(Y); return (X[Y.index(b)],b,'up' if up else 'down')
def Z(e): return sorted(solveset(e,x,S.Reals))
assert [V(A(x-5)),V(A(x)+4),V(-2*A(x+1)-3),V(A(x)+1)]==[(5,0,'up'),(0,4,'up'),(-1,-3,'down'),(0,1,'up')]
pts=lambda e,P:all(e.subs(x,p)==q for p,q in P)
assert pts(A(x-2)-1,[(2,-1),(3,0),(1,0),(5,2),(-1,2)]) and pts(2*A(x+3)-4,[(-3,-4),(-2,-2),(-4,-2),(-1,0),(-5,0)]) and pts(-A(x)+4,[(0,4),(1,3),(-1,3),(4,0),(-4,0)])
assert [Z(A(x+1)-3),Z(2*A(x-3)-8),Z(3*A(x+2)-9),Z(A(x)+2)]==[[-4,2],[-1,7],[-5,1],[]] and pts(A(x+1)-3,[(0,-2)])
W=lambda h,k,p,q:solve(a*abs(p-h)+k-q,a)[0]
assert [W(1,-4,3,0),W(-2,1,0,2)]==[2,Rational(1,2)] and V(-3*A(x-2)+5)==(2,5,'down')
# practice
assert [V(A(x+6)),V(A(x-3)+7),V(A(x-8)-5),V(-A(x+2)+6)]==[(-6,0,'up'),(3,7,'up'),(8,-5,'up'),(-2,6,'down')] and V(-2*A(x))[2]=='down'
assert pts(A(x+1)-3,[(2,0)]) and pts(3*A(x-4),[(1,9)]) and Z(A(x)-9)==[-9,9] and [len(Z(A(x)-k)) for k in (-1,0,1)]==[0,1,2]
assert pts(A(x+2)-1,[(-2,-1),(-1,0),(-3,0)]) and pts(-2*A(x-1)+4,[(1,4),(-1,0),(3,0)])
assert [Z(A(x-4)-6),Z(2*A(x+1)-6),Z(4*A(x)+8)]==[[-2,10],[-4,2],[]] and pts(2*A(x+1)-6,[(0,-4)]) and [W(0,-2,2,4),W(-3,5,1,1)]==[3,-1]
# added examples: 5, 6, 10, 18
assert V(A(x+4)-2)==(-4,-2,'up') and V(-3*A(x-2)+1)==(2,1,'down') and W(3,6,5,2)==-2
assert pts(A(x-1)/2-2,[(1,-2),(3,-1),(-1,-1),(5,0),(-3,0)])
