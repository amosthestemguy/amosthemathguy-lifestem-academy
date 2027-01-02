from _sat import *
F=Rational
def cnt(e1,e2):
    s=linsolve([e1,e2],x,y)
    return 'none' if s==S.EmptySet else 'infinitely many' if any(q.free_symbols for q in list(s)[0]) else 'one'
def Q(a1,b1,c1,a2,b2,c2):return cnt(a1*x+b1*y-c1,a2*x+b2*y-c2)
for q,A in [("x+y=5$ and $x+y=8",(1,1,5,1,1,8)),("x-y=2$ and $3x-3y=6",(1,-1,2,3,-3,6)),("2x+y=1$ and $x+2y=1",(2,1,1,1,2,1)),("y=3x+2$ and $y=3x-2",(3,-1,-2,3,-1,2)),("4x-2y=6$ and $y=2x-3",(4,-2,6,2,-1,3)),("y=x$ and $y=-x",(1,-1,0,1,1,0))]:
    P(f"How many solutions? ${q}$",Q(*A),True)
P("$x+4y=7$ and $3x+ky=1$ have no solution. Find $k$.","12",12 if Q(1,4,7,3,12,1)=='none' else 0)
P("$2x-y=5$ and $8x-4y=c$ have infinitely many solutions. Find $c$.","20",20 if Q(2,-1,5,8,-4,20)=='infinitely many' else 0)
M("Which system has no solution?","$x+2y=4$, $2x+4y=9$",["$x+2y=4$, $2x+4y=8$","$x+2y=4$, $2x-4y=8$","$x+2y=4$, $2x+y=4$"],[Q(1,2,4,2,4,9),Q(1,2,4,2,4,8),Q(1,2,4,2,-4,8),Q(1,2,4,2,1,4)]==['none','infinitely many','one','one'],'left side doubled, right side not')
M("$6x+9y=12$ and $4x+by=8$ are the same line. What is $b$?","6",["7","9","13.5"],6 if Q(6,9,12,4,6,8)=='infinitely many' else 0,'the factor is $\\frac23$')
M("$kx-3y=4$ and $4x-5y=7$ have no solution. What is $k$?","$\\frac{12}{5}$",["$\\frac{15}{4}$","$\\frac{20}{3}$","4"],F(12,5) if Q(F(12,5),-3,4,4,-5,7)=='none' else 0,'$\\frac k4=\\frac35$')
M("$y=ax+3$ and $2x+5y=20$ have no solution. What is $a$?","$-\\frac25$",["$\\frac25$","$-\\frac52$","2"],-F(2,5) if Q(F(2,5),1,3,2,5,20)=='none' else 0,'the second line has slope $-\\frac25$')
M("For which $k$ does the system $kx+y=1$, $9x+ky=3$ have infinitely many solutions?","3",["$-3$","9","1"],True,'$\\frac k9=\\frac1k=\\frac13$')
assert Q(3,1,1,9,3,3)=='infinitely many' and Q(-3,1,1,9,-3,3)=='none'
M("The lines $y=\\frac23x+1$ and $4x-6y=n$ do \\emph{not} meet. Which value can $n$ not have?","$-6$",["6","0","1"],-6 if Q(-F(2,3),1,1,4,-6,-6)=='infinitely many' else 0,'with $n=-6$ they are the same line')
M("A system of two linear equations has the solutions $(1,2)$ and $(3,5)$. How many solutions does it have in all?","infinitely many",["2","1","0"],True,'two different lines cannot share two points')
M("The system $3x+2y=p$, $9x+qy=6$ has infinitely many solutions. What is $p+q$?","8",["12","4","9"],8 if Q(3,2,2,9,6,6)=='infinitely many' else 0,'the factor is 3: $p=2$, $q=6$')
M("How many solutions does the system $x=4$, $y=-1$ have?","1",["0","2","infinitely many"],True,'the point $(4,-1)$')
M("$0.2x+0.5y=1$ and $2x+5y=k$ have at least one solution. What is $k$?","10",["1","5","0.1"],10 if Q(F(1,5),F(1,2),1,2,5,10)=='infinitely many' else 0,'the slopes are equal, so they must be the same line')
M("Line $\\ell$ is $3x-y=4$. Which line meets $\\ell$ in exactly one point?","$x-3y=4$",["$6x-2y=9$","$y=3x+4$","$-3x+y=-4$"],[Q(3,-1,4,*q) for q in((1,-3,4),(6,-2,9),(-3,1,4),(-3,1,-4))]==['one','none','none','infinitely many'],'only this one has another slope')
M("$2x+3y=12$ and $4x+6y=24$. If $x=3$, what is $y$?","2",["4","6","there is no such $y$"],F(6,3),'same line: $6+3y=12$')
assert Q(2,5,3,6,15,4)=='none' and Q(8,-2,9,4,-1,-1)=='none' and Q(3,-4,6,9,-12,18)=='infinitely many'
finish('exams/sat/03-03.tex',33)
