from api import *
from sympy import Matrix as Mat
def en(v):
    if isinstance(v,str): return v
    v=Q(v)
    return str(v) if v.denominator==1 else ('-' if v<0 else '')+r'\frac{%d}{%d}'%(abs(v.numerator),v.denominator)
def fill(A):
    big=any('frac' in en(v) for r in A for v in r)
    return (r'\\[4pt]' if big else r'\\').join('&'.join(en(v) for v in r) for r in A)
wrap=lambda s: r'\vcenter{\vskip3pt\hbox{\renewcommand{\arraystretch}{'+('1.35' if 'blk' in s else '1')+r'}$'+s+r'$}\vskip3pt}'
def mx(A): return wrap(r'\begin{bmatrix}'+fill(A)+r'\end{bmatrix}')
def dt(A): return wrap(r'\begin{vmatrix}'+fill(A)+r'\end{vmatrix}')
def au(A): return wrap(r'\left[\begin{array}{'+'c'*(len(A[0])-1)+'|c}'+fill(A)+r'\end{array}\right]')
def m(A): return '$'+mx(A)+'$'
def d(A): return '$'+dt(A)+'$'
B=r'\blk'
def rat(A): return Mat([[Rational(Q(v).numerator,Q(v).denominator) for v in r] for r in A])
def eq(X,Y): return rat(Y)==X
def det(A): return rat(A).det()
def sol(eqs,*v): return solve(eqs,v,dict=True)

T('11-089',split=3)
R(r'Rows first, then columns. $a_{ij}$ is in row $i$, column $j$. To add or subtract, the dimensions must be the same. Work position by position.')
F(r'Subtract: \; $'+mx([[6,2],[-1,4]])+'-'+mx([[9,-3],[5,4]])+'$', [
 (r'2\times\blk', r'Dimensions of both matrices. They are the same, so we can subtract.'),
 (mx([['6-9',r'2-(\blk)'],[r'-1-\blk','4-4']]), r'Subtract entries in the same position.'),
 (mx([['-3',B],[B,'0']]), r'Two negatives: $2-(-3)=2+3$')], ['2','$-3$','5','5','$-6$'])
A=[[5,0,-2,7],[1,3,8,4]]
P(r'Give the dimensions of $A='+mx(A)+r'$. Then find $a_{13}$ and $a_{22}$.', r'$2\times 4$; $a_{13}=-2$, $a_{22}=3$', rat(A).shape==(2,4) and A[0][2]==-2 and A[1][1]==3)
P(r'How many entries does a $6\times 3$ matrix have?', '18', 6*3==18)
A,C,N=[[3,-5],[8,1]],[[2,5],[-6,4]],[[5,0],[2,5]]
P('Add: \\; $'+mx(A)+'+'+mx(C)+'$', m(N), eq(rat(A)+rat(C),N))
A,C,N=[[-1,4,0],[2,-3,6]],[[7,-4,5],[-2,8,1]],[[6,0,5],[0,5,7]]
P('Add: \\; $'+mx(A)+'+'+mx(C)+'$', m(N), eq(rat(A)+rat(C),N))
P('Can we add these? Why? \\; $'+mx([[1,2,3]])+'+'+mx([[4],[5],[6]])+'$', r'No. $1\times 3$ and $3\times 1$ are different.', rat([[1,2,3]]).shape!=rat([[4],[5],[6]]).shape)
A,C,N=[[8,3],[2,9]],[[5,1],[7,9]],[[3,2],[-5,0]]
P('Subtract: \\; $'+mx(A)+'-'+mx(C)+'$', m(N), eq(rat(A)-rat(C),N))
A,C,N=[[2,-6],[0,-1]],[[-4,3],[-8,5]],[[6,-9],[8,-6]]
P('Subtract: \\; $'+mx(A)+'-'+mx(C)+'$', m(N), eq(rat(A)-rat(C),N))
P('Find $x$ and $y$: \\; $'+mx([['x+3','2'],['5','3y']])+'='+mx([[10,2],[5,-12]])+'$', '$x=7$, $y=-4$', 7+3==10 and 3*-4==-12)
P('Find $x$ and $y$: \\; $'+mx([['x+y','1'],['0','x-y']])+'='+mx([[9,1],[0,5]])+'$', '$x=7$, $y=2$', (7+2,7-2)==(9,5))
C,E,N=[[3,-2],[1,6]],[[4,5],[-1,0]],[[7,3],[0,6]]
P('Find $X$: \\; $X-'+mx(C)+'='+mx(E)+'$', '$X='+mx(N)+'$', eq(rat(E)+rat(C),N))
A,C,Wr,N=[[4,-1],[2,6]],[[1,-5],[2,3]],[[3,-6],[0,3]],[[3,4],[0,3]]
M('A student writes $'+mx(A)+'-'+mx(C)+'='+mx(Wr)+'$. What went wrong? Write the correct answer.', r'$-1-(-5)=-1+5=4$, not $-6$. The answer is '+m(N), eq(rat(A)-rat(C),N))
A,C,N=[[120,85],[90,60]],[[45,30],[52,60]],[[75,55],[38,0]]
W('The rows are two clinics. The columns are boxes of masks and boxes of gloves. Subtract the boxes used from the boxes at the start: \\; $'+mx(A)+'-'+mx(C)+r'$. \; Which clinic has none left of one item?', m(N)+'; Clinic 2 has no gloves.', eq(rat(A)-rat(C),N))
A,N=[[100,120,90],[30,0,200]],[[120,140,110],[50,20,220]]
W('A gray picture is a matrix. Each entry is how bright one dot is (0 is black, 255 is white). Make each dot of $'+mx(A)+'$ brighter by 20. What matrix do you add? Write the new picture.', 'Add a $2\\times 3$ matrix with 20 in every entry: '+m(N), eq(rat(A)+rat([[20]*3]*2),N) and max(map(max,N))<=255)
X(r'How many entries does a $3\times 7$ matrix have?','21',3*7==21)
X(r'Can a $3\times 1$ matrix be added to a $1\times 3$ matrix?','No, the dimensions are different.',(3,1)!=(1,3))
X(r'Add: $\begin{bmatrix}2&5\end{bmatrix}+\begin{bmatrix}1&-9\end{bmatrix}$',r'$\begin{bmatrix}3&-4\end{bmatrix}$',(2+1,5-9)==(3,-4))

T('11-090',split=3)
R(r'$kA$: multiply \emph{every} entry by $k$. Multiply first, then add or subtract. To find $X$, use SADMEP: undo adding or subtracting first.')
F('Solve for $X$: \\; $2X+'+mx([[3,-1],[0,4]])+'='+mx([[11,5],[-6,10]])+'$', [
 ('2X='+mx([[11,5],[-6,10]])+'-'+mx([[3,-1],[0,4]]), r'Undo the addition first.'),
 ('2X='+mx([[8,B],[-6,B]]), r'Subtract. $5-(-1)=5+1$'),
 ('X='+mx([[4,B],[B,B]]), r'Divide every entry by 2.')], ['6','6','3','$-3$','3'])
A,N=[[2,-3],[0,1]],[[10,-15],[0,5]]
P('Multiply: \\; $5'+mx(A)+'$', m(N), eq(5*rat(A),N))
A,N=[[1,-2],[5,0]],[[-4,8],[-20,0]]
P('Multiply: \\; $-4'+mx(A)+'$', m(N), eq(-4*rat(A),N))
A,N=[[9,-6],[12,3]],[[3,-2],[4,1]]
P(r'Multiply: \; $\dfrac13'+mx(A)+'$', m(N), eq(rat(A)/3,N))
A,C,N=[[4,1],[0,-3]],[[1,-5],[6,2]],[[9,-3],[6,-4]]
P('Simplify: \\; $2'+mx(A)+'+'+mx(C)+'$', m(N), eq(2*rat(A)+rat(C),N))
A,C,N=[[1,-2],[4,0]],[[2,1],[-1,5]],[[-1,-8],[14,-10]]
P('Simplify: \\; $3'+mx(A)+'-2'+mx(C)+'$', m(N), eq(3*rat(A)-2*rat(C),N))
A,C=[[3,-1],[0,2]],[[-2,4],[1,5]]
P('$A='+mx(A)+'$, \\; $B='+mx(C)+'$. \\; Find $2A+B$.', m([[4,2],[1,9]]), eq(2*rat(A)+rat(C),[[4,2],[1,9]]))
P('$A='+mx(A)+'$, \\; $B='+mx(C)+'$. \\; Find $A-2B$.', m([[7,-9],[-2,-8]]), eq(rat(A)-2*rat(C),[[7,-9],[-2,-8]]))
P('Name the property: \\; $(A+B)+C=A+(B+C)$', 'associative property of addition', (rat(A)+rat(C))+rat([[1,2],[3,4]])==rat(A)+(rat(C)+rat([[1,2],[3,4]])))
A,N=[[12,-18],[0,30]],[[2,-3],[0,5]]
P('Solve for $X$: \\; $6X='+mx(A)+'$', '$X='+mx(N)+'$', eq(rat(A)/6,N))
C,E,N=[[1,6],[-3,0]],[[7,-2],[11,8]],[[2,1],[2,2]]
P('Solve for $X$: \\; $4X-'+mx(C)+'='+mx(E)+'$', '$X='+mx(N)+'$', eq((rat(E)+rat(C))/4,N))
A,Wr,N=[[2,-1],[0,4]],[[-6,-3],[0,-12]],[[-6,3],[0,-12]]
M('A student writes $-3'+mx(A)+'='+mx(Wr)+'$. What went wrong? Write the correct answer.', r'$-3\cdot(-1)=+3$, not $-3$. The answer is '+m(N), eq(-3*rat(A),N))
A,N=[[50,80],[120,35]],[[40,64],[96,28]]
W('A store has a 20\\% sale. Four old prices, in dollars, are $'+mx(A)+'$. What number multiplies the matrix? Find the new prices.', '0.80; '+m(N)+' dollars', eq(rat(A)*Rational(80,100),N))
A,N=[[1,4,2],[0,1,3]],[[3,12,6],[0,3,9]]
W('On a computer screen, a triangle is $'+mx(A)+'$. Each column is one corner: $x$ on top, $y$ below. Make the triangle 3 times as wide and 3 times as tall. Write the new matrix.', m(N), eq(3*rat(A),N))
X(r'Find $4\begin{bmatrix}2&-5\end{bmatrix}$.',r'$\begin{bmatrix}8&-20\end{bmatrix}$',(4*2,4*-5)==(8,-20))
X(r'Every price goes up 5\%. What number multiplies the price matrix?','1.05',near(1+5/100,1.05))
X(r'Solve for $X$: $2X=\begin{bmatrix}6&-8\end{bmatrix}$',r'$X=\begin{bmatrix}3&-4\end{bmatrix}$',(2*3,2*-4)==(6,-8))

T('11-091',split=3)
R(r'Row times column: multiply matching entries, then add. $(m\times\mathbf n)(\mathbf n\times p)$ gives an $m\times p$ matrix. Keep the order you are given.')
F('Multiply: \\; $'+mx([[3,1],[2,5]])+mx([[4,0],[-1,2]])+'$', [
 (r'3\cdot 4+1\cdot(\blk)=11', r'Row 1, column 1.'),
 (r'3\cdot 0+1\cdot 2=\blk', r'Row 1, column 2.'),
 (r'2\cdot 4+5\cdot(-1)=\blk', r'Row 2, column 1.'),
 (mx([[11,B],[B,B]]), r'Row 2, column 2 is $2\cdot 0+5\cdot 2$. Put each answer in its place.')], ['$-1$','2','3','2','3','10'])
P(r'Give the dimensions: a $2\times 5$ matrix times a $5\times 3$ matrix.', r'$2\times 3$', (sp.zeros(2,5)*sp.zeros(5,3)).shape==(2,3))
P(r'Is a $4\times 2$ matrix times a $4\times 2$ matrix defined? Why?', r'No. The inside numbers are 2 and 4: $2\neq 4$.', 2!=4)
def PM(A,C,N,pre='Multiply: \\; '): P(pre+'$'+mx(A)+mx(C)+'$', m(N), eq(rat(A)*rat(C),N))
PM([[2,6]],[[3],[1]],[[12]])
PM([[3,-2,1]],[[2],[4],[5]],[[3]])
PM([[1,4],[0,3]],[[2],[-1]],[[-2],[-3]])
PM([[2,1],[3,0]],[[1,5],[4,2]],[[6,12],[3,15]])
PM([[4,-2],[1,3]],[[0,2],[3,-1]],[[-6,10],[9,-1]])
PM([[2,0,1],[1,-1,3]],[[1,4],[2,0],[3,1]],[[5,9],[8,7]])
P('$A='+mx([[0,2],[1,3]])+'$. Find $A^2$.', m([[2,6],[3,11]]), eq(rat([[0,2],[1,3]])**2,[[2,6],[3,11]]))
A,C=[[1,0],[2,1]],[[3,1],[0,2]]
P('$A='+mx(A)+'$, \\; $B='+mx(C)+'$. \\; Find $AB$ and $BA$.', '$AB='+mx([[3,1],[6,4]])+'$, $BA='+mx([[5,1],[4,2]])+'$', eq(rat(A)*rat(C),[[3,1],[6,4]]) and eq(rat(C)*rat(A),[[5,1],[4,2]]))
A,C,N=[[5,2],[0,1]],[[1,3],[4,2]],[[13,19],[4,2]]
M('A student writes $'+mx(A)+mx(C)+'='+mx([[5,6],[0,2]])+'$. What went wrong? Write the correct answer.', 'The student multiplied position by position. Multiply rows by columns: '+m(N), eq(rat(A)*rat(C),N))
A,C,N=[[6,10],[3,20]],[[15],[4]],[[130],[125]]
W('A shop sells lamps for \\$15 and batteries for \\$4. On day 1 it sells 6 lamps and 10 batteries. On day 2 it sells 3 lamps and 20 batteries. Find the money for each day: \\; $'+mx(A)+mx(C)+'$', m(N)+': \\$130 on day 1, \\$125 on day 2', eq(rat(A)*rat(C),N))
W('A basketball team makes 12 one-point shots, 20 two-point shots and 7 three-point shots. Write the total as a row times a column. Then find it.', '$'+mx([[12,20,7]])+mx([[1],[2],[3]])+'='+mx([[73]])+'$: 73 points', 12+20*2+7*3==73)
X(r'Multiply: $\begin{bmatrix}1&7\end{bmatrix}\begin{bmatrix}3\\2\end{bmatrix}$',r'$\begin{bmatrix}17\end{bmatrix}$',1*3+7*2==17)
X(r'Give the dimensions: a $3\times 4$ matrix times a $4\times 6$ matrix.',r'$3\times 6$',(sp.zeros(3,4)*sp.zeros(4,6)).shape==(3,6))
X(r'Is a $2\times 3$ matrix times a $2\times 2$ matrix defined?',r'No, $3\neq 2$.',3!=2)

T('11-092',split=3)
R('$'+dt([['a','b'],['c','d']])+r'=ad-bc$. \; For $3\times 3$, use the top row with signs $+\;-\;+$. \; Determinant 0: no inverse, and the system does not have exactly one solution.')
A=[[2,1,3],[0,4,1],[5,2,0]]
F('Find '+d(A)+'.', [
 ('2'+dt([[4,1],[2,0]])+'-1'+dt([[0,1],[5,0]])+'+3'+dt([[0,4],[5,2]]), r'Top row: 2, 1, 3. Cross out the row and the column of each one.'),
 (r'2(0-\blk)-1(0-\blk)+3(0-\blk)', r'Each $2\times 2$: $ad-bc$.'),
 (r'-4+5-\blk', r'Multiply.'),
 (r'\blk', r'Add from left to right.')], ['2','5','20','60','$-59$'])
assert det(A)==-59==-4+5-60
for A,v in (([[5,3],[2,4]],14),([[6,-1],[4,2]],16),([[-3,2],[7,-5]],1),([[8,4],[6,3]],0),([[1,2,0],[3,1,4],[2,5,1]],-9),([[2,-1,3],[0,1,5],[4,0,2]],-28),([[4,6,-3],[0,2,9],[0,0,5]],40)):
    P('Find '+d(A)+'.', f'${v}$', det(A)==v)
P('Does '+m([[10,4],[5,2]])+' have an inverse? Why?', 'No, the determinant is 0.', det([[10,4],[5,2]])==0)
P('Does the system $5x+2y=3$, $3x+y=8$ have exactly one solution? Why?', 'Yes, the determinant is $-1$, not 0.', det([[5,2],[3,1]])==-1)
P('Find every $k$ for which '+m([['k','5'],['5','k']])+' has no inverse.', '$k=5$ or $k=-5$', solve(x*x-5*5)==[-5,5])
M('A student writes '+'$'+dt([[2,-3],[4,1]])+'=2-12=-10$. What went wrong? Write the correct answer.', r'The student lost the sign of $-3$. $2\cdot 1-(-3)\cdot 4=2+12=14$', det([[2,-3],[4,1]])==14)
W('A field is a triangle. Its corners are $(0,0)$, $(80,20)$ and $(30,60)$, in meters. Its area is half of '+d([[80,20],[30,60]])+'. Find the area.', '2,100 square meters', det([[80,20],[30,60]])/2==2100)
W('Seki Takakazu of Japan wrote about determinants in 1683. Find this one: \\; '+d([[2,0,5],[1,3,1],[0,4,2]]), '24', det([[2,0,5],[1,3,1],[0,4,2]])==24)
X(r'Find $\begin{vmatrix}7&2\\3&1\end{vmatrix}$.','1',7*1-2*3==1)
X(r'Find $\begin{vmatrix}3&-2\\5&4\end{vmatrix}$.','22',3*4+2*5==22)
X(r'Solve for $k$: $\begin{vmatrix}k&4\\3&6\end{vmatrix}=0$','$k=2$',solve(6*x-12)==[2])

T('11-093',split=3)
R('If $A='+mx([['a','b'],['c','d']])+r'$ and $ad-bc\neq 0$, then $A^{-1}=\dfrac{1}{ad-bc}'+mx([['d','-b'],['-c','a']])+r'$. Swap $a$ and $d$. Change the signs of $b$ and $c$. Divide by the determinant.')
A=[[3,4],[1,2]]
F('Find the inverse of $A='+mx(A)+'$.', [
 (r'\det A=3\cdot 2-4\cdot 1=\blk', r'Step 1: the determinant.'),
 (mx([[2,B],[B,3]]), r'Step 2: swap 3 and 2. Change the signs of 4 and 1.'),
 ('A^{-1}='+mx([[1,-2],[B,B]]), r'Step 3: divide every entry by the determinant.')], ['2','$-4$','$-1$',r'$-\frac12$',r'$\frac32$'])
assert eq(rat(A).inv(),[[1,-2],[Q(-1,2),Q(3,2)]])
H=Q(1,2)
for i,(A,N) in enumerate((([[5,2],[2,1]],[[1,-2],[-2,5]]),([[3,7],[2,5]],[[5,-7],[-2,3]]),([[1,0],[-6,1]],[[1,0],[6,1]]),([[4,0],[0,5]],[[Q(1,4),0],[0,Q(1,5)]]),([[2,3],[2,4]],[[2,-3*H],[-1,1]]),([[1,5],[1,3]],[[-3*H,5*H],[H,-H]]),([[6,2],[4,3]],[[Q(3,10),Q(-1,5)],[Q(-2,5),Q(3,5)]]))):
    P('Find the inverse: \\; '+m(A), m(N), eq(rat(A).inv(),N))
P('Find the inverse, if it exists: \\; '+m([[8,4],[6,3]]), 'no inverse (determinant 0)', det([[8,4],[6,3]])==0)
P('Are '+m([[4,1],[7,2]])+' and '+m([[2,-1],[-7,4]])+' inverses?', 'Yes, the product is $I$.', rat([[4,1],[7,2]])*rat([[2,-1],[-7,4]])==sp.eye(2))
P('For what $k$ does '+m([['k','9'],['2','3']])+' have no inverse?', '$k=6$', solve(3*x-9*2)==[6])
A,N=[[4,1],[2,3]],[[Q(3,10),Q(-1,10)],[Q(-1,5),Q(2,5)]]
M('For $A='+mx(A)+'$, a student writes $A^{-1}='+mx([[3,-1],[-2,4]])+'$. What went wrong? Write the correct answer.', r'The student did not divide by $\det A=12-2=10$. $A^{-1}='+mx(N)+'$', eq(rat(A).inv(),N) and det(A)==10)
A=[[2,1],[5,3]]
W('A code turns letters into numbers: A is 1, B is 2, C is 3, and so on. Two letters go in a column. The code multiplies the column by $A='+mx(A)+'$ and sends '+m([[25],[67]])+'. Find $A^{-1}$. Multiply by it to get the two letters back.', '$A^{-1}='+mx([[3,-1],[-5,2]])+'$; $'+mx([[8],[9]])+'$ is HI.', eq(rat(A).inv(),[[3,-1],[-5,2]]) and eq(rat(A).inv()*rat([[25],[67]]),[[8],[9]]) and chr(64+8)+chr(64+9)=='HI')
X(r'Find the inverse: $\begin{bmatrix}1&3\\0&1\end{bmatrix}$',r'$\begin{bmatrix}1&-3\\0&1\end{bmatrix}$',eq(rat([[1,3],[0,1]]).inv(),[[1,-3],[0,1]]))
X(r'For what $k$ does $\begin{bmatrix}k&2\\6&3\end{bmatrix}$ have no inverse?','$k=4$',solve(3*x-12)==[4])
X(r'Does $\begin{bmatrix}2&6\\1&3\end{bmatrix}$ have an inverse?','No, the determinant is 0.',2*3-6*1==0)

T('11-094',split=3)
R(r'Write the system as $AX=B$. Then $X=A^{-1}B$. The inverse goes on the \textbf{left}. This needs $\det A\neq 0$.')
F(r'Solve: \; $5x+3y=7$, \; $3x+2y=4$', [
 (r'\det A=10-\blk=1', r'$5\cdot 2-3\cdot 3$'),
 ('A^{-1}='+mx([[2,B],[B,5]]), r'Swap, change signs, divide by 1.'),
 ('X='+mx([[2,-3],[-3,5]])+mx([[7],[4]])+'='+mx([['14-12'],['-21+20']]), r'$X=A^{-1}B$. Row times column.'),
 (r'x=\blk\,,\quad y=\blk', r'Read the answer. Check it in both equations.')], ['9','$-3$','$-3$','2','$-1$'])
assert eq(rat([[5,3],[3,2]]).inv()*rat([[7],[4]]),[[2],[-1]])
XY=mx([['x'],['y']])
P('Write as $AX=B$: \\newline $6x-y=4$, \\; $2x+7y=-3$', '$'+mx([[6,-1],[2,7]])+XY+'='+mx([[4],[-3]])+'$', sp.linear_eq_to_matrix([6*x-y-4,2*x+7*y+3],[x,y])==(rat([[6,-1],[2,7]]),rat([[4],[-3]])))
P('Write as $AX=B$: \\newline $y=3x-5$, \\; $x+4y=2$', '$'+mx([[3,-1],[1,4]])+XY+'='+mx([[5],[2]])+'$', sp.linear_eq_to_matrix([3*x-5-y,x+4*y-2],[x,y])==(rat([[3,-1],[1,4]]),rat([[5],[2]])))
P('$A^{-1}='+mx([[3,-1],[-5,2]])+'$, \\; $B='+mx([[4],[7]])+'$. \\; Find $X$.', '$X='+mx([[5],[-6]])+'$', eq(rat([[3,-1],[-5,2]])*rat([[4],[7]]),[[5],[-6]]))
P(r'$A^{-1}=\dfrac14'+mx([[1,1],[-2,2]])+'$, \\; $B='+mx([[6],[2]])+'$. \\; Find $X$.', '$X='+mx([[2],[-2]])+'$', eq(rat([[1,1],[-2,2]])*rat([[6],[2]])/4,[[2],[-2]]))
def SY(q,a,c,e,xy,ans): P('Solve with an inverse: '+r'\newline '+q, ans, eq(rat(c).inv()*rat(e),[[xy[0]],[xy[1]]]))
SY('$3x+y=10$, $2x+y=7$',0,[[3,1],[2,1]],[[10],[7]],(3,1),'$x=3$, $y=1$')
SY('$x+2y=1$, $3x+7y=2$',0,[[1,2],[3,7]],[[1],[2]],(3,-1),'$x=3$, $y=-1$')
SY('$4x+y=5$, $2x+3y=-5$',0,[[4,1],[2,3]],[[5],[-5]],(2,-3),'$x=2$, $y=-3$')
SY('$2x-5y=4$, $x-3y=1$',0,[[2,-5],[1,-3]],[[4],[1]],(7,2),'$x=7$, $y=2$')
SY('$2x+2y=3$, $4x-2y=0$',0,[[2,2],[4,-2]],[[3],[0]],(H,1),r'$x=\frac12$, $y=1$')
P('Can $4x-6y=1$, $2x-3y=5$ be solved with an inverse? Why?', 'No, the determinant is 0.', det([[4,-6],[2,-3]])==0)
A=[[2,1],[1,1]]
M('To solve $2x+y=4$, $x+y=1$, a student writes $X='+mx(A)+mx([[4],[1]])+'='+mx([[9],[5]])+'$. What went wrong? Write the correct answer.', 'The student used $A$, not $A^{-1}$. $X='+mx([[1,-1],[-1,2]])+mx([[4],[1]])+'='+mx([[3],[-2]])+'$: $x=3$, $y=-2$', eq(rat(A)*rat([[4],[1]]),[[9],[5]]) and eq(rat(A).inv()*rat([[4],[1]]),[[3],[-2]]))
W('3 bags of cement and 2 bags of sand cost \\$46. 1 bag of cement and 1 bag of sand cost \\$18. Use an inverse to find each price.', 'cement \\$10, sand \\$8', eq(rat([[3,2],[1,1]]).inv()*rat([[46],[18]]),[[10],[8]]))
W('A cup of rice has 4 g of protein and 45 g of carbohydrate. A cup of beans has 15 g of protein and 40 g of carbohydrate. How many cups of each give 23 g of protein and 130 g of carbohydrate?', '2 cups of rice, 1 cup of beans', eq(rat([[4,15],[45,40]]).inv()*rat([[23],[130]]),[[2],[1]]))
X('Solve with an inverse: $2x+y=8$, $x+y=5$','$x=3$, $y=2$',sol([2*x+y-8,x+y-5],x,y)==[{x:3,y:2}])
X('Write the coefficient matrix of $2x-3y=8$, $x+5y=4$.',r'$\begin{bmatrix}2&-3\\1&5\end{bmatrix}$',sp.linear_eq_to_matrix([2*x-3*y-8,x+5*y-4],[x,y])[0]==rat([[2,-3],[1,5]]))
X('Can $x+3y=1$, $2x+6y=4$ be solved with an inverse?','No, the determinant is 0.',1*6-3*2==0)

T('11-095',split=3)
R(r'$x=\frac{D_x}{D}$ and $y=\frac{D_y}{D}$. In $D_x$ the constants replace the $x$ column. In $D_y$ they replace the $y$ column. If $D=0$, there is no single solution.')
F(r'Solve: \; $3x+2y=8$, \; $x-2y=0$', [
 ('D='+dt([[3,2],[1,-2]])+r'=-6-2=\blk', r'Coefficients of $x$ and $y$.'),
 ('D_x='+dt([[B,2],[B,-2]])+'=-16', r'Constants replace the $x$ column.'),
 ('D_y='+dt([[3,8],[1,0]])+r'=\blk', r'Constants replace the $y$ column.'),
 (r'x=\blk\,,\quad y=\blk', r'Divide each one by $D$.')], ['$-8$','8','0','$-8$','2','1'])
def cr(c,e): 
    a,b,c2,d2=c[0][0],c[0][1],c[1][0],c[1][1]; return a*d2-b*c2, e[0]*d2-b*e[1], a*e[1]-e[0]*c2
assert cr([[3,2],[1,-2]],(8,0))==(-8,-16,-8)
P('For $2x+3y=7$, $x+4y=6$, find $D$, $D_x$ and $D_y$.', '$D=5$, $D_x=10$, $D_y=5$', cr([[2,3],[1,4]],(7,6))==(5,10,5))
P('Use your answers to problem 1. Find $x$ and $y$.', '$x=2$, $y=1$', sol([2*x+3*y-7,x+4*y-6],x,y)==[{x:2,y:1}])
def CS(q,c,e,xv,yv,ans):
    D,Dx,Dy=cr(c,e); P(q,ans,Q(Dx,D)==xv and Q(Dy,D)==yv)
CS("Solve with Cramer's rule: \\newline $x+y=9$, \\; $3x-y=7$",[[1,1],[3,-1]],(9,7),4,5,'$x=4$, $y=5$')
CS("Solve with Cramer's rule: \\newline $4x+3y=6$, \\; $x+2y=-1$",[[4,3],[1,2]],(6,-1),3,-2,'$x=3$, $y=-2$')
CS("Solve with Cramer's rule: \\newline $5x-3y=1$, \\; $2x+3y=13$",[[5,-3],[2,3]],(1,13),2,3,'$x=2$, $y=3$')
CS("Solve with Cramer's rule: \\newline $3x=y+8$, \\; $x+2y=5$",[[3,-1],[1,2]],(8,5),3,1,'$x=3$, $y=1$')
CS("Solve with Cramer's rule: \\newline $2x+6y=5$, \\; $4x-6y=1$",[[2,6],[4,-6]],(5,1),1,H,r'$x=1$, $y=\frac12$')
P('How many solutions? \\newline $3x-2y=5$, \\; $6x-4y=1$', 'no solution ($D=0$, $D_x=-18$)', cr([[3,-2],[6,-4]],(5,1))[:2]==(0,-18))
P('How many solutions? \\newline $x+5y=2$, \\; $4x+20y=8$', 'infinitely many ($D=D_x=D_y=0$)', cr([[1,5],[4,20]],(2,8))==(0,0,0))
c=[[1,1,1],[2,-1,1],[1,2,-1]]; e=(2,2,5)
def rep(c,e,j): return [[e[i] if k==j else c[i][k] for k in range(3)] for i in range(3)]
P('Solve: \\; $x+y+z=2$, \\; $2x-y+z=2$, \\newline $x+2y-z=5$', '$D=7$; $x=2$, $y=1$, $z=-1$', det(c)==7 and [det(rep(c,e,j))/det(c) for j in range(3)]==[2,1,-1])
M('For $2x+y=7$, $2x+3y=9$, a student finds $D=4$ and $D_x=12$. Then the student writes $x=\\frac{4}{12}=\\frac13$. What went wrong? Write the correct answer for $x$ and $y$.', r'Divide $D_x$ by $D$: $x=\frac{12}{4}=3$. $D_y=4$, so $y=\frac44=1$', cr([[2,1],[2,3]],(7,9))==(4,12,4))
W('3 cars and 2 trucks weigh 22 tons. 5 cars and 1 truck weigh 18 tons. All cars weigh the same, and all trucks weigh the same. Find each weight.', 'a car 2 tons, a truck 8 tons', Q(cr([[3,2],[5,1]],(22,18))[1],-7)==2 and Q(cr([[3,2],[5,1]],(22,18))[2],-7)==8)
W("Gabriel Cramer of Geneva published this rule in 1750. Use it to find where the lines $7x-4y=1$ and $x+y=8$ cross.", '$(3,5)$', [Q(v,cr([[7,-4],[1,1]],(1,8))[0]) for v in cr([[7,-4],[1,1]],(1,8))[1:]]==[3,5])
X('$D=6$, $D_x=18$, $D_y=-12$. Find $x$ and $y$.','$x=3$, $y=-2$',(Q(18,6),Q(-12,6))==(3,-2))
X("Solve with Cramer's rule: $x+y=6$, $x-y=2$",'$x=4$, $y=2$',sol([x+y-6,x-y-2],x,y)==[{x:4,y:2}])
X('For $4x+3y=10$, $2x+5y=12$, find $D$.','14',4*5-3*2==14)

T('11-096',split=3)
R(r'Make 0s below the main diagonal. Do each operation on the \textbf{whole} row. Then solve the bottom row first and work up.')
F(r'Solve: \; $x+3y=9$, \; $2x+5y=16$', [
 (au([[1,3,9],[2,5,16]]), r'Write the augmented matrix.'),
 (au([[1,3,9],[0,B,B]]), r'$R_2\to R_2-2R_1$'),
 (r'y=\blk', r'Row 2.'),
 (r'x+3(\blk)=9,\quad x=\blk', r'Row 1. Back-substitute.')], ['$-1$','$-2$','2','2','3'])
def op(A,i,k,j): A=[list(r) for r in A]; A[i]=[u+k*v for u,v in zip(A[i],A[j])]; return A
assert op([[1,3,9],[2,5,16]],1,-2,0)==[[1,3,9],[0,-1,-2]]
P('Write the augmented matrix: \\newline $5x-2y=7$, \\; $x-y=-4$', '$'+au([[5,-2,7],[1,-1,-4]])+'$', sp.linear_eq_to_matrix([5*x-2*y-7,x-y+4],[x,y])==(rat([[5,-2],[1,-1]]),rat([[7],[-4]])))
P('Do $R_2\\to R_2-5R_1$ on $'+au([[1,2,-1],[5,3,9]])+'$.', '$'+au([[1,2,-1],[0,-7,14]])+'$', op([[1,2,-1],[5,3,9]],1,-5,0)==[[1,2,-1],[0,-7,14]])
P(r'Do $R_1\to\frac12R_1$ on $'+au([[2,-8,6],[3,1,4]])+'$.', '$'+au([[1,-4,3],[3,1,4]])+'$', [v//2 for v in(2,-8,6)]==[1,-4,3])
P('Solve: \\; $'+au([[1,-2,7],[0,1,-3]])+'$', '$x=1$, $y=-3$', 1-2*-3==7)
def G(q,E,s,ans,v=(x,y)): P(q,ans,sol(E,*v)==[dict(zip(v,s))])
G('Solve by row operations: \\newline $x+2y=8$, \\; $3x+5y=21$',[x+2*y-8,3*x+5*y-21],(2,3),'$x=2$, $y=3$')
G('Solve by row operations: \\newline $2x+7y=3$, \\; $x+4y=1$',[2*x+7*y-3,x+4*y-1],(5,-1),'$x=5$, $y=-1$')
G('Solve by row operations: \\newline $3x+6y=3$, \\; $2x-y=12$',[3*x+6*y-3,2*x-y-12],(5,-2),'$x=5$, $y=-2$')
P('How many solutions? \\newline $x-2y=4$, \\; $3x-6y=10$', 'no solution (the last row says $0=-2$)', op([[1,-2,4],[3,-6,10]],1,-3,0)[1]==[0,0,-2])
G('Solve: \\; $x+y+z=2$, \\; $x+2y-z=-3$, \\newline $2x+y+z=3$',[x+y+z-2,x+2*y-z+3,2*x+y+z-3],(1,-1,2),'$x=1$, $y=-1$, $z=2$',(x,y,z))
A=[[1,1,1,1],[1,2,3,4],[2,3,4,5]]
P('How many solutions? \\; $x+y+z=1$, \\newline $x+2y+3z=4$, \\; $2x+3y+4z=5$', 'infinitely many (the last row becomes all 0s)', op(op(op(A,1,-1,0),2,-2,0),2,-1,1)[2]==[0]*4)
A=[[1,2,4],[3,1,7]]
M('A student does $R_2\\to R_2-3R_1$ on $'+au(A)+'$ and gets $'+au([[1,2,4],[0,-1,-5]])+'$. What went wrong? Write the correct answer.', '$1-3(2)=-5$, not $-1$. The correct matrix is $'+au([[1,2,4],[0,-5,-5]])+'$', op(A,1,-3,0)==[[1,2,4],[0,-5,-5]])
W('A clinic gets 14 boxes that weigh 40 pounds in all. A box of syringes weighs 5 pounds. A box of gloves weighs 2 pounds. Use an augmented matrix to find how many of each.', '4 boxes of syringes, 10 boxes of gloves', sol([x+y-14,5*x+2*y-40],x,y)==[{x:4,y:10}])
W('A Chinese book about 2,000 years old, \\emph{Nine Chapters}, solved this with row operations: $3x+2y+z=39$, $2x+3y+z=34$, $x+2y+3z=26$. Write the augmented matrix. Is $x=9\\frac14$, $y=4\\frac14$, $z=2\\frac34$ correct?', '$'+au([[3,2,1,39],[2,3,1,34],[1,2,3,26]])+'$; yes, it works in all three equations.', sol([3*x+2*y+z-39,2*x+3*y+z-34,x+2*y+3*z-26],x,y,z)==[{x:Rational(37,4),y:Rational(17,4),z:Rational(11,4)}])
X('Solve by row operations: $x+y=5$, $2x+3y=13$','$x=2$, $y=3$',sol([x+y-5,2*x+3*y-13],x,y)==[{x:2,y:3}])
X('The last row of a matrix is $0\\;\\;0\\;|\\;7$. How many solutions?','none ($0=7$ is false)',0*1+0*1!=7)
X('Row 1 is $1\\;\\;4\\;|\\;3$. Row 2 is $2\\;\\;9\\;|\\;5$. Do $R_2\\to R_2-2R_1$.','$0\\;\\;1\\;|\\;-1$',[2-2*1,9-2*4,5-2*3]==[0,1,-1])
