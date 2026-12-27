from api import *
rt=lambda e,v=x: set(solve(e,v))
sq=sp.sqrt
same=lambda u,v: expand(u-v)==0
f=lambda e,k: e.subs(x,k)
QS=[Q(k,4) for k in range(-60,61)]
def G(x0,x1,y0,y1,body,sx=.5,sy=.5,xs=1,ys=1,xl='$x$',yl='$y$',gx=1,gy=1):
    s=r'\par\smallskip\centering\begin{tikzpicture}[x=%scm,y=%scm,font=\scriptsize,>=Stealth]'%(sx,sy)
    s+=r'\draw[black!25,thin,xstep=%s,ystep=%s] (%s,%s) grid (%s,%s);'%(gx,gy,x0,y0,x1,y1)
    s+=r'\draw[semithick,->] (%s,0)--([xshift=8pt]%s,0) node[right,inner sep=1pt]{%s};\draw[semithick,->] (0,%s)--([yshift=8pt]0,%s) node[above,inner sep=1pt]{%s};'%(x0,x1,xl,y0,y1,yl)
    for i in range(x0,x1+1):
        if i and i%xs==0: s+=r'\node[below,inner sep=2pt,font=\tiny] at (%d,0){$%d$};'%(i,i)
    for i in range(y0,y1+1):
        if i and i%ys==0: s+=r'\node[left,inner sep=2pt,font=\tiny] at (0,%d){$%d$};'%(i,i)
    return s+body+r'\end{tikzpicture}'
def curve(e,a,b,st='very thick',n=40): 
    return r'\draw[%s] plot[smooth] coordinates {%s};'%(st,' '.join('(%.3f,%.3f)'%(a+(b-a)*i/n,float(f(e,a+(b-a)*i/n))) for i in range(n+1)))
def table(a,b=None): return r'\par\smallskip{\centering\small\renewcommand{\arraystretch}{1.25}\begin{tabular}{|c|'+'c|'*len(a)+r'}\hline $x$&'+'&'.join('$%s$'%k for k in a)+r'\\\hline $y$&'+'&'.join(('$%s$'%k if k!='' else r'\phantom{$-3$}') for k in (b or ['']*len(a)))+r'\\\hline\end{tabular}\par}'

T('05-01',split=3)
R(r'To find $f(3)$, put 3 for every $x$. \; $g(f(x))$: do $f$ first, then $g$. \; \textbf{Domain:} the inputs. \textbf{Range:} the outputs. A function gives one output for each input.')
F(r'$f(x)=ax+b$, $f(2)=11$ and $f(5)=20$. Find $a$ and $b$.', [
 (r'2a+b=\blk', r'Put $x=2$.'),
 (r'5a+b=\blk', r'Put $x=5$.'),
 (r'3a=9,\quad a=\blk', r'Subtract the first equation from the second.'),
 (r'2(3)+b=11,\quad b=\blk', r'Put $a$ in the first equation.')], ['11','20','3','5'])
assert solve([2*a_+b_-11,5*a_+b_-20],[a_,b_])=={a_:3,b_:5}
P(r'$f(x)=6x-11$. Find $f(4)$ and $f(-2)$.', r'13; $-23$', (6*4-11,6*-2-11)==(13,-23))
P(r'$f(x)=2x^2-3x+1$. Find $f(-3)$.', r'28', f(2*x**2-3*x+1,-3)==28)
P(r'$f(x)=9-2x$. Find $x$ if $f(x)=21$.', r'$x=-6$', solve(9-2*x-21)==[-6])
P(r'$f(x)=x^2-6x$. Find $x$ if $f(x)=16$.', r'$x=8$ or $x=-2$', rt(x**2-6*x-16)=={8,-2})
P(r'The domain of $f(x)=x^2+2$ is $\{-2,-1,0,1,2\}$. Find the range.', r'$\{2,3,6\}$', {k*k+2 for k in range(-2,3)}=={2,3,6})
P(r'Which one is a function of $x$? \; A: $\{(1,4),(2,4),(3,5)\}$ \; B: $\{(1,4),(1,5),(2,6)\}$. Give a reason.', r'A. In B, the input 1 has two outputs', len({1,2,3})==3 and len({1,1,2})<3)
P(r'For which value of $x$ is $f(x)=\dfrac{7}{3x+12}$ undefined?', r'$x=-4$', solve(3*x+12)==[-4])
P(r'$f(x)=2x+3$ and $g(x)=x^2$. Find $g(f(1))$ and $f(g(1))$.', r'25; 5', ((2*1+3)**2,2*1**2+3)==(25,5))
P(r'(WAEC style) $f(x)=x-4$ and $g(x)=3x+2$. Find $g(f(x))$. Then solve $g(f(x))=8$.', r'$3x-10$; $x=6$', same(3*(x-4)+2,3*x-10) and solve(3*x-18)==[6])
P(r'(JAMB style) $f(x)=\dfrac{x+5}{x-1}$. Find $f(3)$.\wbopts{$-5$}{2}{4}{8}', r'C, 4', Q(3+5,3-1)==4)
M(r'$f(x)=x^2+1$. Zainab wrote $f(-3)=-9+1=-8$. What went wrong? Write the correct answer.', r'$(-3)^2=9$, not $-9$. $f(-3)=9+1=10$', (-3)**2+1==10)
W(r'A taxi fare is $f(d)=500+150d$ naira for $d$ km. Find $f(8)$. How far can Ibrahim go for \naira 2,600?', r'\naira 1,700; 14 km', 500+150*8==1700 and solve(500+150*x-2600)==[14])
W(r'The air is $T(h)=30-6h$ degrees Celsius at a height of $h$ km. Find $T(2.5)$. At what height is it 0 degrees?', r'15 degrees; 5 km', 30-6*Q('2.5')==15 and solve(30-6*x)==[5])
X(r'$f(x)=7-4x$. Find $f(-2)$.', r'15', 7-4*-2==15)
X(r'$f(x)=5x+3$. Find $x$ if $f(x)=38$.', r'$x=7$', solve(5*x+3-38)==[7])
X(r'$f(x)=x+1$ and $g(x)=2x$. Find $g(f(5))$.', r'12', 2*(5+1)==12)

d2=lambda p,q:(p[0]-q[0])**2+(p[1]-q[1])**2
mid=lambda p,q:(Q(p[0]+q[0],2),Q(p[1]+q[1],2))
gr=lambda p,q:Q(q[1]-p[1],q[0]-p[0])
T('05-02',split=2)
R(r'$d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}$. \quad Midpoint $=\left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right)$. \quad $m=\dfrac{y_2-y_1}{x_2-x_1}$')
F(r'Find the distance between $A(-2,1)$ and $B(4,9)$.', [
 (r'4-(-2)=\blk', r'The change in $x$'),
 (r'9-1=\blk', r'The change in $y$'),
 (r'AB=\sqrt{6^2+8^2}=\sqrt{\blk}=\blk', r'Use Pythagoras.')], ['6','8','100','10'])
P(r'Plot $A(-3,-2)$, $B(1,4)$ and $C(5,-2)$. Join them. What kind of triangle is it?\par\smallskip\centering\grid[.44]{5}', r'Isosceles: $AB=BC=\sqrt{52}$', d2((-3,-2),(1,4))==d2((1,4),(5,-2))==52!=d2((-3,-2),(5,-2)))
P(r'Use the points in Problem 1. Find the midpoint of $AB$. Mark it on the grid.', r'$(-1,1)$', mid((-3,-2),(1,4))==(-1,1))
P(r'Find the distance between $(3,-4)$ and $(8,8)$.', r'13', d2((3,-4),(8,8))==169)
P(r'Find the distance between $(1,2)$ and $(5,6)$ in surd form.', r'$4\sqrt2$', sq(d2((1,2),(5,6)))==4*sq(2))
P(r'Find the gradient of the line through $(-3,7)$ and $(5,1)$.', r'$-\dfrac34$', gr((-3,7),(5,1))==Q(-3,4))
P(r'$M(2,5)$ is the midpoint of $PQ$. $P$ is $(-1,3)$. Find $Q$.', r'$(5,7)$', mid((-1,3),(5,7))==(2,5))
P(r'Are $(0,-1)$, $(2,3)$ and $(5,9)$ on one straight line? Use gradients.', r'Yes: both gradients are 2', gr((0,-1),(2,3))==gr((2,3),(5,9))==2)
P(r'The gradient of the line through $(k,3)$ and $(6,11)$ is 4. Find $k$.', r'$k=4$', solve(4*(6-x)-8)==[4])
P(r'(WAEC style) A point on the $x$-axis is equidistant from $(1,3)$ and $(5,1)$. Find it.', r'$(2,0)$', solve((x-1)**2+9-(x-5)**2-1)==[2])
P(r'(JAMB style) The distance between $(2,1)$ and $(5,p)$ is 5. $p$ is positive. Find $p$.\wbopts{3}{4}{5}{6}', r'C, 5', [k for k in rt(9+(x-1)**2-25) if k>0]==[5])
M(r'For the gradient of the line through $(1,2)$ and $(4,8)$, Tobi wrote $\dfrac{4-1}{8-2}=\dfrac12$. What went wrong? Write the correct answer.', r'The change in $y$ goes on top. $\frac{8-2}{4-1}=2$', gr((1,2),(4,8))==2)
W(r'On a map grid (1 unit = 1 km), a clinic is at $(2,3)$ and a village is at $(17,11)$. A road goes straight between them. Find its length. Where is its middle?', r'17 km; $(9.5,7)$', d2((2,3),(17,11))==17**2 and mid((2,3),(17,11))==(Q('9.5'),7))
X(r'Find the distance between $(1,1)$ and $(4,5)$.', r'5', d2((1,1),(4,5))==25)
X(r'Find the midpoint of $(-4,6)$ and $(10,2)$.', r'$(3,4)$', mid((-4,6),(10,2))==(3,4))
X(r'Find the gradient of the line through $(2,1)$ and $(5,13)$.', r'4', gr((2,1),(5,13))==4)

on=lambda e,*ps: all(simplify(e.subs({x:p[0],y:p[1]}))==0 for p in ps)
T('05-03',split=2)
R(r'$y=mx+c$: gradient $m$, crosses the $y$-axis at $c$. \; Through $(x_1,y_1)$: $y-y_1=m(x-x_1)$. \; Parallel: same $m$. \; Perpendicular: $m_1\times m_2=-1$.')
F(r'Find the equation of the line through $(2,1)$ and $(6,9)$.', [
 (r'\rule[-14pt]{0pt}{34pt}m=\dfrac{9-1}{6-2}=\blk', r'Find the gradient.'),
 (r'y-\blk=2(x-\blk)', r'Use the point $(2,1)$.'),
 (r'y=2x-\blk', r'Expand and add 1.')], ['2','1','2','3'])
assert on(y-2*x+3,(2,1),(6,9))
P(r'Find the gradient and the $y$-intercept of $3x+2y=10$.', r'$m=-\frac32$, $c=5$', same(solve(3*x+2*y-10,y)[0],-Rational(3,2)*x+5))
P(r'Draw the line $y=-2x+3$.\par\smallskip\centering\grid[.44]{5}', r'A straight line through $(0,3)$, $(1,1)$ and $(3,-3)$', on(y+2*x-3,(0,3),(1,1),(3,-3)))
P(r'Find the equation of the line in the figure.'+G(-3,4,-3,4,r'\draw[very thick,<->] (-3,-2.5)--(4,1);\fill (0,-1) circle (1.8pt) (2,0) circle (1.8pt);',.5,.5,2,2), r'$y=\frac12x-1$', on(y-x/2+1,(0,-1),(2,0),(4,1)))
P(r'Find the equation of the line with gradient $-3$ through $(2,5)$.', r'$y=-3x+11$', on(y+3*x-11,(2,5)))
P(r'Find the equation of the line through $(-1,4)$ and $(3,-4)$.', r'$y=-2x+2$', on(y+2*x-2,(-1,4),(3,-4)))
P(r'A line is parallel to $y=5x-2$ and passes through $(1,9)$. Find its equation.', r'$y=5x+4$', on(y-5*x-4,(1,9)))
P(r'A line is perpendicular to $y=\frac14x+6$ and passes through $(2,-3)$. Find its equation.', r'$y=-4x+5$', on(y+4*x-5,(2,-3)) and Q(1,4)*-4==-1)
P(r'Are $2x+3y=6$ and $3x-2y=8$ parallel, perpendicular or neither?', r'Perpendicular: $-\frac23\times\frac32=-1$', Q(-2,3)*Q(3,2)==-1)
P(r'(WAEC style) Find the equation of the perpendicular bisector of the line from $A(1,2)$ to $B(7,4)$.', r'$y=-3x+15$', on(y+3*x-15,(4,3)) and Q(4-2,7-1)*-3==-1)
P(r'(JAMB style) Where does $4x-3y=24$ cross the $y$-axis?\wbopts{$(0,-8)$}{$(0,8)$}{$(6,0)$}{$(0,-6)$}', r'A, $(0,-8)$', on(4*x-3*y-24,(0,-8)))
M(r'Chidi says that the gradient of $2y=6x+8$ is 6. What went wrong? Write the correct answer.', r'$y$ must be alone first. Divide by 2: $y=3x+4$, so the gradient is 3', same(solve(2*y-6*x-8,y)[0],3*x+4))
W(r'A water tank holds 20 L at first. After 5 minutes it holds 95 L. It fills at a steady rate. Write $V$ in terms of $t$. When does it hold 200 L?', r'$V=15t+20$; 12 minutes', Q(95-20,5)==15 and 15*12+20==200)
X(r'Find the gradient of $y=7-3x$.', r'$-3$', sp.diff(7-3*x,x)==-3)
X(r'A line has gradient 2 and passes through $(3,1)$. Find its equation.', r'$y=2x-5$', on(y-2*x+5,(3,1)))
X(r'What gradient is perpendicular to 5?', r'$-\frac15$', 5*Q(-1,5)==-1)

pd=lambda a,b,c,p: sp.Abs(a*p[0]+b*p[1]+c)/sq(a*a+b*b)
T('05-04',split=3)
R(r'Distance from $(x_1,y_1)$ to $ax+by+c=0$: \; $d=\dfrac{|ax_1+by_1+c|}{\sqrt{a^2+b^2}}$. Move every term to one side first.')
F(r'Find the distance from $(4,1)$ to the line $3x-4y=-7$.', [
 (r'3x-4y+\blk=0', r'Move every term to one side.'),
 (r'|3(4)-4(1)+7|=\blk', r'Top: put in the point.'),
 (r'\sqrt{3^2+(-4)^2}=\blk', r'Bottom'),
 (r'd=\blk', r'Divide.')], ['7','15','5','3'])
assert pd(3,-4,7,(4,1))==3
P(r'Find the distance from $(0,0)$ to $6x+8y-50=0$.', r'5', pd(6,8,-50,(0,0))==5)
P(r'Find the distance from $(2,-1)$ to $5x+12y+15=0$.', r'1', pd(5,12,15,(2,-1))==1)
P(r'Find the distance from $(3,2)$ to $y=2x+1$. Use a surd.', r'$\sqrt5$', simplify(pd(2,-1,1,(3,2))-sq(5))==0)
P(r'Is $(5,2)$ on the line $4x-3y=14$? Use the formula to check.', r'Yes: the distance is 0', pd(4,-3,-14,(5,2))==0)
P(r'Which point is closer to $3x+4y=10$: $(1,1)$ or $(6,-1)$?', r'$(1,1)$: the distances are $\frac35$ and $\frac45$', (pd(3,4,-10,(1,1)),pd(3,4,-10,(6,-1)))==(Rational(3,5),Rational(4,5)))
P(r'Find the distance between the parallel lines $3x-4y+2=0$ and $3x-4y-13=0$.', r'3', pd(3,-4,-13,(2,2))==3 and 3*2-4*2+2==0)
P(r'The distance from $(1,2)$ to $4x+3y+k=0$ is 4. Find the two values of $k$.', r'$k=10$ or $k=-30$', [pd(4,3,k,(1,2)) for k in(10,-30)]==[4,4])
P(r'The line $4x-3y+5=0$ is a tangent to a circle with center $(6,-2)$. Find the radius.', r'7', pd(4,-3,5,(6,-2))==7)
P(r'(WAEC style) $B(1,1)$ and $C(5,4)$ are on the line $3x-4y+1=0$. $A$ is $(1,6)$. Find the length $BC$ and the area of triangle $ABC$.', r'$BC=5$; area 10 square units', on(3*x-4*y+1,(1,1),(5,4)) and d2((1,1),(5,4))==25 and pd(3,-4,1,(1,6))*5/2==10)
P(r'(JAMB style) Find the distance from $(1,-1)$ to $8x-6y=4$.\wbopts{0.2}{1}{1.4}{10}', r'B, 1', pd(8,-6,-4,(1,-1))==1)
M(r'For the distance from $(1,1)$ to $3x+4y=12$, Hauwa wrote $\dfrac{|3+4+12|}{5}=\dfrac{19}{5}$. What went wrong? Write the correct answer.', r'Moving 12 to the other side makes it $-12$. $\frac{|3+4-12|}{5}=1$', pd(3,4,-12,(1,1))==1)
W(r'On a site plan (1 unit = 1 m), a water pipe runs along $5x-12y+20=0$. A house stands at $(10,-5)$. Find the shortest pipe from the house to the main pipe.', r'10 m', pd(5,-12,20,(10,-5))==10)
W(r'On a map (1 unit = 1 km), a straight railway is $x+y=10$. Noise reaches 4 km from it. A school is at $(2,3)$. Does noise reach the school? Give the distance to 1 decimal place.', r'Yes: the distance is about 3.5 km', round(float(pd(1,1,-10,(2,3))),1)==3.5)
X(r'Find the distance from $(0,0)$ to $3x+4y-20=0$.', r'4', pd(3,4,-20,(0,0))==4)
X(r'Find the distance from $(2,3)$ to the line $x=9$.', r'7', pd(1,0,-9,(2,3))==7)
X(r'Find the distance from $(1,1)$ to $5x+12y+9=0$.', r'2', pd(5,12,9,(1,1))==2)

T('05-05',split=2)
R(r'$a>0$: $\cup$, lowest point. \; $a<0$: $\cap$, highest point. \; Axis of symmetry: $x=-\dfrac{b}{2a}$. \; The \textbf{roots} are where the curve crosses the $x$-axis.')
F(r'Find the turning point of $y=x^2-6x+4$.', [
 (r'\rule[-14pt]{0pt}{34pt}x=-\dfrac{b}{2a}=\dfrac{6}{\blk}=\blk', r'$a=1$ and $b=-6$'),
 (r'y=3^2-6(3)+4=\blk', r'Put this $x$ in the equation.'),
 (r'\text{Turning point: }(3,\blk)', r'$a>0$, so it is the \textbf{lowest} point.')], ['2','3','$-5$','$-5$'])
assert f(x**2-6*x+4,3)==-5
P(r'Complete the table for $y=x^2-2x-3$.'+table([-2,-1,0,1,2,3,4]), r'5, 0, $-3$, $-4$, $-3$, 0, 5', [k*k-2*k-3 for k in range(-2,5)]==[5,0,-3,-4,-3,0,5])
P(r'Draw the curve of Problem 1.'+G(-3,5,-5,6,'',.48,.48,2,2), r'A $\cup$ curve through the points of the table', 'hand: plot of the checked table')
P(r'Use your curve. Write the axis of symmetry, the turning point and the roots.', r'$x=1$; $(1,-4)$; $x=-1$ and $x=3$', rt(x**2-2*x-3)=={-1,3} and f(x**2-2*x-3,1)==-4 and Q(2,2)==1)
P(r'Use your curve. For which values of $x$ is $x^2-2x-3<0$?', r'$-1<x<3$', all((k*k-2*k-3<0)==(-1<k<3) for k in QS))
P(r'Is the curve $y=5+2x-x^2$ a $\cup$ or a $\cap$? Find its turning point.', r'$\cap$; highest point $(1,6)$', same(5+2*x-x**2,6-(x-1)**2))
P(r'Find the axis of symmetry of $y=2x^2+12x-1$.', r'$x=-3$', Q(-12,4)==-3)
P(r'Where does $y=x^2-7x+10$ cross the two axes?', r'$(0,10)$, $(2,0)$ and $(5,0)$', rt(x**2-7*x+10)=={2,5} and f(x**2-7*x+10,0)==10)
P(r'Find the equation of the curve. It is $y=x^2+bx+c$.'+G(-4,3,-5,3,curve(x**2+2*x-3,-3.65,1.65)+r'\fill (-3,0) circle (1.6pt) (1,0) circle (1.6pt);',.42,.42,2,2), r'$y=x^2+2x-3$', rt(x**2+2*x-3)=={-3,1})
P(r'(WAEC style) A curve is $y=x^2-4x+1$. For which values of $k$ does the line $y=k$ cross it at two points?', r'$k>-3$', same(x**2-4*x+1,(x-2)**2-3) and all((16-4*(1-k)>0)==(k>-3) for k in QS))
P(r'(JAMB style) Find the least value of $y=x^2+8x+20$.\wbopts{$-4$}{4}{16}{20}', r'B, 4', same(x**2+8*x+20,(x+4)**2+4))
M(r'For $y=x^2-8x$, Sani wrote the axis as $x=-8\div 2=-4$. What went wrong? Write the correct answer.', r'The formula is $-b\div 2a$ and $b=-8$, so $x=8\div 2=4$', Q(8,2)==4 and f(x**2-8*x,3)==f(x**2-8*x,5))
W(r'The height of a kicked ball is $h=12t-3t^2$ metres after $t$ seconds. When is it highest? How high is it then? When does it land?', r'2 seconds; 12 m; 4 seconds', same(12*x-3*x**2,12-3*(x-2)**2) and rt(12*x-3*x**2)=={0,4})
X(r'Find the axis of symmetry of $y=x^2-10x+3$.', r'$x=5$', Q(10,2)==5)
X(r'Where does $y=x^2-9$ cross the $x$-axis?', r'$(3,0)$ and $(-3,0)$', rt(x**2-9)=={3,-3})
X(r'Find the turning point of $y=x^2+2x$.', r'$(-1,-1)$', same(x**2+2*x,(x+1)**2-1))

T('05-06',split=2)
R(r'Two graphs meet where both equations are true. The $x$-values of the meeting points solve ``curve $=$ line\textquotedblright{}. \; To find which line to draw, rearrange until one side is the curve that you have.')
F(r'The curve $y=x^2-3x$ is drawn. Which line solves $x^2-4x+1=0$?', [
 (r'x^2-4x+1+x-1=x-\blk', r'Add $x-1$ to both sides.'),
 (r'x^2-\blk x=x-1', r'Now the left side is the curve.'),
 (r'y=x-\blk', r'Draw this line.')], ['1','3','1'])
assert same((x**2-3*x)-(x-1),x**2-4*x+1)
P(r'Use this graph for Problems 1 to 4. Where do the curve $y=x^2-x-2$ and the line meet?'+G(-3,4,-3,7,curve(x**2-x-2,-2.5,3.5)+r'\draw[thick] (-3,-2)--(4,5);',.55,.55,2,2), r'$(-1,0)$ and $(3,4)$', set(solve([y-x**2+x+2,y-x-1],[x,y]))=={(-1,0),(3,4)})
P(r'Write the equation of the line. Which equation do the two $x$-values solve?', r'$y=x+1$; $x^2-2x-3=0$', on(y-x-1,(-1,0),(3,4)) and same((x**2-x-2)-(x+1),x**2-2*x-3) and rt(x**2-2*x-3)=={-1,3})
P(r'Use the graph to solve $x^2-x-2=0$.', r'$x=-1$ or $x=2$', rt(x**2-x-2)=={-1,2})
P(r'Draw $y=4$ on the graph. Solve $x^2-x-2=4$.', r'$x=-2$ or $x=3$', rt(x**2-x-6)=={-2,3})
P(r'Where do $y=x+5$ and $y=2x-1$ meet?', r'$(6,11)$', solve([y-x-5,y-2*x+1],[x,y])=={x:6,y:11})
P(r'The curve $y=x^2$ is drawn. Which line solves $x^2+2x-5=0$?', r'$y=5-2x$', same(x**2-(5-2*x),x**2+2*x-5))
P(r'The curve $y=x^2-x$ is drawn. Which line solves $x^2-4x+2=0$?', r'$y=3x-2$', same((x**2-x)-(3*x-2),x**2-4*x+2))
P(r'How many times do $y=x^2+4$ and $y=2x+1$ meet? Use $D$.', r'0: $x^2-2x+3=0$ has $D=-8$', same(x**2+4-2*x-1,x**2-2*x+3) and 4-12==-8)
P(r'(WAEC style) The line $y=6x+k$ is a tangent to $y=x^2$. Find $k$ and the point where they touch.', r'$k=-9$; $(3,9)$', solve(36+4*x)==[-9] and rt(x**2-6*x+9)=={3})
P(r'(JAMB style) At how many points does $y=x^2-4$ meet $y=-4$?\wbopts{0}{1}{2}{4}', r'B, 1', rt(x**2-4+4)=={0})
M(r'The curve $y=x^2-5$ is drawn. To solve $x^2-x-5=0$, Gozie draws $y=-x$. What went wrong? Write the correct line.', r'$x^2-5-x=0$ gives $x^2-5=x$. The sign changes. Draw $y=x$', same((x**2-5)-x,x**2-x-5) and not same((x**2-5)+x,x**2-x-5))
W(r'Printer A costs \naira 2,400 to start and \naira 50 a page. Printer B costs \naira 80 a page and nothing to start. For how many pages is the cost the same? Which one is cheaper for 100 pages?', r'80 pages; A, by \naira 600', solve(2400+50*x-80*x)==[80] and 80*100-(2400+50*100)==600)
X(r'Where do $y=x^2$ and $y=4$ meet?', r'$(2,4)$ and $(-2,4)$', rt(x**2-4)=={2,-2})
X(r'Where do $y=3x$ and $y=x+8$ meet?', r'$(4,12)$', solve([y-3*x,y-x-8],[x,y])=={x:4,y:12})
X(r'The curve $y=x^2$ is drawn. Which line solves $x^2-3x+1=0$?', r'$y=3x-1$', same(x**2-(3*x-1),x**2-3*x+1))

T('05-07',split=2)
R(r'The \textbf{tangent} touches the curve at one point and has the same gradient there. Choose two points far apart \textbf{on the tangent}: \; $\text{gradient}=\dfrac{\text{change in }y}{\text{change in }x}$.')
F(r'A tangent to a curve passes through $(1,3)$ and $(5,11)$. Find the gradient of the curve at the point of contact.', [
 (r'11-3=\blk', r'Change in $y$'),
 (r'5-1=\blk', r'Change in $x$'),
 (r'\rule[-17pt]{0pt}{41pt}\text{gradient}=\dfrac{8}{\blk}=\blk', r'The curve has the same gradient as the tangent.')], ['8','4','4','2'])
c1=x**2/4; assert sp.diff(c1,x).subs(x,4)==2 and f(c1,4)==4
P(r'The straight line is the tangent at $P$. Find the gradient of the curve at $P$.'+G(-1,6,-1,7,curve(c1,-1,5.25)+r'\draw[thick] (1.5,-1)--(5.5,7);\fill (4,4) circle (1.8pt) node[right,inner sep=5pt]{$P$};',.6,.6,2,2), r'2', gr((2,0),(5,6))==2==f(sp.diff(c1,x),4))
c2=4-x**2/2
P(r'The straight line is the tangent at $Q$. Find the gradient of the curve at $Q$.'+G(-3,4,-3,7,curve(c2,-3,3.7)+r'\draw[thick] (-.5,7)--(4,-2);\fill (2,2) circle (1.8pt) node[right,inner sep=5pt]{$Q$};',.52,.52,2,2), r'$-2$', gr((0,6),(3,0))==-2==f(sp.diff(c2,x),2) and f(6-2*x,2)==f(c2,2))
P(r'What is the gradient of the curve in Problem 2 at its highest point?', r'0', f(sp.diff(c2,x),0)==0)
P(r'A tangent passes through $(-2,9)$ and $(4,-3)$. Find its gradient.', r'$-2$', gr((-2,9),(4,-3))==-2)
P(r'A tangent passes through $(0,-1)$ and $(6,14)$. Find the gradient.', r'$2.5$', gr((0,-1),(6,14))==Q('2.5'))
P(r'A curve touches its tangent at $(3,5)$. The tangent also passes through $(7,13)$. Find the equation of the tangent.', r'$y=2x-1$', on(y-2*x+1,(3,5),(7,13)))
P(r'On a distance--time graph, a tangent passes through (1 s, 4 m) and (6 s, 34 m). Find the speed at that moment.', r'6 m/s', gr((1,4),(6,34))==6)
P(r'On a speed--time graph, a tangent passes through (0 s, 20 m/s) and (5 s, 5 m/s). Find the rate of change. What does the sign mean?', r'$-3$ m/s$^2$; it is slowing down', gr((0,20),(5,5))==-3)
P(r'(WAEC style) A car is $s=t^2$ metres from a gate after $t$ seconds. Find its average speed from $t=2$ to $t=6$.', r'8 m/s', Q(36-4,6-2)==8)
P(r'(JAMB style) A tangent passes through $(2,k)$ and $(6,10)$. Its gradient is 3. Find $k$.\wbopts{$-2$}{2}{4}{22}', r'A, $-2$', solve(10-x-3*4)==[-2])
M(r'The tangent at $P$ passes through $(0,2)$ and $(4,10)$. Rukayat uses two points \textbf{on the curve}, $(2,6)$ and $(4,11)$, and writes 2.5. What went wrong? Write the correct answer.', r'Use two points on the tangent, not on the curve. $\frac{10-2}{4-0}=2$', gr((0,2),(4,10))==2 and gr((2,6),(4,11))==Q('2.5'))
W(r'A nurse plots a baby\char39 s mass against age. The tangent at 4 months passes through (2 months, 5 kg) and (6 months, 7.4 kg). How fast is the baby growing at 4 months?', r'0.6 kg a month', (Q('7.4')-5)/(6-2)==Q('0.6'))
X(r'A tangent passes through $(1,2)$ and $(3,12)$. Find its gradient.', r'5', gr((1,2),(3,12))==5)
X(r'What is the gradient of a curve at its lowest point?', r'0', f(sp.diff(x**2,x),0)==0)
X(r'A car goes 45 m in 3 s. Find its average speed.', r'15 m/s', Q(45,3)==15)

T('05-08',split=3)
R(r'$\le$, $\ge$: solid dot or solid line. \; $<$, $>$: open dot or broken line. \; If $r<s$: $(x-r)(x-s)<0$ gives $r<x<s$. \; $(x-r)(x-s)>0$ gives $x<r$ or $x>s$.')
F(r'Solve $x^2-3x-10<0$.', [
 (r'(x-\blk)(x+2)<0', r'Factorise.'),
 (r'x=5\ \text{and}\ x=\blk', r'The critical values'),
 (r'0^2-3(0)-10=\blk', r'Test $x=0$. The result is less than 0, so 0 works.'),
 (r'\blk<x<\blk', r'The answer is \textbf{between} the critical values.')], ['5','$-2$','$-10$','$-2$','5'])
assert all((k*k-3*k-10<0)==(-2<k<5) for k in QS)
P(r'Solve $4x-9\ge 7$. Draw the answer.\par\smallskip\centering\numline[.55]{0}{8}{1}', r'$x\ge 4$; solid dot at 4, arrow to the right', all((4*k-9>=7)==(k>=4) for k in QS))
P(r'Solve $-5<2x+1\le 9$. Draw the answer.\par\smallskip\centering\numline[.55]{-4}{5}{1}', r'$-3<x\le 4$; open dot at $-3$, solid dot at 4', all((-5<2*k+1<=9)==(-3<k<=4) for k in QS))
P(r'Solve $7-3x>19$.', r'$x<-4$', all((7-3*k>19)==(k<-4) for k in QS))
P(r'Solve $x^2-8x+15\le 0$.', r'$3\le x\le 5$', all((k*k-8*k+15<=0)==(3<=k<=5) for k in QS))
P(r'Solve $x^2+x-12>0$.', r'$x<-4$ or $x>3$', all((k*k+k-12>0)==(k<-4 or k>3) for k in QS))
P(r'Solve $x^2\ge 36$.', r'$x\le -6$ or $x\ge 6$', all((k*k>=36)==(k<=-6 or k>=6) for k in QS))
P(r'Draw the line $x+y=4$. Shade the region $x+y\le 4$.\par\smallskip\centering\grid[.4]{5}', r'Solid line through $(4,0)$ and $(0,4)$; shade the side with $(0,0)$', on(x+y-4,(4,0),(0,4)) and 0+0<=4)
P(r'Draw $y=2x-1$. Shade $y>2x-1$.\par\smallskip\centering\grid[.4]{5}', r'Broken line through $(0,-1)$ and $(2,3)$; shade the side with $(0,0)$', on(y-2*x+1,(0,-1),(2,3)) and 0>-1)
P(r'(WAEC style) Find all the whole numbers $x$ with $2x+1>5$ and $3x-4<14$.', r'3, 4, 5', [k for k in range(0,50) if 2*k+1>5 and 3*k-4<14]==[3,4,5])
P(r'(JAMB style) Solve $x^2<5x$.\wbopts{$x<5$}{$x<0$ or $x>5$}{$x>5$}{$0<x<5$}', r'D, $0<x<5$', all((k*k<5*k)==(0<k<5) for k in QS))
M(r'Musa solved $x^2>25$ and wrote $x>5$. What went wrong? Write the correct answer.', r'Some negative numbers work too: $(-6)^2=36$. $x<-5$ or $x>5$', all((k*k>25)==(k<-5 or k>5) for k in QS))
W(r'A vaccine must stay between 2 and 8 degrees Celsius, both included. A sensor shows $s=2t+3$ when the temperature is $t$. Which sensor values are safe?', r'$7\le s\le 19$', (2*2+3,2*8+3)==(7,19))
X(r'Solve $3x-5<13$.', r'$x<6$', all((3*k-5<13)==(k<6) for k in QS))
X(r'Solve $(x-1)(x-6)<0$.', r'$1<x<6$', all(((k-1)*(k-6)<0)==(1<k<6) for k in QS))
X(r'Is $(2,1)$ in the region $3x+y<8$?', r'Yes: 7 is less than 8', 3*2+1<8)

best=lambda P_,g,vs,o=max: (lambda pts:o(g(*p) for p in pts))([p for p in itertools.product(range(0,41),repeat=2) if P_(*p)])==o(g(*v) for v in vs) and all(P_(*v) for v in vs)
T('05-09',split=3)
R(r'Write each limit as an inequality. Draw the lines and find the region. The greatest and least values are at the \textbf{corners}. Work out the total at every corner.')
F(r'The corners of a region are $(0,0)$, $(6,0)$, $(4,3)$ and $(0,5)$. Find the greatest value of $P=2x+3y$.', [
 (r'(6,0):\ 2(6)+3(0)=\blk', r'Put the corner in $P$.'),
 (r'(4,3):\ 2(4)+3(3)=\blk', r'Do the same here.'),
 (r'(0,5):\ 2(0)+3(5)=\blk', r'And here. At $(0,0)$, $P=0$.'),
 (r'\text{Greatest: }\blk\text{, at }(4,3)', r'Choose the greatest value.')], ['12','17','15','17'])
P(r'Write as an inequality: Ada buys $x$ pens and $y$ books, at most 12 things in all.', r'$x+y\le 12$', (5+7<=12) and not (6+7<=12))
P(r'A chair needs 3 hours and a table needs 5 hours. There are 45 hours. Write an inequality for $x$ chairs and $y$ tables.', r'$3x+5y\le 45$', 3*15==45==5*9)
P(r'The number of goats, $g$, is at least two times the number of cows, $c$. Write an inequality.', r'$g\ge 2c$', 8>=2*4 and not 7>=2*4)
P(r'Is $(3,4)$ a possible answer if $x+y\le 8$ and $2x+y\le 9$? Show how you know.', r'No: $2(3)+4=10$, and 10 is more than 9', 3+4<=8 and not 2*3+4<=9)
P(r'Where do $x+y=8$ and $2x+y=12$ meet?', r'$(4,4)$', solve([x+y-8,2*x+y-12],[x,y])=={x:4,y:4})
P(r'Draw $x+y=8$ and $2x+y=12$. Shade the region $x\ge0$, $y\ge0$, $x+y\le 8$, $2x+y\le 12$.'+G(0,9,0,13,'',.42,.3,2,2), r'Lines from $(0,8)$ to $(8,0)$ and from $(0,12)$ to $(6,0)$; shade the part next to $(0,0)$', on(x+y-8,(0,8),(8,0)) and on(2*x+y-12,(0,12),(6,0)))
P(r'List the four corners of the region in Problem 6.', r'$(0,0)$, $(6,0)$, $(4,4)$, $(0,8)$', all(p+q<=8 and 2*p+q<=12 for p,q in((0,0),(6,0),(4,4),(0,8))) and 2*6==12 and 4+4==8 and 2*4+4==12)
P(r'Use Problem 7. Find the greatest value of $5x+3y$.', r'32, at $(4,4)$', best(lambda p,q:p+q<=8 and 2*p+q<=12,lambda p,q:5*p+3*q,[(4,4)]) and 5*4+3*4==32)
P(r'The corners of a region are $(2,8)$, $(5,3)$ and $(9,1)$. Find the least value of $C=4x+5y$.', r'35, at $(5,3)$', min(4*p+5*q for p,q in((2,8),(5,3),(9,1)))==35==4*5+5*3)
P(r'(JAMB style) Which point is in the region $x\ge0$, $y\ge0$, $x+2y\le 10$?\wbopts{$(4,4)$}{$(-1,3)$}{$(6,2)$}{$(1,5)$}', r'C, $(6,2)$', [p>=0 and q>=0 and p+2*q<=10 for p,q in((4,4),(-1,3),(6,2),(1,5))]==[False,False,True,False])
M(r'A shop must sell at least 20 loaves. Ebuka writes $x\le 20$. What went wrong? Write the correct inequality.', r'``At least 20\textquotedblright{} means 20 or more: $x\ge 20$', 'hand: meaning of at least')
W(r'(WAEC style) A tailor makes $x$ shirts and $y$ gowns. A shirt uses 2 m of cloth and a gown uses 4 m. There are 40 m of cloth. The tailor can make at most 14 items. The profit is \naira 1,000 on a shirt and \naira 1,500 on a gown. Find the greatest profit.', r'$x+2y\le 20$, $x+y\le 14$; 8 shirts and 6 gowns: \naira 17,000', best(lambda p,q:2*p+4*q<=40 and p+q<=14,lambda p,q:1000*p+1500*q,[(8,6)]) and 1000*8+1500*6==17000)
X(r'Write as an inequality: $x$ is at least 15.', r'$x\ge 15$', 'hand: meaning of at least')
X(r'Find the value of $P=6x+5y$ at the corner $(3,7)$.', r'53', 6*3+5*7==53)
X(r'Where do $x+y=9$ and $x-y=1$ meet?', r'$(5,4)$', solve([x+y-9,x-y-1],[x,y])=={x:5,y:4})

ok=lambda f1,f2: all(f1(k)==f2(k) for k in QS)
def safe(g,bad):
    return lambda k: False if k in bad else g(k)
T('05-10',split=3)
R(r'$|X|<k$: $-k<X<k$. \quad $|X|>k$: $X<-k$ or $X>k$. \quad Fractions: make one side 0. Use the zeros of the top and the bottom. Test each part. The bottom is never 0.')
F(r'Solve $|2x-3|<7$.', [
 (r'-7<2x-3<\blk', r'``Less than\textquotedblright{} means between.'),
 (r'\blk<2x<\blk', r'Add 3 to all three parts.'),
 (r'\blk<x<\blk', r'Divide all three parts by 2.')], ['7','$-4$','10','$-2$','5'])
assert ok(lambda k:abs(2*k-3)<7,lambda k:-2<k<5)
P(r'Solve $|x|\le 6$. Draw the answer.\par\smallskip\centering\numline[.62]{-8}{8}{2}', r'$-6\le x\le 6$; solid dots at $-6$ and 6', ok(lambda k:abs(k)<=6,lambda k:-6<=k<=6))
P(r'Solve $|x-4|<3$.', r'$1<x<7$', ok(lambda k:abs(k-4)<3,lambda k:1<k<7))
P(r'Solve $|x+2|\ge 5$.', r'$x\le -7$ or $x\ge 3$', ok(lambda k:abs(k+2)>=5,lambda k:k<=-7 or k>=3))
P(r'Solve $|3x-6|>12$.', r'$x<-2$ or $x>6$', ok(lambda k:abs(3*k-6)>12,lambda k:k<-2 or k>6))
P(r'Complete the sign table. Then solve \rule[-15pt]{0pt}{34pt}$\dfrac{x-4}{x+1}<0$.\par\smallskip{\centering\small\renewcommand{\arraystretch}{1.25}\begin{tabular}{|c|c|c|c|}\hline &$x<-1$&$-1<x<4$&$x>4$\\\hline $x-4$&&&\\\hline $x+1$&&&\\\hline $\frac{x-4}{x+1}$&&&\\\hline\end{tabular}\par}', r'$-\,-\,+$; \; $-\,+\,+$; \; $+\,-\,+$; \; $-1<x<4$', ok(safe(lambda k:(k-4)/(k+1)<0,[-1]),lambda k:-1<k<4))
P(r'Solve $\dfrac{x+5}{x-2}>0$.', r'$x<-5$ or $x>2$', ok(safe(lambda k:(k+5)/(k-2)>0,[2]),lambda k:k<-5 or k>2))
P(r'Solve $\dfrac{x-3}{x-6}\le 0$. Is 6 in the answer?', r'$3\le x<6$; 6 is not in it', ok(safe(lambda k:(k-3)/(k-6)<=0,[6]),lambda k:3<=k<6))
P(r'Solve $\dfrac{10}{x-1}>2$.', r'$1<x<6$', ok(safe(lambda k:10/(k-1)>2,[1]),lambda k:1<k<6))
P(r'(WAEC style) Solve $\dfrac{2x+1}{x-3}\ge 1$.', r'$x\le -4$ or $x>3$', ok(safe(lambda k:(2*k+1)/(k-3)>=1,[3]),lambda k:k<=-4 or k>3))
P(r'(JAMB style) Which is the same as $-3<x<9$?\wbopts{$|x-3|<6$}{$|x+3|<6$}{$|x-6|<3$}{$|x|<9$}', r'A, $|x-3|<6$', [ok(g,lambda k:-3<k<9) for g in(lambda k:abs(k-3)<6,lambda k:abs(k+3)<6,lambda k:abs(k-6)<3,lambda k:abs(k)<9)]==[True,False,False,False])
M(r'\rule[-15pt]{0pt}{0pt}To solve $\dfrac{6}{x}>2$, Lola multiplied both sides by $x$ and wrote $x<3$. Test $x=-1$. What went wrong? Write the correct answer.', r'$x$ can be negative, and then the sign must turn. $\frac{6}{-1}=-6$ is not more than 2. $0<x<3$', ok(safe(lambda k:6/k>2,[0]),lambda k:0<k<3))
W(r'A bolt must be 12 mm wide. The error may be at most 0.05 mm. Write this with $|\ |$. Find the smallest and greatest widths. Does a bolt of 12.06 mm pass?', r'$|w-12|\le 0.05$; 11.95 mm and 12.05 mm; no', 12-Q('0.05')==Q('11.95') and 12+Q('0.05')==Q('12.05') and abs(Q('12.06')-12)>Q('0.05'))
X(r'Solve $|x|>4$.', r'$x<-4$ or $x>4$', ok(lambda k:abs(k)>4,lambda k:k<-4 or k>4))
X(r'Solve $|x-1|\le 2$.', r'$-1\le x\le 3$', ok(lambda k:abs(k-1)<=2,lambda k:-1<=k<=3))
X(r'Solve $\frac{x}{x-5}<0$.', r'$0<x<5$', ok(safe(lambda k:k/(k-5)<0,[5]),lambda k:0<k<5))
