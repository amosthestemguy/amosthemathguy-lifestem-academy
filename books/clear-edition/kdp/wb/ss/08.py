from api import *
Mx=sp.Matrix
def L(m,e='pmatrix',gap=''):
    return r'\begin{%s}'%e+(r'\\'+gap).join('&'.join(str(v).replace('/2',r'/2') for v in m.row(i)) for i in range(m.rows))+r'\end{%s}'%e
def D(m): return '$'+L(m)+'$'
def B2(a,b): return r'\begin{pmatrix}'+a+r'\\[7pt]'+b+r'\end{pmatrix}'
XY=r'\begin{pmatrix}x\\y\end{pmatrix}'

T('08-01',split=3)
R(r'Order = rows $\times$ columns. Add or subtract the entries \textbf{in the same place}. The orders must be the same. To multiply by a scalar, multiply \textbf{every} entry.')
F(r'$A=\begin{pmatrix}4&-1\\2&3\end{pmatrix}$ and $B=\begin{pmatrix}1&2\\0&5\end{pmatrix}$. Find $2A-B$.', [
 (r'2A='+B2(r'8&\blk',r'4&\blk'), r'Multiply every entry of $A$ by 2.'),
 (r'2A-B='+B2(r'7&\blk',r'\blk&1'), r'Subtract the entries of $B$, place by place.')], ['$-2$','6','$-4$','4'])
A=Mx([[2,5],[-1,0],[4,7],[1,3]])
P(f'$A={L(A)}$. State the order of $A$. Which number is in row 3, column 2?', r'$4\times 2$; 7', A.shape==(4,2) and A[2,1]==7)
A,B,C=Mx([[5,-2],[1,4]]),Mx([[2,6],[-3,1]]),Mx([[7,4],[-2,5]])
P(f'Find ${L(A)}+{L(B)}$.', D(C), A+B==C)
A,B,C=Mx([[8,2],[-1,3]]),Mx([[3,5],[-4,1]]),Mx([[5,-3],[3,2]])
P(f'Find ${L(A)}-{L(B)}$.', D(C), A-B==C)
A,C=Mx([[2,-1],[0,4]]),Mx([[-6,3],[0,-12]])
P(f'Find $-3{L(A)}$.', D(C), -3*A==C)
A,C=Mx([[12,-8],[4,20]]),Mx([[3,-2],[1,5]])
P(f'Find $\\dfrac14{L(A)}$.', D(C), A/4==C)
A,B,C=Mx([[3,-2],[1,5]]),Mx([[2,0],[-4,1]]),Mx([[12,-4],[-10,13]])
P(f'$A={L(A)}$ and $B={L(B)}$. Find $2A+3B$.', D(C), 2*A+3*B==C)
A,B,C=Mx([[3,1],[-2,6]]),Mx([[7,1],[4,2]]),Mx([[4,0],[6,-4]])
P(f'Find the matrix $X$ if $X+{L(A)}={L(B)}$.', D(C), B-A==C)
P(r'Find $x$ and $y$ if $\begin{pmatrix}3x&2\\5&y-4\end{pmatrix}=\begin{pmatrix}12&2\\5&3\end{pmatrix}$.', r'$x=4$, $y=7$', solve([3*x-12,y-4-3])=={x:4,y:7})
P(r'(JAMB style) If $\begin{pmatrix}x&4\\2&3y\end{pmatrix}-\begin{pmatrix}5&4\\2&1\end{pmatrix}=\begin{pmatrix}1&0\\0&8\end{pmatrix}$, find $x+y$.\wbopts{3}{6}{9}{18}', r'C (9)', (x+y).subs(solve([x-5-1,3*y-1-8]))==9)
A,B,C=Mx([[3,-2],[4,1]]),Mx([[1,5],[-2,3]]),Mx([[3,-19],[14,-7]])
P(f'(WAEC style) $P={L(A)}$ and $Q={L(B)}$. Find $2P-3Q$.', D(C), 2*A-3*B==C)
A,B,C=Mx([[6,2],[1,4]]),Mx([[2,-3],[5,1]]),Mx([[4,5],[-4,3]])
M(f'Ngozi wrote ${L(A)}-{L(B)}={L(Mx([[4,-1],[-4,3]]))}$. One entry is wrong. Which one? Write the correct answer.', r'Row 1, column 2: $2-(-3)=2+3=5$, not $-1$. '+D(C), A-B==C)
A,B,C=Mx([[12,8,5],[9,10,4]]),Mx([[7,6,3],[11,5,6]]),Mx([[19,14,8],[20,15,10]])
W(f'Two clinics do tests for malaria, typhoid and blood sugar. The morning is ${L(A)}$ and the afternoon is ${L(B)}$, with a row for each clinic. Find the total matrix. How many typhoid tests are there altogether?', D(C)+'; 29', A+B==C and sum(C.col(1))==29)
A,C=Mx([[40,60],[80,100]]),Mx([[60,90],[120,150]])
W(f'A computer stores a small picture as the brightness of each dot: ${L(A)}$. Make every dot 1.5 times as bright. Write the new matrix.', D(C), A*Rational(3,2)==C)
A,B,C=Mx([[1,2],[3,4]]),Mx([[5,0],[-1,2]]),Mx([[6,2],[2,6]])
X(f'Find ${L(A)}+{L(B)}$.', D(C), A+B==C)
A,C=Mx([[2,-1],[0,5]]),Mx([[6,-3],[0,15]])
X(f'Find $3{L(A)}$.', D(C), 3*A==C)
X(r'State the order of $\begin{pmatrix}4&0&1\\2&6&3\end{pmatrix}$.', r'$2\times 3$', Mx([[4,0,1],[2,6,3]]).shape==(2,3))

T('08-02',split=3)
R(r'Each entry of $AB$ is a \textbf{row} of $A$ times a \textbf{column} of $B$: multiply in pairs, then add. $(m\times n)(n\times p)\to m\times p$. The two inner numbers must be equal.')
F(r'Find $\begin{pmatrix}2&1\\3&4\end{pmatrix}\begin{pmatrix}5\\2\end{pmatrix}$.', [
 (r'\text{Row 1: }2\times 5+1\times\blk=\blk', r'Row 1 with the column'),
 (r'\text{Row 2: }3\times\blk+4\times 2=\blk', r'Row 2 with the column'),
 (r'\begin{pmatrix}2&1\\3&4\end{pmatrix}\begin{pmatrix}5\\2\end{pmatrix}='+B2(r'\blk',r'\blk'), r'Write each answer in its row.')], ['2','12','5','23','12','23'])
def pr(A,B,C,pre=''): P(f'{pre}Find ${L(A)}{L(B)}$.', D(C), A*B==C)
pr(Mx([[4,2]]),Mx([3,5]),Mx([[22]]))
pr(Mx([[1,3,-2]]),Mx([4,2,5]),Mx([[0]]))
pr(Mx([[3,1],[2,5]]),Mx([2,4]),Mx([10,24]))
pr(Mx([[2,-1],[4,0]]),Mx([3,-2]),Mx([8,12]))
pr(Mx([[2,1],[0,3]]),Mx([[1,4],[5,2]]),Mx([[7,10],[15,6]]))
A,B,C,E_=Mx([[1,3],[2,0]]),Mx([[2,1],[1,4]]),Mx([[5,13],[4,2]]),Mx([[4,6],[9,3]])
P(f'$A={L(A)}$ and $B={L(B)}$. Find $AB$ and $BA$.', f'$AB={L(C)}$, $BA={L(E_)}$', A*B==C and B*A==E_)
A=Mx([[3,1],[0,2]]); o=[Mx([[9,1],[0,4]]),Mx([[9,5],[0,4]]),Mx([[6,2],[0,4]]),Mx([[9,3],[0,4]])]
P(f'(JAMB style) If $N={L(A)}$, find $N^2$.'+r'\par\vspace{3pt}\mbox{\textsf{A}~~%s}\quad\mbox{\textsf{B}~~%s}\par\vspace{3pt}\mbox{\textsf{C}~~%s}\quad\mbox{\textsf{D}~~%s}'%tuple(map(D,o)), 'B '+D(o[1]), A*A==o[1])
P(r'$A$ is a $4\times 2$ matrix and $B$ is a $2\times 3$ matrix. State the order of $AB$. Does $BA$ exist?', r'$4\times 3$; no ($3\neq 4$)', (sp.zeros(4,2)*sp.zeros(2,3)).shape==(4,3) and 3!=4)
pr(Mx([[2,0,1],[1,3,0]]),Mx([[1,2],[4,0],[3,5]]),Mx([[5,9],[13,2]]))
A,B,C=Mx([[2,1],[-1,3]]),Mx([[4,0],[2,1]]),Mx([[6,-1],[4,-3]])
P(f'(WAEC style) $P={L(A)}$ and $Q={L(B)}$. Find $PQ-2P$.', D(C), A*B-2*A==C)
A,B,C=Mx([[1,2],[3,4]]),Mx([[5,6],[7,8]]),Mx([[19,22],[43,50]])
M(f'Obi wrote ${L(A)}{L(B)}={L(Mx([[5,12],[21,32]]))}$. What went wrong? Write the correct answer.', r'Obi multiplied entries in the same place. Multiply rows by columns: '+D(C), A*B==C)
A,B,C=Mx([[40,15],[25,30]]),Mx([9000,12000]),Mx([540000,585000])
W(r'A bag of cement costs \naira 9,000 and a steel rod costs \naira 12,000. Site 1 needs 40 bags and 15 rods. Site 2 needs 25 bags and 30 rods. Multiply a $2\times 2$ matrix by a $2\times 1$ matrix to find the cost for each site.', r'Site 1: \naira 540,000; Site 2: \naira 585,000', A*B==C)
A,B,C=Mx([[2,1],[1,1]]),Mx([8,9]),Mx([25,17])
W(f'In 1929 Lester Hill showed how to hide a message with matrices. Let A = 1, B = 2, and so on. The word HI is ${L(B)}$. Find the hidden message ${L(A)}{L(B)}$.', D(C), A*B==C)
X(r'Find $\begin{pmatrix}2&5\end{pmatrix}\begin{pmatrix}3\\1\end{pmatrix}$.', r'$\begin{pmatrix}11\end{pmatrix}$', Mx([[2,5]])*Mx([3,1])==Mx([[11]]))
X(r'Find $\begin{pmatrix}1&2\\0&1\end{pmatrix}\begin{pmatrix}3\\4\end{pmatrix}$.', r'$\begin{pmatrix}11\\4\end{pmatrix}$', Mx([[1,2],[0,1]])*Mx([3,4])==Mx([11,4]))
X(r'$A$ is $3\times 2$ and $B$ is $2\times 5$. State the order of $AB$.', r'$3\times 5$', (sp.zeros(3,2)*sp.zeros(2,5)).shape==(3,5))

T('08-03',split=3)
R(r'For $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$, $|A|=ad-bc$ and $A^{-1}=\dfrac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$. Swap $a$ and $d$. Change the signs of $b$ and $c$. Divide by the determinant. If $|A|=0$, $A$ is singular: no inverse.')
F(r'Find the inverse of $A=\begin{pmatrix}6&5\\2&3\end{pmatrix}$.', [
 (r'|A|=6\times 3-5\times\blk=\blk', r'Find the determinant first.'),
 (B2(r'\blk&-5',r'\blk&6'), r'Swap 6 and 3. Change the signs of 5 and 2.'),
 (r'A^{-1}=\dfrac18\begin{pmatrix}3&-5\\-2&6\end{pmatrix}', r'Divide by the determinant.')], ['2','8','3','$-2$'])
A=Mx([[7,2],[4,3]]); P(f'Find the determinant of ${L(A)}$.', '13', A.det()==13)
A=Mx([[-4,3],[5,2]]); P(f'Find ${L(A,"vmatrix")}$.', '$-23$', A.det()==-23)
A=Mx([[x,6],[2,5]]); P(f'Find $x$ if ${L(A,"vmatrix")}=13$.', '$x=5$', solve(A.det()-13)==[5])
A=Mx([[x,8],[3,4]]); P(r'(JAMB style) Find $k$ if $\begin{pmatrix}k&8\\3&4\end{pmatrix}$ is singular.\wbopts{1.5}{4}{6}{12}', r'C (6)', solve(A.det())==[6])
def inv(A,C,s): P(f'Find the inverse of ${L(A)}$.', s, A.inv()==C)
inv(Mx([[4,5],[3,4]]),Mx([[4,-5],[-3,4]]),r'$\begin{pmatrix}4&-5\\-3&4\end{pmatrix}$')
inv(Mx([[2,5],[1,4]]),Mx([[4,-5],[-1,2]])/3,r'$\frac13\begin{pmatrix}4&-5\\-1&2\end{pmatrix}$')
inv(Mx([[3,-1],[4,2]]),Mx([[2,1],[-4,3]])/10,r'$\frac1{10}\begin{pmatrix}2&1\\-4&3\end{pmatrix}$')
inv(Mx([[3,4],[2,2]]),Mx([[2,-4],[-2,3]])/-2,r'$-\frac12\begin{pmatrix}2&-4\\-2&3\end{pmatrix}=\begin{pmatrix}-1&2\\1&-\frac32\end{pmatrix}$')
A,C=Mx([[3,7],[2,5]]),Mx([[5,-7],[-2,3]])
P(f'$A={L(A)}$. Find $A^{{-1}}$. Then work out $AA^{{-1}}$ to check.', f'$A^{{-1}}={L(C)}$; $AA^{{-1}}={L(sp.eye(2))}$', A*C==sp.eye(2))
A=Mx([[x,4],[3,x+1]]); P(r'(WAEC style) Find the values of $x$ if $\begin{vmatrix}x&4\\3&x+1\end{vmatrix}=8$.', r'$x=4$ or $x=-5$', set(solve(A.det()-8))=={4,-5})
A,C=Mx([[5,2],[3,4]]),Mx([[4,-2],[-3,5]])
M(f'Dayo wrote: the inverse of ${L(A)}$ is $\\dfrac{{1}}{{14}}{L(Mx([[5,-2],[-3,4]]))}$. What went wrong? Write the correct inverse.', r'Dayo did not swap 5 and 4. $\frac1{14}'+L(C)+'$', A.inv()==C/14)
W(r'A plot of land is a parallelogram. In meters, its sides are the vectors $\begin{pmatrix}60\\10\end{pmatrix}$ and $\begin{pmatrix}20\\50\end{pmatrix}$. Its area is the determinant of $\begin{pmatrix}60&20\\10&50\end{pmatrix}$. Find the area.', r'2,800 m$^2$', Mx([[60,20],[10,50]]).det()==2800)
A,C=Mx([[3,2],[1,1]]),Mx([51,22])
W(f'A word of two letters was changed to numbers (A = 1, B = 2, and so on) and multiplied by $K={L(A)}$. The result is ${L(C)}$. Multiply the result by $K^{{-1}}$ to find the word.', r'$'+L(Mx([[1,-2],[-1,3]]))+L(C)+'='+L(Mx([7,15]))+'$: GO', A.inv()==Mx([[1,-2],[-1,3]]) and A.inv()*C==Mx([7,15]) and ord('G')-64==7 and ord('O')-64==15)
X(r'Find the determinant of $\begin{pmatrix}8&3\\5&2\end{pmatrix}$.', r'1', Mx([[8,3],[5,2]]).det()==1)
X(r'Find $x$ if $\begin{pmatrix}x&6\\1&2\end{pmatrix}$ is singular.', r'$x=3$', solve(2*x-6)==[3])
X(r'Find the inverse of $\begin{pmatrix}1&1\\2&3\end{pmatrix}$.', r'$\begin{pmatrix}3&-1\\-2&1\end{pmatrix}$', Mx([[1,1],[2,3]]).inv()==Mx([[3,-1],[-2,1]]))

T('08-04',split=3)
R(r'Write $AX=B$. Find $A^{-1}$. Then $X=A^{-1}B$, with the inverse on the \textbf{left} of $B$. If $|A|=0$ there is no single solution. Use matrices for every problem here.')
F(r'Solve $3x+2y=13$ and $x+y=5$.', [
 (r'|A|=3\times 1-2\times 1=\blk', r'$A=\begin{pmatrix}3&2\\1&1\end{pmatrix}$'),
 (r'A^{-1}='+B2(r'1&\blk',r'\blk&3'), r'Swap, change signs, divide by 1.'),
 (r'\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}1&-2\\-1&3\end{pmatrix}\begin{pmatrix}13\\5\end{pmatrix}', r'$X=A^{-1}B$'),
 (r'x=\blk,\quad y=\blk', r'$13-10$ and $-13+15$')], ['1','$-2$','$-1$','3','2'])
P(r'Write $5x-2y=4$ and $x+3y=11$ as a matrix equation.', r'$\begin{pmatrix}5&-2\\1&3\end{pmatrix}'+XY+r'=\begin{pmatrix}4\\11\end{pmatrix}$', sp.linear_eq_to_matrix([5*x-2*y-4,x+3*y-11],x,y)==(Mx([[5,-2],[1,3]]),Mx([4,11])))
P(r'Write $3y=8-x$ and $2x=y+5$ as a matrix equation.', r'$\begin{pmatrix}1&3\\2&-1\end{pmatrix}'+XY+r'=\begin{pmatrix}8\\5\end{pmatrix}$', sp.linear_eq_to_matrix([3*y-(8-x),2*x-(y+5)],x,y)==(Mx([[1,3],[2,-1]]),Mx([8,5])))
P(r'Solve $4x+y=14$ and $7x+2y=25$.', r'$x=3$, $y=2$', solve([4*x+y-14,7*x+2*y-25])=={x:3,y:2})
P(r'Solve $2x+5y=1$ and $x+3y=0$.', r'$x=3$, $y=-1$', solve([2*x+5*y-1,x+3*y])=={x:3,y:-1})
P(r'Solve $5x+2y=16$ and $3x+4y=18$.', r'$x=2$, $y=3$', solve([5*x+2*y-16,3*x+4*y-18])=={x:2,y:3})
P(r'Solve $3x-2y=14$ and $x+3y=1$.', r'$x=4$, $y=-1$', solve([3*x-2*y-14,x+3*y-1])=={x:4,y:-1})
P(r'Solve $4x=3y+6$ and $2x+y=8$.', r'$x=3$, $y=2$', solve([4*x-3*y-6,2*x+y-8])=={x:3,y:2})
P(r'(JAMB style) If $\begin{pmatrix}3&1\\2&-1\end{pmatrix}\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}9\\1\end{pmatrix}$, find $xy$.\wbopts{1}{5}{6}{10}', r'C (6)', (x*y).subs(solve([3*x+y-9,2*x-y-1]))==6)
P(r'Show that $2x+6y=7$ and $x+3y=4$ have no solution.', r'$|A|=6-6=0$, and 2 times equation 2 is $2x+6y=8$, not 7.', Mx([[2,6],[1,3]]).det()==0 and solve([2*x+6*y-7,x+3*y-4])==[])
P(r'(WAEC style) 3 rulers and 4 pencils cost \naira 1,250. 5 rulers and 2 pencils cost \naira 1,150. Find the cost of each.', r'Ruler \naira 150, pencil \naira 200', solve([3*x+4*y-1250,5*x+2*y-1150])=={x:150,y:200})
M(r'Halima solved $2x+y=7$ and $x+3y=11$. Halima wrote: $|A|=2\times 3+1\times 1=7$. What went wrong? Solve the equations correctly.', r'The determinant is $ad$ \emph{minus} $bc$: $6-1=5$. $x=2$, $y=3$', Mx([[2,1],[1,3]]).det()==5 and solve([2*x+y-7,x+3*y-11])=={x:2,y:3})
W(r'The currents $a$ and $b$ in a circuit, in amperes, fit $6a+2b=20$ and $2a+8b=14$. Find the two currents.', r'$a=3$ amperes, $b=1$ ampere', solve([6*a_+2*b_-20,2*a_+8*b_-14])=={a_:3,b_:1})
W(r'A cup of beans has 15 g of protein and 40 g of carbohydrate. A cup of rice has 4 g of protein and 45 g of carbohydrate. A meal of beans and rice has 23 g of protein and 130 g of carbohydrate. How many cups of each are in it?', r'1 cup of beans, 2 cups of rice', solve([15*x+4*y-23,40*x+45*y-130])=={x:1,y:2})
X(r'Use matrices to solve $x+y=9$ and $x-y=3$.', r'$x=6$, $y=3$', solve([x+y-9,x-y-3])=={x:6,y:3})
X(r'Use matrices to solve $2x+y=4$ and $5x+3y=11$.', r'$x=1$, $y=2$', solve([2*x+y-4,5*x+3*y-11])=={x:1,y:2})
X(r'$3x+ky=5$, $6x+8y=1$ have no solution. Find $k$.', r'$k=4$', solve(3*8-6*x)==[4])
