from api import *
# ---- read the printed LaTeX and solve it, so the check uses the problem itself ----
import re
x,y=symbols('x y',real=True)
def rd(s):
    for u,v in ((r'\dfrac',r'\frac'),(r'\tfrac',r'\frac'),(r'\left',''),(r'\right',''),(r'\cdot','*'),('{,}',''),(r'\ell','l'),(r'\pi','p'),(r'\,',''),(r'\;',''),('{-','{ -')): s=s.replace(u,v)
    s=s.replace(' ',''); s=re.sub(r'\|([^|]*)\|',r'@(\1)',s)
    while re.search(r'\\frac\{[^{}]*\}\{[^{}]*\}',s): s=re.sub(r'\\frac\{([^{}]*)\}\{([^{}]*)\}',r'((\1)/(\2))',s)
    s=re.sub(r'\\sqrt\{([^{}]*)\}',r'#(\1)',s).replace('{','(').replace('}',')').replace('^','**')
    s=re.sub(r'(?<=[0-9a-zA-Z)])(?=[a-zA-Z(@#])','*',s).replace('@','Abs').replace('#','sqrt')
    return sp.sympify(s,locals={c:symbols(c,real=True) for c in 'abcdefghijklmnopqrstuvwxyzABCDEFGHIKLMNOPQRSTUVWXYZ'},rational=True)
def sols(eq,v='x'):
    l,r=map(rd,eq.split('=')); d=sp.simplify(l-r)
    if d==0: return 'all'
    return sorted(solve(l-r,symbols(v,real=True)))
def tx(v): return re.sub(r'- \\dfrac',r'-\\dfrac',sp.latex(sp.nsimplify(v)).replace(r'\frac',r'\dfrac'))
def sv(k,eq,*r,v='x',pre='',post='',ans=None):
    """k = P or X; r = my own solutions, worked by hand; they must match what the printed equation gives"""
    g=sols(eq,v); want='all' if r==('all',) else sorted(map(sp.nsimplify,r))
    a=ans or ('all real numbers' if g=='all' else ' or '.join(f'${v}={tx(u)}$' for u in g) or 'no solution')
    if k is X: pre='Solve '; post='.'
    k(f'{pre}${eq}${post}',a,g==want)
def fm(k,eq,v,ans,note=''):
    g=sols(eq,v); k(f'Solve ${eq}$ for ${v}$.{note}',f'${v}={ans}$',len(g)==1 and simplify(g[0]-rd(ans))==0)

STR=r'\rule[-17pt]{0pt}{42pt}'   # room for a box inside a fraction
def fy(eq): return sols(eq,'y')[0]                                   # y from the equation of a line
def slope(p,q): return Q(q[1]-p[1])/Q(q[0]-p[0])
def lin(p,q): m=slope(p,q); return sp.nsimplify(m)*(x-p[0])+p[1]          # the line through two points
def ps(m,p): return sp.nsimplify(m)*(x-p[0])+p[1]                   # the line with slope m through p
def same(u,v): return simplify(u-v)==0
def on(eq,*pts): l,r=map(rd,eq.split('=')); return all(simplify((l-r).subs({x:sp.nsimplify(a),y:sp.nsimplify(b)}))==0 for a,b in pts)
def cuts(eq): l,r=map(rd,eq.split('=')); d=l-r; return sorted(solve(d.subs(y,0),x)),sorted(solve(d.subs(x,0),y))   # x-intercepts, y-intercepts
def ev(f,v): return simplify(rd(f).subs(x,rd(v) if isinstance(v,str) else sp.nsimplify(v)))
from sympy.calculus.util import continuous_domain, function_range
I,Io,Il,Ir=sp.Interval,sp.Interval.open,sp.Interval.Lopen,sp.Interval.Ropen; oo=sp.oo
def dom(f): return continuous_domain(rd(f),x,S.Reals)
def rng(f): return function_range(rd(f),x,dom(f))
def arc(f,u,v): return (ev(f,v)-ev(f,u))/(sp.nsimplify(v)-sp.nsimplify(u))   # average rate of change
def gr(n,body,s=.3):
    """a printed graph: axes from -n to n, with body drawn on it"""
    t=''.join(r'\node[below,font=\tiny,inner sep=1.5pt] at (%d,0){$%d$};\node[left,font=\tiny,inner sep=1.5pt] at (0,%d){$%d$};'%(i,i,i,i) for i in range(-n,n+1) if i%2==0 and i)
    return r'\begin{tikzpicture}[x=%scm,y=%scm]\draw[black!30,thin] (-%d,-%d) grid[step=1] (%d,%d);\draw[semithick,<->,>=Stealth] (-%d.6,0)--(%d.6,0) node[right]{\scriptsize$x$};\draw[semithick,<->,>=Stealth] (0,-%d.6)--(0,%d.6) node[above]{\scriptsize$y$};%s%s\end{tikzpicture}'%((s,s)+(n,)*8+(t,body))
def cv(e,u,v): return r'\draw[very thick] plot[domain=%s:%s,samples=60] (\x,{%s});'%(u,v,e)
def dot(*p): return ''.join(r'\fill (%s,%s) circle[radius=2pt];'%q for q in p)
def odot(*p): return ''.join(r'\draw[thick,fill=white] (%s,%s) circle[radius=2.2pt];'%q for q in p)
GRID=r'\\[4pt]\hspace*{1.9em}\grid[.33]{6}'

T('02-009',split=4)
R(r'A point is on a line when its $x$ and $y$ make the equation true. \; $x$-intercept: put in $y=0$. \; $y$-intercept: put in $x=0$.')
F(r'Find the intercepts of $3x+2y=18$.', [
 (r'3x+2(\blk)=18', r'$x$-intercept: put in $y=0$.'),
 (r'x=\blk \;\longrightarrow\; (\blk,0)', r'Divide by 3.'),
 (r'3(\blk)+2y=18', r'$y$-intercept: put in $x=0$.'),
 (r'y=\blk \;\longrightarrow\; (0,9)', r'Divide by 2.')], ['0','6','6','0','9'])
P(r'Name the quadrant of $(-2,-9)$.', r'Quadrant III', -2<0 and -9<0)
P(r'Name the quadrant or axis of $(0,3)$.', r'$y$-axis', 'hand: x=0 and y=3, so the point is on the y-axis')
P(r'Is $(2,7)$ on $y=4x-1$?', r'yes; $7=7$', on('y=4x-1',(2,7)))
P(r'Is $(3,-2)$ on $2x+5y=4$?', r'no; $6-10=-4$, not 4', not on('2x+5y=4',(3,-2)) and 2*3+5*-2==-4)
P(r'The point $(k,5)$ is on $y=3x-7$. Find $k$.', r'$k=4$', sols('5=3x-7')==[4])
P(r'Find the intercepts of $x+3y=9$.', r'$(9,0)$ and $(0,3)$', cuts('x+3y=9')==([9],[3]))
P(r'Find the intercepts of $4x-3y=24$.', r'$(6,0)$ and $(0,-8)$', cuts('4x-3y=24')==([6],[-8]))
P(r'Find the intercepts of $y=-5x+15$.', r'$(3,0)$ and $(0,15)$', cuts('y=-5x+15')==([3],[15]))
P(r'Graph $x+2y=4$ using intercepts.'+GRID, r'line through $(4,0)$ and $(0,2)$', cuts('x+2y=4')==([4],[2]))
P(r'Graph $y=2x-4$ using $x=0,1,2$.'+GRID, r'line through $(0,-4)$, $(1,-2)$, $(2,0)$', on('y=2x-4',(0,-4),(1,-2),(2,0)))
M(r'Dmitri wants the $x$-intercept of $2x-5y=20$. Dmitri puts in $x=0$ and gets $(0,-4)$. What went wrong? Write the correct answer.', r'$(0,-4)$ is the $y$-intercept. For the $x$-intercept, put in $y=0$: $(10,0)$.', cuts('2x-5y=20')==([10],[-4]))
W(r'A snack stand sells $x$ sandwiches at \$4 and $y$ salads at \$6. It takes in \$48, so $4x+6y=48$. Find both intercepts. What do they mean?', r'$(12,0)$: 12 sandwiches and no salads. $(0,8)$: 8 salads and no sandwiches.', cuts('4x+6y=48')==([12],[8]))
W(r'A drone flies along the line $y=2x+3$ on a map. A tree is at $(6,15)$. A tower is at $(4,12)$. Does the drone pass over the tree? Over the tower?', r'tree: yes, $15=15$; tower: no, $2(4)+3=11$', on('y=2x+3',(6,15)) and not on('y=2x+3',(4,12)) and 2*4+3==11)
X(r'Name the quadrant of $(-8,1)$.', r'Quadrant II', -8<0<1)
X(r'Find the intercepts of $3x-y=6$.', r'$(2,0)$ and $(0,-6)$', cuts('3x-y=6')==([2],[-6]))
X(r'Is $(2,-1)$ on $5x+3y=7$?', r'yes', on('5x+3y=7',(2,-1)))

T('02-010',split=3)
R(r'$m=\rule[-13pt]{0pt}{31pt}\dfrac{\text{rise}}{\text{run}}=\dfrac{y_2-y_1}{x_2-x_1}$. \; Subtract in the same order on the top and on the bottom. \; In $y=mx+b$, the slope is $m$.')
F(r'Find the slope through $(-3,8)$ and $(2,-2)$.', [
 (r'm=\dfrac{-2-\blk}{2-(\blk)}'+STR, r'Second point minus first point, top and bottom.'),
 (r'm=\dfrac{\blk}{5}'+STR, r'Subtract. Be careful: $2-(-3)=5$.'),
 (r'm=\blk', r'Divide. The line goes down.')], ['8','$-3$','$-10$','$-2$'])
P(r'Find the slope through $(2,1)$ and $(5,13)$.', r'4', slope((2,1),(5,13))==4)
P(r'Find the slope through $(1,8)$ and $(4,2)$.', r'$-2$', slope((1,8),(4,2))==-2)
P(r'Find the slope through $(-4,3)$ and $(2,7)$.', r'$\frac{2}{3}$', slope((-4,3),(2,7))==Q(2,3))
P(r'Find the slope through $(-3,6)$ and $(5,6)$.', r'0', slope((-3,6),(5,6))==0)
P(r'Find the slope through $(8,-1)$ and $(8,4)$.', r'undefined', 8-8==0 and 4-(-1)!=0)
P(r'Find the slope of $3x+6y=12$.', r'$-\frac{1}{2}$', fy('3x+6y=12').diff(x)==Rational(-1,2))
P(r'Find the slope of this line.\\[3pt]\hspace*{1.9em}'+gr(5,cv(r'.5*\x+1',-5,5)+dot((-4,-1),(2,2)),.3), r'$\frac{1}{2}$', slope((-4,-1),(2,2))==Q(1,2) and all(.5*a+1==b for a,b in((-4,-1),(2,2))))
P(r'Which line is steeper, $y=-5x$ or $y=4x+9$?\\[8pt]\hspace*{1.9em}Now find the slope of $4x-3y=15$.', r'$y=-5x$; $\frac{4}{3}$', abs(-5)>4 and fy('4x-3y=15').diff(x)==Rational(4,3))
P(r'The line through $(2,k)$ and $(5,13)$ has slope 3. Find $k$.', r'$k=4$', slope((2,4),(5,13))==3)
P(r'The line through $(k,1)$ and $(7,11)$ has slope 2. Find $k$.', r'$k=2$', slope((2,1),(7,11))==2)
M(r'Hana finds the slope through $(1,4)$ and $(3,10)$ like this: \; $m=\dfrac{3-1}{10-4}=\dfrac{2}{6}=\dfrac{1}{3}$. What went wrong? Write the correct answer.', r'Hana put run over rise. Rise goes on top: $m=\dfrac{10-4}{3-1}=3$.', slope((1,4),(3,10))==3)
W(r'A wheelchair ramp has a slope of $\dfrac{1}{12}$. It must rise 30 inches to a door. How long is the run, in inches and in feet?', r'360 inches; 30 feet', 30*12==360 and 360/12==30)
W(r'A road sign says ``6\% grade.\textquotesingle\textquotesingle{} The slope is 0.06. How many feet does the road rise over a run of 2,500 feet?', r'150 feet', Q(6,100)*2500==150)
X(r'Find the slope through $(1,3)$ and $(4,15)$.', r'4', slope((1,3),(4,15))==4)
X(r'Find the slope of $2x+y=9$.', r'$-2$', fy('2x+y=9').diff(x)==-2)
X(r'Find the slope of the line $x=-6$.', r'undefined', 'hand: a vertical line')

T('02-011',split=4)
R(r'Solve for $y$ to get $y=mx+b$. The slope is $m$. The $y$-intercept is $(0,b)$. \; To graph: plot $(0,b)$, then use $\frac{\text{rise}}{\text{run}}$.')
F(r'Write $6x-3y=12$ in slope-intercept form. Find the slope and the $y$-intercept.', [
 (r'-3y=\blk x+12', r'Subtract $6x$ from both sides.'),
 (r'y=\blk x-\blk', r'Divide \textbf{every} term by $-3$.'),
 (r'm=2, \quad (0,\blk)', r'Read the slope and the $y$-intercept.')], ['$-6$','2','4','$-4$'])
def si(k,q,m,b,eq,a): e=fy(eq); k(q,a,e.diff(x)==m and e.subs(x,0)==b)
si(P,r'Find the slope and $y$-intercept of $y=-4x+9$.',-4,9,'y=-4x+9',r'$m=-4$, $(0,9)$')
si(P,r'Find the slope and $y$-intercept of $y=6-5x$.',-5,6,'y=6-5x',r'$m=-5$, $(0,6)$')
P(r'Write $3x+y=8$ in slope-intercept form.', r'$y=-3x+8$', same(fy('3x+y=8'),-3*x+8))
P(r'Write $5x+2y=14$ in slope-intercept form.', r'$y=-\frac{5}{2}x+7$', same(fy('5x+2y=14'),-Rational(5,2)*x+7))
P(r'Write $x-4y=20$ in slope-intercept form.', r'$y=\frac{1}{4}x-5$', same(fy('x-4y=20'),x/4-5))
P(r'Write the equation of the line with slope $\frac{3}{2}$ and $y$-intercept $(0,-1)$.', r'$y=\frac{3}{2}x-1$', same(ps(Q(3,2),(0,-1)),3*x/2-1))
P(r'Write the equation of the line through $(0,5)$ and $(2,-3)$.', r'$y=-4x+5$', same(lin((0,5),(2,-3)),-4*x+5))
P(r'The line $y=mx-6$ passes through $(4,6)$. Find $m$.', r'$m=3$', sols('6=4m-6','m')==[3])
P(r'Graph $y=3x-4$.'+GRID, r'line through $(0,-4)$ and $(1,-1)$', on('y=3x-4',(0,-4),(1,-1)))
P(r'Graph $y=-\frac{1}{2}x+2$.'+GRID, r'line through $(0,2)$ and $(2,1)$', on(r'y=-\frac{1}{2}x+2',(0,2),(2,1)))
M(r'Mateo graphs $y=\frac{2}{3}x+1$. Mateo plots $(0,1)$, then goes right 2 and up 3 to $(2,4)$. What went wrong? Write the correct second point.', r'Rise is 2 and run is 3. Go right 3 and up 2, to $(3,3)$.', on(r'y=\frac{2}{3}x+1',(0,1),(3,3)) and not on(r'y=\frac{2}{3}x+1',(2,4)))
W(r'There are 4 inches of snow on the ground. Then 2 inches fall every hour. Write an equation for the depth $y$ after $x$ hours. Find the depth after 5 hours.', r'$y=2x+4$; 14 inches', ev('2x+4',5)==14)
W(r'The speed of sound in air is about $v=0.6T+331$ meters per second at $T\degree$C. What is the slope, and what does it mean? Find $v$ at $20\degree$C.', r'0.6; sound goes 0.6 m/s faster for each $1\degree$C. $v=343$ m/s', near(.6*20+331,343))
si(X,r'Find the slope and $y$-intercept of $y=-x+6$.',-1,6,'y=-x+6',r'$m=-1$, $(0,6)$')
X(r'Write $x+2y=8$ in slope-intercept form.', r'$y=-\frac{1}{2}x+4$', same(fy('x+2y=8'),-x/2+4))
X(r'The line $y=5x+b$ passes through $(1,2)$. Find $b$.', r'$b=-3$', sols('2=5(1)+b','b')==[-3])

T('02-012',split=3)
R(r'You need the slope and one point. Point-slope form: $y-y_1=m(x-x_1)$. \; If you have two points, find the slope first. \; Standard form: $Ax+By=C$, with $A$ not negative.')
F(r'Write the equation of the line through $(2,3)$ and $(5,-9)$ in slope-intercept form.', [
 (r'm=\dfrac{-9-3}{5-2}=\dfrac{\blk}{3}=\blk'+STR, r'Step 1: find the slope.'),
 (r'y-3=-4(x-\blk)', r'Step 2: use the point $(2,3)$.'),
 (r'y=-4x+\blk', r'Distribute. Add 3.')], ['$-12$','$-4$','2','11'])
P(r'Write in point-slope form: slope 5 through $(3,2)$.', r'$y-2=5(x-3)$', same(fy('y-2=5(x-3)'),ps(5,(3,2))))
P(r'Write in point-slope form: slope $-2$ through $(-4,7)$.', r'$y-7=-2(x+4)$', same(fy('y-7=-2(x+4)'),ps(-2,(-4,7))))
P(r'Write in slope-intercept form: slope 4 through $(2,3)$.', r'$y=4x-5$', same(ps(4,(2,3)),4*x-5))
P(r'Write in slope-intercept form: slope $-\frac{1}{3}$ through $(6,-1)$.', r'$y=-\frac{1}{3}x+1$', same(ps(Q(-1,3),(6,-1)),1-x/3))
P(r'Write in slope-intercept form: the line through $(1,4)$ and $(3,10)$.', r'$y=3x+1$', same(lin((1,4),(3,10)),3*x+1))
P(r'Write in slope-intercept form: the line through $(-2,9)$ and $(4,-3)$.', r'$y=-2x+5$', same(lin((-2,9),(4,-3)),-2*x+5))
P(r'Write the equation of the horizontal line through $(5,-8)$.', r'$y=-8$', same(ps(0,(5,-8)),-8))
P(r'Write the equation of the line through $(-2,1)$ and $(-2,7)$.', r'$x=-2$', on('x=-2',(-2,1),(-2,7)))
P(r'Write in standard form: $y=-5x+3$.', r'$5x+y=3$', same(fy('5x+y=3'),rd('-5x+3')))
P(r'Write in standard form: slope $\frac{3}{4}$ through $(4,-2)$.', r'$3x-4y=20$', same(fy('3x-4y=20'),ps(Q(3,4),(4,-2))))
M(r'Farah wants the line through $(4,1)$ with slope 3 and writes $y-4=3(x-1)$. What went wrong? Write the correct equation in slope-intercept form.', r'Farah switched $x_1$ and $y_1$. $y-1=3(x-4)$, so $y=3x-11$.', same(ps(3,(4,1)),3*x-11))
W(r'Water freezes at $0\degree$C, which is $32\degree$F. It boils at $100\degree$C, which is $212\degree$F. Use the points $(0,32)$ and $(100,212)$ to write $F$ in terms of $C$.', r'$F=\frac{9}{5}C+32$', same(lin((0,32),(100,212)),9*x/5+32))
W(r'A plant is 5 cm tall on day 4 and 8 cm tall on day 10. It grows at a constant rate. Write an equation for its height $h$ on day $d$. How tall was it on day 0?', r'$h=\frac{1}{2}d+3$; 3 cm', same(lin((4,5),(10,8)),x/2+3))
X(r'Write in point-slope form: slope 6 through $(1,-2)$.', r'$y+2=6(x-1)$', same(fy('y+2=6(x-1)'),ps(6,(1,-2))))
X(r'Write in slope-intercept form: the line through $(1,1)$ and $(3,9)$.', r'$y=4x-3$', same(lin((1,1),(3,9)),4*x-3))
X(r'Write in standard form: $y=\frac{1}{2}x+3$.', r'$x-2y=-6$', same(fy('x-2y=-6'),x/2+3))

T('02-013',split=3)
R(r'\textbf{Parallel:} equal slopes, different lines. \; \textbf{Perpendicular:} negative reciprocal slopes, $m_1\cdot m_2=-1$. Flip the fraction and change the sign.')
F(r'Write the equation of the line through $(6,1)$ perpendicular to $y=-3x+2$.', [
 (r'\text{given slope: }\blk', r'Read the coefficient of $x$.'),
 (r'm=\dfrac{1}{\blk}'+STR, r'Flip and change the sign.'),
 (r'y-1=\dfrac{1}{3}(x-\blk)', r'Point-slope form with $(6,1)$.'),
 (r'y=\dfrac{1}{3}x-\blk', r'Distribute. Add 1.')], ['$-3$','3','6','1'])
def rel(e1,e2): a,b=fy(e1).diff(x),fy(e2).diff(x); return 'parallel' if a==b else 'perpendicular' if a*b==-1 else 'neither'
P(r'Find the slope of a line parallel to $y=8x-3$.', r'8', fy('y=8x-3').diff(x)==8)
P(r'Find the slope of a line perpendicular to $y=8x-3$.', r'$-\frac{1}{8}$', fy('y=8x-3').diff(x)*Rational(-1,8)==-1)
P(r'Find the slope of a line perpendicular to $y=-\frac{4}{9}x+1$.', r'$\frac{9}{4}$', fy(r'y=-\frac{4}{9}x+1').diff(x)*Rational(9,4)==-1)
P(r'Find the slope of a line parallel to $6x+3y=5$.', r'$-2$', fy('6x+3y=5').diff(x)==-2)
P(r'Are $y=3x+2$ and $y=-3x+2$ parallel, perpendicular, or neither?', r'neither', rel('y=3x+2','y=-3x+2')=='neither')
P(r'Are $y=\frac{2}{5}x$ and $5x+2y=8$ parallel, perpendicular, or neither?', r'perpendicular', rel(r'y=\frac{2}{5}x','5x+2y=8')=='perpendicular')
P(r'Are $x=4$ and $x=-1$ parallel, perpendicular, or neither?', r'parallel (both are vertical)', 'hand: two different vertical lines')
P(r'Write the equation of the line through $(2,3)$ parallel to $y=5x-1$.', r'$y=5x-7$', same(ps(5,(2,3)),5*x-7))
P(r'Write the equation of the line through $(2,3)$ perpendicular to $y=2x+9$.', r'$y=-\frac{1}{2}x+4$', same(ps(Q(-1,2),(2,3)),4-x/2) and rel('y=2x+9',r'y=-\frac{1}{2}x+4')=='perpendicular')
P(r'Find $k$ so that $y=kx-3$ is perpendicular to $4x+y=8$.', r'$k=\frac{1}{4}$', fy('4x+y=8').diff(x)*Rational(1,4)==-1)
M(r'Tomas says that a line perpendicular to $y=4x+1$ has slope $-4$. What went wrong? Write the correct answer.', r'Tomas changed the sign but did not flip. The slope is $-\frac{1}{4}$, because $4\cdot\left(-\frac{1}{4}\right)=-1$.', 4*Q(-1,4)==-1 and 4*-4!=-1)
W(r'On a map, one street goes through $(0,0)$ and $(4,3)$. Another goes through $(4,3)$ and $(1,7)$. Do the streets meet at a right angle? Use the slopes.', r'yes; $\frac{3}{4}\cdot\left(-\frac{4}{3}\right)=-1$', slope((0,0),(4,3))*slope((4,3),(1,7))==-1)
W(r'A farmer plants a row of corn along $y=\frac{1}{2}x+1$. The next row is parallel and passes through $(4,6)$. Write its equation.', r'$y=\frac{1}{2}x+4$', same(ps(Q(1,2),(4,6)),x/2+4))
X(r'Find the slope of a line perpendicular to $y=\frac{5}{3}x-2$.', r'$-\frac{3}{5}$', Q(5,3)*Q(-3,5)==-1)
X(r'Write the line through $(1,2)$ parallel to $y=-4x$.', r'$y=-4x+6$', same(ps(-4,(1,2)),6-4*x))
X(r'Are $y=6x$ and $y=\frac{1}{6}x$ parallel, perpendicular, or neither?', r'neither', rel('y=6x',r'y=\frac{1}{6}x')=='neither')

T('02-014',split=4)
R(r'Distance: $d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}$. \; Midpoint: $M=\left(\frac{x_1+x_2}{2},\frac{y_1+y_2}{2}\right)$, the average of the $x$\textquotesingle s and the average of the $y$\textquotesingle s.')
F(r'Find the distance between $(-2,1)$ and $(10,6)$.', [
 (r'10-(-2)=\blk', r'Across.'),
 (r'6-1=\blk', r'Up.'),
 (r'd=\sqrt{12^2+5^2}=\sqrt{\blk+\blk}', r'Square each one. Then add.'),
 (r'd=\sqrt{169}=\blk', r'Take the square root.')], ['12','5','144','25','13'])
def ds(p,q): return sp.sqrt((q[0]-p[0])**2+(q[1]-p[1])**2)
def md(p,q): return (Q(p[0]+q[0],2),Q(p[1]+q[1],2))
P(r'Which quadrant contains $(9,-4)$?', r'Quadrant IV', 9>0>-4)
P(r'Where is $(0,11)$?', r'on the $y$-axis', 'hand: x=0')
P(r'Find the distance between $(1,3)$ and $(9,18)$.', r'17', ds((1,3),(9,18))==17)
P(r'Find the distance between $(-1,6)$ and $(5,-2)$.', r'10', ds((-1,6),(5,-2))==10)
P(r'Find the distance between $(0,2)$ and $(3,5)$. Simplify.', r'$3\sqrt2$', ds((0,2),(3,5))==3*sp.sqrt(2))
P(r'Find the midpoint of $(4,1)$ and $(10,7)$.', r'$(7,4)$', md((4,1),(10,7))==(7,4))
P(r'Find the midpoint of $(-5,6)$ and $(2,-2)$.', r'$\left(-\frac{3}{2},2\right)$', md((-5,6),(2,-2))==(Q(-3,2),2))
P(r'One endpoint is $(3,-2)$. The midpoint is $(5,2)$. Find the other endpoint.', r'$(7,6)$', md((3,-2),(7,6))==(5,2))
P(r'Find the intercepts of $5x-2y=20$.\\[42pt]\hspace*{1.9em}Find the intercepts of $y=x^2-16$.', r'$(4,0)$, $(0,-10)$; $(4,0)$, $(-4,0)$, $(0,-16)$', cuts('5x-2y=20')==([4],[-10]) and cuts('y=x^2-16')==([-4,4],[-16]))
P(r'Fill in the table for $y=x^2-3$. Graph the curve.\\[4pt]\hspace*{1.9em}\renewcommand{\arraystretch}{1.3}\begin{tabular}{|c|c|c|c|c|c|}\hline $x$&$-2$&$-1$&0&1&2\\\hline $y$&\hspace{14pt}&\hspace{14pt}&\hspace{14pt}&\hspace{14pt}&\hspace{14pt}\\\hline\end{tabular}\\[5pt]\hspace*{1.9em}\grid[.29]{6}', r'$y=1,-2,-3,-2,1$; a U shape', [ev('x^2-3',i) for i in range(-2,3)]==[1,-2,-3,-2,1])
M(r'Yusuf finds the midpoint of $(2,3)$ and $(8,11)$ like this: \; $\left(\dfrac{8-2}{2},\dfrac{11-3}{2}\right)=(3,4)$. What went wrong? Write the correct answer.', r'Add the coordinates. Do not subtract. $\left(\frac{2+8}{2},\frac{3+11}{2}\right)=(5,7)$', md((2,3),(8,11))==(5,7))
W(r'On a map in miles, a hospital is at $(1,2)$ and a helicopter is at $(10,14)$. How far does the helicopter fly in a straight line to the hospital?', r'15 miles', ds((1,2),(10,14))==15)
W(r'A cell tower goes halfway between two towns at $(-4,3)$ and $(8,9)$. Where is the tower?', r'$(2,6)$', md((-4,3),(8,9))==(2,6))
X(r'Find the distance between $(0,0)$ and $(9,12)$.', r'15', ds((0,0),(9,12))==15)
X(r'Find the midpoint of $(-6,1)$ and $(4,9)$.', r'$(-1,5)$', md((-6,1),(4,9))==(-1,5))
X(r'Find the intercepts of $y=x^2-1$.', r'$(1,0)$, $(-1,0)$ and $(0,-1)$', cuts('y=x^2-1')==([-1,1],[-1]))

T('02-015',split=3)
R(r'Function: one input gives \textbf{one} output. \; To find $f(a)$, replace every $x$ with $(a)$. \; If the output is given, set the rule equal to it and solve for $x$.')
F(r'$f(x)=2x^2-5x$. Find $f(-3)$.', [
 (r'f(-3)=2(\blk)^2-5(\blk)', r'Replace both $x$\textquotesingle s. Keep the parentheses.'),
 (r'f(-3)=2(\blk)+\blk', r'Square first. $-5$ times $-3$ is positive.'),
 (r'f(-3)=\blk', r'Multiply. Then add.')], ['$-3$','$-3$','9','15','33'])
def isf(p): return len({a for a,b in p})==len(set(p))
P(r'Is $\{(2,5),(3,5),(4,9)\}$ a function?', r'yes', isf([(2,5),(3,5),(4,9)]))
P(r'Is $\{(6,1),(0,2),(6,4)\}$ a function?', r'no; the input 6 has two outputs', not isf([(6,1),(0,2),(6,4)]))
P(r'$f(x)=7x-4$. Find $f(5)$.', r'31', ev('7x-4',5)==31)
P(r'$g(x)=x^2+3x$. Find $g(-4)$.', r'4', ev('x^2+3x',-4)==4)
P(r'Is this graph a function? Explain.\\[3pt]\hspace*{1.9em}'+gr(5,r'\draw[very thick] plot[domain=-3:3,samples=60] ({\x*\x-4},\x);',.27), r'no; a vertical line can meet it twice, such as at $(0,2)$ and $(0,-2)$', 2**2-4==(-2)**2-4==0)
P(r'$h(x)=6-x^2$. Find $h(-2)$.', r'2', ev('6-x^2',-2)==2)
P(r'$f(x)=5x+1$. Find $f(a+3)$.', r'$5a+16$', same(ev('5x+1','a+3'),rd('5a+16')))
P(r'$f(x)=x^2+4x$. Find $f(a-2)$.', r'$a^2-4$', same(ev('x^2+4x','a-2'),rd('a^2-4')))
P(r'$f(x)=4x-9$. Solve $f(x)=15$.', r'$x=6$', sols('4x-9=15')==[6])
P(r'$h(x)=x^2-3$. Solve $h(x)=33$.', r'$x=6$ or $x=-6$', sols('x^2-3=33')==[-6,6])
M(r'$f(x)=3x+4$. Lena says that $f(2)$ means $f$ times 2, so $f(2)=6x+8$. What went wrong? Write the correct answer.', r'$f(2)$ means: put 2 in for $x$. $f(2)=3(2)+4=10$', ev('3x+4',2)==10)
W(r'In one mine, the rock temperature at a depth of $d$ kilometers is $T(d)=25d+15$ degrees Celsius. Find $T(3)$. Solve $T(d)=140$.', r'$T(3)=90$; $d=5$ km', ev('25x+15',3)==90 and sols('25x+15=140')==[5])
W(r'A dropped stone falls $d(t)=4.9t^2$ meters in $t$ seconds. Find $d(2)$. How long does it take to fall 122.5 meters?', r'19.6 m; 5 seconds', ev('4.9x^2',2)==Rational(196,10) and max(sols('4.9x^2=122.5'))==5)
X(r'$f(x)=9-2x$. Find $f(-5)$.', r'19', ev('9-2x',-5)==19)
X(r'$g(x)=6x+5$. Solve $g(x)=47$.', r'$x=7$', sols('6x+5=47')==[7])
X(r'Is $\{(3,1),(4,1),(3,8)\}$ a function?', r'no', not isf([(3,1),(4,1),(3,8)]))

T('02-016',split=4)
R(r'Domain: all the inputs you may use. Leave out inputs that divide by zero or put a negative number under a square root. \; Range: all the outputs you get. \; Bracket: include the end. Parenthesis: leave it out.')
F(r'Find the domain of $f(x)=\dfrac{\sqrt{3x+12}}{x-2}$.', [
 (r'3x+12\geq\blk', r'Under a square root must be 0 or more.'),
 (r'x\geq\blk', r'Subtract 12. Divide by 3.'),
 (r'x\neq\blk', r'The denominator must not be 0.'),
 (r'{}[\blk,2)\cup(\blk,\infty)', r'Both rules at the same time.')], ['0','$-4$','2','$-4$','2'])
P(r'Write $x\leq-2$ in interval notation.', r'$(-\infty,-2]$', (x<=-2).as_set()==I(-oo,-2))
P(r'Write $-5<x\leq1$ in interval notation.', r'$(-5,1]$', sp.And(x>-5,x<=1).as_set()==Il(-5,1))
P(r'Find the domain of $f(x)=8-3x$.', r'$(-\infty,\infty)$', dom('8-3x')==S.Reals)
P(r'Find the domain of $f(x)=\dfrac{5}{x-7}$.', r'$(-\infty,7)\cup(7,\infty)$', dom(r'\dfrac{5}{x-7}')==S.Reals-sp.FiniteSet(7))
P(r'Find the domain of $f(x)=\dfrac{x}{x^2-36}$.', r'$(-\infty,-6)\cup(-6,6)\cup(6,\infty)$', dom(r'\dfrac{x}{x^2-36}')==S.Reals-sp.FiniteSet(-6,6))
P(r'Find the domain of $f(x)=\sqrt{x+9}$.', r'$[-9,\infty)$', dom(r'\sqrt{x+9}')==I(-9,oo))
P(r'Find the domain of $f(x)=\sqrt{12-4x}$.', r'$(-\infty,3]$', dom(r'\sqrt{12-4x}')==I(-oo,3))
P(r'Find the range of $f(x)=x^2+5$.', r'$[5,\infty)$', rng('x^2+5')==I(5,oo))
P(r'Find the range of $f(x)=4-|x|$.\\[45pt]\hspace*{1.9em}Find the domain and range of $f(x)=\sqrt{x-6}+1$.', r'$(-\infty,4]$; D: $[6,\infty)$, R: $[1,\infty)$', max(ev('4-|x|',i) for i in range(-9,10))==4 and dom(r'\sqrt{x-6}+1')==I(6,oo) and ev(r'\sqrt{x-6}+1',6)==1)
P(r'Find the domain and range.\\[3pt]\hspace*{1.9em}'+gr(6,cv(r'\x+2',-5,3)+dot((-5,-3))+odot((3,5)),.31), r'D: $[-5,3)$; R: $[-3,5)$', -5+2==-3 and 3+2==5)
M(r'Chidi says that the domain of $f(x)=\sqrt{x+6}$ is $[6,\infty)$. What went wrong? Write the correct answer.', r'Solve $x+6\geq0$. This gives $x\geq-6$, so the domain is $[-6,\infty)$.', dom(r'\sqrt{x+6}')==I(-6,oo))
W(r'A candle is 12 cm tall. It burns 2 cm each hour until it is gone. $H(t)=12-2t$. Find the domain and the range.', r'D: $[0,6]$ hours; R: $[0,12]$ cm', sols('12-2t=0','t')==[6] and ev('12-2x',0)==12)
W(r'A phone starts at 20\% and gains 2\% each minute until it is full. $C(t)=2t+20$. Find the domain and the range.', r'D: $[0,40]$ minutes; R: $[20,100]$ percent', sols('2t+20=100','t')==[40] and ev('2x+20',0)==20)
X(r'Find the domain of $f(x)=\frac{3}{x+8}$.', r'$(-\infty,-8)\cup(-8,\infty)$', dom(r'\frac{3}{x+8}')==S.Reals-sp.FiniteSet(-8))
X(r'Find the domain of $f(x)=\sqrt{x-10}$.', r'$[10,\infty)$', dom(r'\sqrt{x-10}')==I(10,oo))
X(r'Find the range of $f(x)=x^2-2$.', r'$[-2,\infty)$', rng('x^2-2')==I(-2,oo))

T('02-017',split=3)
R(r'Average rate of change from $x=a$ to $x=b$: \; $\rule[-13pt]{0pt}{31pt}\dfrac{f(b)-f(a)}{b-a}$. \; Increasing: the graph goes up from left to right. Decreasing: it goes down. Name the $x$-values.')
F(r'Find the average rate of change of $f(x)=x^2-2x$ from $x=1$ to $x=5$.', [
 (r'f(5)=25-10=\blk', r'Output at the end.'),
 (r'f(1)=1-2=\blk', r'Output at the start.'),
 (r'\dfrac{15-(-1)}{5-\blk}=\dfrac{16}{\blk}'+STR, r'Change in $y$ over change in $x$.'),
 (r'\blk', r'Divide.')], ['15','$-1$','1','4','4'])
P(r'$f(x)=7x+3$. Find the average rate of change from $x=0$ to $x=2$.', r'7', arc('7x+3',0,2)==7)
P(r'$f(x)=x^2$. Find the average rate of change from $x=3$ to $x=5$.', r'8', arc('x^2',3,5)==8)
P(r'$f(x)=x^2+x$. Find the average rate of change from $x=-4$ to $x=1$.', r'$-2$', arc('x^2+x',-4,1)==-2)
P(r'$f(x)=\sqrt{x}$. Find the average rate of change from $x=9$ to $x=25$.', r'$\frac{1}{8}$', arc(r'\sqrt{x}',9,25)==Rational(1,8))
P(r'Use the table to find the average rate of change from $x=1$ to $x=5$.\\[3pt]\hspace*{1.9em}$\begin{array}{c|ccc}x&1&3&5\\\hline f(x)&9&4&-3\end{array}$', r'$-3$', Q(-3-9,5-1)==-3)
P(r'$f(x)=x^2+3x$. Find the average rate of change from $x=2$ to $x=2+h$.', r'$h+7$', same((ev('x^2+3x','2+h')-ev('x^2+3x',2))/rd('h'),rd('h+7')))
P(r'Is $f(x)=1-4x$ increasing or decreasing?\\[30pt]\hspace*{1.9em}Find the minimum value of $f(x)=(x-6)^2+3$.', r'decreasing; 3, at $x=6$', rd('1-4x').diff(x)<0 and ev('(x-6)^2+3',6)==3 and rng('(x-6)^2+3')==I(3,oo))
P(r'$f(x)=-(x+1)^2+4$. Where is $f$ increasing? Decreasing?', r'increasing $(-\infty,-1)$; decreasing $(-1,\infty)$', solve(rd('-(x+1)^2+4').diff(x),x)==[-1] and rd('-(x+1)^2+4').diff(x).subs(x,-2)>0)
P(r'Where is this graph increasing? Decreasing?\\[3pt]\hspace*{1.9em}'+gr(5,cv(r'(\x*\x*\x-12*\x)/8',-4.4,4.4)+dot((-2,2),(2,-2)),.3), r'increasing $(-\infty,-2)$ and $(2,\infty)$; decreasing $(-2,2)$', solve(((x**3-12*x)/8).diff(x),x)==[-2,2])
P(r'Use the graph in problem 9. Give the local maximum and the local minimum, and where each one happens.', r'local maximum 2 at $x=-2$; local minimum $-2$ at $x=2$', [((x**3-12*x)/8).subs(x,v) for v in(-2,2)]==[2,-2])
M(r'Sofia says that $f(x)=(x-3)^2+2$ is decreasing on $(-\infty,2)$, because the lowest point has $y=2$. What went wrong? Write the correct answer.', r'Use the $x$-value of the lowest point, not the $y$-value. The lowest point is $(3,2)$. $f$ is decreasing on $(-\infty,3)$.', solve(rd('(x-3)^2+2').diff(x),x)==[3])
W(r'A dropped ball falls $d(t)=16t^2$ feet in $t$ seconds. Find its average speed from $t=1$ to $t=3$.', r'64 feet per second', arc('16x^2',1,3)==64)
W(r'After heavy rain, a river is 2.4 m deep at 6:00 a.m. and 3.9 m deep at noon. Find the average rate of change. Give the units.', r'0.25 meter per hour', near((3.9-2.4)/(12-6),.25))
X(r'$f(x)=x^2$. Find the average rate of change from $x=1$ to $x=6$.', r'7', arc('x^2',1,6)==7)
X(r'Find the maximum value of $f(x)=-(x-4)^2+7$.', r'7, at $x=4$', rng('-(x-4)^2+7')==I(-oo,7) and ev('-(x-4)^2+7',4)==7)
X(r'Where is $f(x)=x^2+3$ increasing?', r'$(0,\infty)$', solve(rd('x^2+3').diff(x),x)==[0])

T('02-018',split=3)
R(r'$(f\circ g)(x)=f(g(x))$. Work from the inside out: do $g$ first, then $f$. To find the rule, replace every $x$ in $f$ with $(g(x))$.')
F(r'$f(x)=3x+1$ and $g(x)=x^2-2$. Find $f(g(x))$.', [
 (r'f(g(x))=3(x^2-\blk)+1', r'Put $g(x)$ in place of $x$ in $f$.'),
 (r'=3x^2-\blk+1', r'Distribute the 3.'),
 (r'=3x^2-\blk', r'Combine like terms.'),
 (r'g(2)=2, \quad f(2)=\blk', r'Check with $x=2$: $3(2)^2-5=7$')], ['2','6','5','7'])
def co(f,g,v=None): h=rd(f).subs(x,rd(g)); return expand(h) if v is None else h.subs(x,v)
P(r'$f(x)=x-5$, \; $g(x)=4x$. Find $f(g(3))$.', r'7', co('x-5','4x',3)==7)
P(r'$f(x)=x-5$, \; $g(x)=4x$. Find $g(f(3))$.', r'$-8$', co('4x','x-5',3)==-8)
P(r'$f(x)=x^2+1$, \; $g(x)=x-2$. Find $(f\circ g)(6)$.', r'17', co('x^2+1','x-2',6)==17)
P(r'$f(x)=3x-4$. Find $f(f(3))$.', r'11', co('3x-4','3x-4',3)==11)
P(r'Use the table to find $f(g(1))$ and $g(f(3))$.\\[3pt]\hspace*{1.9em}$\begin{array}{c|cccc}x&1&2&3&4\\\hline f(x)&8&5&4&0\\ g(x)&3&1&2&7\end{array}$', r'4; 7', (lambda f,g:(f[g[1]],g[f[3]]))({1:8,2:5,3:4,4:0},{1:3,2:1,3:2,4:7})==(4,7))
P(r'$f(x)=2x+3$, \; $g(x)=5x$. Find $g(f(x))$.', r'$10x+15$', same(co('5x','2x+3'),10*x+15))
P(r'$f(x)=6x-1$, \; $g(x)=x+2$. Find $f(g(x))$.', r'$6x+11$', same(co('6x-1','x+2'),6*x+11))
P(r'$f(x)=x^2-x$, \; $g(x)=x+3$. Find $f(g(x))$.', r'$x^2+5x+6$', same(co('x^2-x','x+3'),x**2+5*x+6))
P(r'Write $h(x)=(7x+2)^5$ as $f(g(x))$.', r'$g(x)=7x+2$, $f(x)=x^5$', same(co('x^5','7x+2'),rd('(7x+2)^5')))
P(r'Write $h(x)=\sqrt{x}-8$ as $f(g(x))$.', r'$g(x)=\sqrt{x}$, $f(x)=x-8$', same(co('x-8',r'\sqrt{x}'),rd(r'\sqrt{x}-8')))
M(r'$f(x)=x^2$ and $g(x)=x+4$. Arjun says that $f(g(x))=x^2+4$. What went wrong? Write the correct answer.', r'Arjun found $g(f(x))$. $f$ squares all of $x+4$: $(x+4)^2=x^2+8x+16$.', same(co('x^2','x+4'),x**2+8*x+16) and same(co('x+4','x^2'),x**2+4))
W(r'A coat costs \$60. You have \$10 off, $g(x)=x-10$, and 20\% off, $f(x)=0.8x$. Find $f(g(60))$ and $g(f(60))$. Which order costs less?', r'\$40; \$38. Take 20\% off first, then \$10 off.', co('0.8x','x-10',60)==40 and co('x-10','0.8x',60)==38)
W(r'$C(F)=\frac{5}{9}(F-32)$ changes Fahrenheit to Celsius. $K(C)=C+273$ changes Celsius to kelvins. Find $K(C(77))$.', r'$25+273=298$ kelvins', co('x+273',r'\frac{5}{9}(x-32)',77)==298)
X(r'$f(x)=x+6$, \; $g(x)=x^2$. Find $f(g(3))$.', r'15', co('x+6','x^2',3)==15)
X(r'$f(x)=2x$, \; $g(x)=x-7$. Find $f(g(x))$.', r'$2x-14$', same(co('2x','x-7'),2*x-14))
X(r'Write $h(x)=\sqrt{x-3}$ as $f(g(x))$.', r'$g(x)=x-3$, $f(x)=\sqrt{x}$', same(co(r'\sqrt{x}','x-3'),rd(r'\sqrt{x-3}')))

T('02-019',split=4)
R(r'\textbf{Outside} the function: up or down, the way it looks. \; \textbf{Inside} with $x$: left or right, the \textbf{opposite} of the sign. \; A minus sign in front reflects over the $x$-axis. A number in front stretches or compresses.')
F(r'Describe $g(x)=-(x+2)^2+5$ from $f(x)=x^2$.', [
 (r'(x+2)^2:\;\text{left }\blk', r'Inside: go the opposite way.'),
 (r'-:\;\text{reflect over the }\blk\text{-axis}', r'The minus sign is in front.'),
 (r'+5:\;\text{up }\blk', r'Outside.'),
 (r'\text{vertex }(\blk,\blk)', r'$(0,0)\to(-2,0)\to(-2,5)$')], ['2','$x$','5','$-2$','5'])
def tr(new,old,a,h,k): return same(rd(new),a*rd(old).subs(x,x-h)+k)   # new = a old(x-h)+k
P(r'Describe $y=x^2-7$ from $y=x^2$.', r'down 7', tr('x^2-7','x^2',1,0,-7))
P(r'Describe $y=(x-9)^2$ from $y=x^2$.', r'right 9', tr('(x-9)^2','x^2',1,9,0))
P(r'Describe $y=|x+1|$ from $y=|x|$.', r'left 1', tr('|x+1|','|x|',1,-1,0))
P(r'Describe $y=5\sqrt{x}$ from $y=\sqrt{x}$.', r'stretch vertically by 5', tr(r'5\sqrt{x}',r'\sqrt{x}',5,0,0))
P(r'Describe $y=-|x|$ from $y=|x|$.', r'reflect over the $x$-axis', tr('-|x|','|x|',-1,0,0))
P(r'Describe $y=2(x-3)^2+4$ from $y=x^2$. Find the vertex.', r'right 3, stretch by 2, up 4; $(3,4)$', tr('2(x-3)^2+4','x^2',2,3,4))
P(r'Move $y=\sqrt{x}$ left 2 and up 7. Write the equation.', r'$y=\sqrt{x+2}+7$', tr(r'\sqrt{x+2}+7',r'\sqrt{x}',1,-2,7))
P(r'$(4,-3)$ is on $y=f(x)$. Where does it go on $y=3f(x-2)+1$?', r'$(6,-8)$', (4+2,3*-3+1)==(6,-8))
P(r'Graph $y=(x-2)^2-5$. Label the vertex.'+GRID, r'opens up, vertex $(2,-5)$, through $(0,-1)$ and $(4,-1)$', on('y=(x-2)^2-5',(2,-5),(0,-1),(4,-1)))
P(r'Graph $y=-|x+1|+4$. Label the vertex.'+GRID, r'opens down, vertex $(-1,4)$, through $(-5,0)$ and $(3,0)$', on('y=-|x+1|+4',(-1,4),(-5,0),(3,0)))
M(r'Bella says that $y=\sqrt{x-4}$ is $y=\sqrt{x}$ moved left 4. What went wrong? Write the correct answer.', r'The $-4$ is inside, so go the opposite way: right 4. The graph starts at $(4,0)$.', tr(r'\sqrt{x-4}',r'\sqrt{x}',1,4,0))
W(r'Water from a fountain follows $y=-(x-3)^2+9$, in feet. How high does it go? It starts at $x=0$. Where does it land?', r'9 feet; at $x=6$ feet', rng('-(x-3)^2+9')==I(-oo,9) and cuts('y=-(x-3)^2+9')[0]==[0,6])
W(r'$y=f(t)$ is the temperature in one city $t$ hours after midnight. In another city, every temperature comes 2 hours later and is 5 degrees lower. Write its rule.', r'$y=f(t-2)-5$', 'hand: 2 hours later is right 2; 5 lower is down 5')
X(r'Describe $y=x^2+9$ from $y=x^2$.', r'up 9', tr('x^2+9','x^2',1,0,9))
X(r'Find the vertex of $y=(x+5)^2-8$.', r'$(-5,-8)$', tr('(x+5)^2-8','x^2',1,-5,-8))
X(r'Move $y=|x|$ right 6 and down 1. Write the equation.', r'$y=|x-6|-1$', tr('|x-6|-1','|x|',1,6,-1))

T('02-020',split=4)
R(r'$y=a|x-h|+k$ has vertex $(h,k)$. \; $a>0$: opens up. $a<0$: opens down. \; $x$-intercepts: put $y=0$, get the bars alone, then solve two equations.')
F(r'Write the function with vertex $(2,-3)$ that goes through $(4,5)$.', [
 (r'y=a|x-\blk|-\blk', r'Put in the vertex.'),
 (r'5=a|4-2|-3', r'Put in the point $(4,5)$.'),
 (r'\blk=2a \;\longrightarrow\; a=\blk', r'Add 3. Divide by 2.'),
 (r'y=4|x-2|-3', r'Put in $a$.')], ['2','3','8','4'])
P(r'Find the vertex of $y=|x-7|$.', r'$(7,0)$', tr('|x-7|','|x|',1,7,0))
P(r'Find the vertex of $y=-3|x+2|+5$. Does it open up or down?', r'$(-2,5)$; down', tr('-3|x+2|+5','|x|',-3,-2,5))
P(r'Find the range of $y=|x+1|-6$.', r'$[-6,\infty)$', tr('|x+1|-6','|x|',1,-1,-6))
P(r'$f(x)=2|x-5|$. Find $f(1)$.', r'8', ev('2|x-5|',1)==8)
P(r'Find the $x$-intercepts of $y=|x-1|-5$.', r'$(6,0)$ and $(-4,0)$', cuts('y=|x-1|-5')[0]==[-4,6])
P(r'Find all intercepts of $f(x)=3|x+2|-12$.', r'$(2,0)$, $(-6,0)$ and $(0,-6)$', cuts('y=3|x+2|-12')==([-6,2],[-6]))
P(r'Find the $x$-intercepts of $y=|x-3|+4$.', r'none', cuts('y=|x-3|+4')[0]==[])
P(r'Write the function with vertex $(1,6)$ that goes through $(4,0)$.', r'$y=-2|x-1|+6$', on('y=-2|x-1|+6',(1,6),(4,0)))
P(r'Graph $y=|x+1|-4$. Label the vertex.'+GRID, r'opens up, vertex $(-1,-4)$, through $(3,0)$ and $(-5,0)$', on('y=|x+1|-4',(-1,-4),(3,0),(-5,0)))
P(r'Graph $y=-2|x-2|+4$. Label the vertex.'+GRID, r'opens down, vertex $(2,4)$, through $(0,0)$ and $(4,0)$', on('y=-2|x-2|+4',(2,4),(0,0),(4,0)))
M(r'Kwame says that the range of $y=-|x-2|+6$ is $[6,\infty)$. What went wrong? Write the correct answer.', r'$a=-1$, so the graph opens down. 6 is the largest output. The range is $(-\infty,6]$.', max(ev('-|x-2|+6',i) for i in range(-9,14))==6)
W(r'The top of a roof follows $y=-\frac{1}{2}|x-10|+9$, in meters. One wall is at $x=0$. How high is the peak? How high is the roof at the wall?', r'9 m; 4 m', ev(r'-\frac{1}{2}|x-10|+9',10)==9 and ev(r'-\frac{1}{2}|x-10|+9',0)==4)
W(r'A train passes a station. Its distance from the station after $t$ hours is $d=60|t-2|$ miles. When is it at the station? When is it 90 miles away?', r'at 2 hours; at 0.5 hour and 3.5 hours', sols('60|t-2|=0','t')==[2] and sols('60|t-2|=90','t')==[Q(1,2),Q(7,2)])
X(r'Find the vertex of $y=|x+9|-2$.', r'$(-9,-2)$', tr('|x+9|-2','|x|',1,-9,-2))
X(r'Find the range of $y=-|x|+3$.', r'$(-\infty,3]$', max(ev('-|x|+3',i) for i in range(-9,10))==3)
X(r'Find the $x$-intercepts of $y=2|x|-10$.', r'$(5,0)$ and $(-5,0)$', cuts('y=2|x|-10')[0]==[-5,5])

T('02-021',split=3)
R(r'If $f(a)=b$, then $f^{-1}(b)=a$. \; To find the inverse: write $y=f(x)$, swap $x$ and $y$, solve for $y$. \; $f$ and $g$ are inverses when $f(g(x))=x$ and $g(f(x))=x$.')
F(r'Find the inverse of $f(x)=5x-8$.', [
 (r'x=\blk y-8', r'Swap $x$ and $y$.'),
 (r'x+\blk=5y', r'Add 8 to both sides.'),
 (r'f^{-1}(x)=\dfrac{x+8}{\blk}'+STR, r'Divide by 5.'),
 (r'f(3)=7, \quad f^{-1}(7)=\blk', r'Check with one number.')], ['5','8','5','3'])
xp=symbols('x',positive=True)
def cb(s): return rd(re.sub(r'\\sqrt\[3\]\{([^{}]*)\}',r'(\1)^{\\frac{1}{3}}',s))
def inv(k,f,ans,note='',): k(f'Find the inverse of $f(x)={f}${note}.',f'$f^{{-1}}(x)={ans}$',same(cb(f).subs(x,cb(ans)),x) and same(simplify(cb(ans).subs(x,cb(f)).subs(x,xp)),xp))
P(r'$f(6)=-1$. Find $f^{-1}(-1)$.', r'6', {b:a for a,b in[(6,-1)]}[-1]==6)
P(r'Find the inverse of $\{(2,9),(3,-4),(8,0)\}$.', r'$\{(9,2),(-4,3),(0,8)\}$', [(b,a) for a,b in[(2,9),(3,-4),(8,0)]]==[(9,2),(-4,3),(0,8)])
inv(P,r'x+11',r'x-11')
inv(P,r'\dfrac{x}{7}',r'7x')
inv(P,r'6x-5',r'\dfrac{x+5}{6}')
inv(P,r'4-\dfrac{x}{2}',r'8-2x')
inv(P,r'x^3+4',r'\sqrt[3]{x-4}')
inv(P,r'\dfrac{5}{x-2}',r'\dfrac{5}{x}+2')
P(r'Are $f(x)=4x-12$ and $g(x)=\dfrac{x}{4}+3$ inverses? Check both ways.', r'yes; $f(g(x))=x+12-12=x$ and $g(f(x))=x-3+3=x$', same(co('4x-12',r'\frac{x}{4}+3'),x) and same(co(r'\frac{x}{4}+3','4x-12'),x))
inv(P,r'x^2-9',r'\sqrt{x+9}',r' with domain $x\geq0$')
M(r'Zara finds the inverse of $f(x)=2x+10$ and writes $f^{-1}(x)=\dfrac{x}{2}-10$. What went wrong? Write the correct answer.', r'After the swap, $x=2y+10$. Subtract 10 first, then divide all of $x-10$ by 2: $f^{-1}(x)=\frac{x-10}{2}=\frac{x}{2}-5$.', same(co('2x+10',r'\frac{x}{2}-5'),x) and not same(co('2x+10',r'\frac{x}{2}-10'),x))
W(r'In 1897, Amos Dolbear gave a rule for crickets: $T=\frac{n}{4}+40$. $n$ is chirps per minute. $T$ is the temperature in $\degree$F. Solve for $n$. How many chirps per minute at $70\degree$F?', r'$n=4(T-40)$; 120 chirps', sols(r'70=\frac{n}{4}+40','n')==[120])
W(r'$f(x)=1.6x$ changes miles to kilometers (a close estimate). Write $f^{-1}(x)$. What does it do? Change 40 kilometers to miles.', r'$f^{-1}(x)=\frac{x}{1.6}$; it changes kilometers to miles; 25 miles', sols('1.6x=40')==[25])
X(r'$f(4)=10$. Find $f^{-1}(10)$.', r'4', {10:4}[10]==4)
inv(X,r'3x+12',r'\dfrac{x-12}{3}')
inv(X,r'x^3-7',r'\sqrt[3]{x+7}')

T('02-022',split=3)
R(r'$f(x)=mx+b$. \; $m$ is the slope. $b=f(0)$ is the starting value. \; $m>0$: increasing. $m<0$: decreasing. \; Zero: the input that makes the output 0.')
F(r'$f$ is linear, $f(2)=3$ and $f(6)=15$. Find $f(x)$.', [
 (r'm=\dfrac{15-3}{6-\blk}=\blk'+STR, r'The points are $(2,3)$ and $(6,15)$.'),
 (r'3=3(\blk)+b', r'Put in the slope and $(2,3)$.'),
 (r'b=\blk', r'Subtract 6.'),
 (r'f(x)=3x-3', r'Check: $f(6)=18-3=15$')], ['2','3','2','$-3$'])
def tb(u,v): return r'\\[3pt]\hspace*{1.9em}$\begin{array}{c|cccc}x&'+'&'.join(map(str,u))+r'\\\hline f(x)&'+'&'.join(map(str,v))+r'\end{array}$'
def fit1(u,v,f): return all(ev(f,a)==b for a,b in zip(u,v))
P(r'$f(x)=-5x+2$. Find the slope and $f(3)$.', r'$-5$; $-13$', rd('-5x+2').diff(x)==-5 and ev('-5x+2',3)==-13)
P(r'$f(x)=\frac{2}{7}x-4$. Is it increasing or decreasing? Find the zero.', r'increasing; $x=14$', Q(2,7)>0 and sols(r'\frac{2}{7}x-4=0')==[14])
P(r'Find the zero of $f(x)=8x-12$.', r'$x=\frac{3}{2}$', sols('8x-12=0')==[Q(3,2)])
P(r'Write $3x-4y=8$ as a function $f(x)$.', r'$f(x)=\frac{3}{4}x-2$', same(fy('3x-4y=8'),3*x/4-2))
P(r'Is it linear? If so, write $f(x)$.'+tb([0,1,2,3],[4,7,10,13]), r'yes; $f(x)=3x+4$', fit1([0,1,2,3],[4,7,10,13],'3x+4'))
P(r'Is it linear? If so, write $f(x)$.'+tb([0,2,3,6],[10,6,4,-2]), r'yes; $f(x)=-2x+10$', fit1([0,2,3,6],[10,6,4,-2],'-2x+10'))
P(r'Write the linear function through $(0,-5)$ and $(3,4)$.', r'$f(x)=3x-5$', same(lin((0,-5),(3,4)),3*x-5))
P(r'$f$ is linear, $f(-1)=8$ and $f(3)=0$. Find $f(x)$.', r'$f(x)=-2x+6$', same(lin((-1,8),(3,0)),6-2*x))
P(r'$f$ is linear with slope $\frac{2}{3}$, and $f(0)=1$. Solve $f(x)=9$.', r'$x=12$', sols(r'\frac{2}{3}x+1=9')==[12])
P(r'Write the function for this graph.\\[3pt]\hspace*{1.9em}'+gr(5,cv(r'3-1.5*\x',-1.33,5)+dot((0,3),(2,0)),.3), r'$f(x)=-\frac{3}{2}x+3$', same(lin((0,3),(2,0)),3-3*x/2))
M(r'Nadia says that the zero of $f(x)=2x-10$ is $-10$, because $f(0)=-10$. What went wrong? Write the correct answer.', r'$f(0)$ is the starting value. For the zero, the \textbf{output} is 0: $2x-10=0$, so $x=5$.', sols('2x-10=0')==[5])
W(r'The pressure on a diver at a depth of $d$ meters in the sea is about $p(d)=0.1d+1$ atmospheres. Find $p(30)$. At what depth is the pressure 6 atmospheres?', r'4 atmospheres; 50 m', ev('0.1x+1',30)==4 and sols('0.1x+1=6')==[50])
W(r'The energy left in a battery after $t$ hours is $f(t)=-6t+90$ watt-hours. Find the zero. What does it mean?', r'$t=15$; the battery is empty after 15 hours', sols('-6t+90=0','t')==[15])
X(r'Find the zero of $f(x)=5x+35$.', r'$x=-7$', sols('5x+35=0')==[-7])
X(r'Write the linear function through $(0,2)$ and $(4,14)$.', r'$f(x)=3x+2$', same(lin((0,2),(4,14)),3*x+2))
X(r'Is $f(x)=9-2x$ increasing or decreasing?', r'decreasing', rd('9-2x').diff(x)<0)

T('02-023',split=3)
R(r'\textbf{output $=$ rate $\times$ input $+$ starting value}. A gain has a positive rate. A loss has a negative rate. \; Two facts are two points: find the slope first.')
F(r'A candle burns at a constant rate. It is 18 cm tall after 2 hours and 12 cm tall after 5 hours. Write $H(t)$. When is it gone?', [
 (r'm=\dfrac{12-18}{5-2}=\blk'+STR, r'The rate, in cm per hour.'),
 (r'18=-2(\blk)+b', r'Put in the rate and $(2,18)$.'),
 (r'b=\blk', r'The height at the start.'),
 (r'-2t+22=0 \;\longrightarrow\; t=\blk\text{ hours}', r'Gone means 0 cm.')], ['$-2$','2','22','11'])
P(r'A job pays \$20 plus \$15 per hour. Write the pay $P(h)$ for $h$ hours. Find the pay for 6 hours.', r'$P(h)=15h+20$; \$110', 15*6+20==110)
P(r'A bus card has \$75 on it. Each ride costs \$2.50. Write the balance $B(n)$ after $n$ rides. Find $B(12)$.', r'$B(n)=-2.5n+75$; \$45', 75-2.5*12==45)
P(r'A machine costs \$15,000 and loses \$1,250 in value each year. Write $V(t)$. When is it worth \$5,000?', r'$V(t)=-1250t+15{,}000$; 8 years', sols('-1250t+15000=5000','t')==[8])
P(r'A tank holds 240 L and loses 8 L per minute. Write $L(t)$. When is it empty?', r'$L(t)=-8t+240$; 30 minutes', sols('-8t+240=0','t')==[30])
P(r'In $C=60+25h$, $C$ is the cost in dollars of a repair that takes $h$ hours. What do 60 and 25 mean?', r'\$60 at the start, plus \$25 for each hour', 'hand: starting value and rate')
P(r'A town had 9,200 people in 2012 and 11,600 in 2020. Growth is linear. Write $P(t)$, with $t$ years after 2012. Predict 2030.', r'$P(t)=300t+9200$; 14,600 people', slope((0,9200),(8,11600))==300 and 300*18+9200==14600)
P(r'A hot-air balloon rises at a constant rate. It is at 400 m after 2 minutes and 850 m after 5 minutes. Write $h(t)$.', r'$h(t)=150t+100$', same(lin((2,400),(5,850)),150*x+100))
P(r'A taxi ride of 3 miles costs \$11.50. A ride of 8 miles costs \$24. Write $C(m)$. What is the cost to start?', r'$C(m)=2.5m+4$; \$4', same(lin((3,Q(23,2)),(8,24)),Rational(5,2)*x+4))
P(r'Plan A: \$15 plus \$0.08 per minute. Plan B: \$27 plus \$0.02 per minute. When do they cost the same?', r'200 minutes (both cost \$31)', sols('0.08t+15=0.02t+27','t')==[200] and near(.08*200+15,31))
P(r'Shop A charges \$30 plus \$6 per shirt. Shop B charges \$9 per shirt. When is Shop A cheaper?', r'for more than 10 shirts', sols('30+6x=9x')==[10] and 30+6*11<9*11)
M(r'A car costs \$18,000 and loses \$1,500 in value each year. Paulo writes $V(t)=1500t+18{,}000$. What went wrong? Write the correct function. Find $V(4)$.', r'The car \textbf{loses} value, so the rate is negative. $V(t)=-1500t+18{,}000$; $V(4)=\$12{,}000$', 18000-1500*4==12000)
W(r'A bag holds 1,000 mL of fluid. A nurse sets the drip to 125 mL per hour. Write the amount left, $A(t)$. When is the bag empty?', r'$A(t)=-125t+1000$; after 8 hours', sols('-125t+1000=0','t')==[8])
W(r'The air gets about $6.5\degree$C colder for each kilometer you climb. It is $22\degree$C at sea level. Write $T(h)$ for a height of $h$ km. Find the temperature at 4 km.', r'$T(h)=-6.5h+22$; $-4\degree$C', 22-6.5*4==-4)
X(r'A pool has 50 L and gains 12 L per minute. Write $V(t)$. Find $V(10)$.', r'$V(t)=12t+50$; 170 L', 12*10+50==170)
X(r'\$80 plus \$5 per hour, or \$13 per hour: when is the cost the same?', r'10 hours', sols('80+5t=13t','t')==[10])
X(r'A 30 cm candle burns 2.5 cm per hour. When is it gone?', r'12 hours', sols('30-2.5t=0','t')==[12])

T('02-024',split=4)
R(r'residual $=$ actual $-$ predicted. \; Best fit: $m=\rule[-13pt]{0pt}{31pt}\dfrac{\text{sum of }(x-\bar x)(y-\bar y)}{\text{sum of }(x-\bar x)^2}$, \; $b=\bar y-m\bar x$. \; $r$ near 1: strong positive. Near $-1$: strong negative. Near 0: no linear pattern.')
F(r'Find the line of best fit for $(1,2)$, $(2,3)$, $(3,7)$.', [
 (r'\bar x=\blk, \quad \bar y=\blk', r'Find the means.'),
 (r'(-1)(-2)+(0)(-1)+(1)(3)=\blk', r'Add the products $(x-\bar x)(y-\bar y)$.'),
 (r'm=\dfrac{5}{2}=2.5', r'Squares: $1+0+1=2$'),
 (r'b=4-2.5(2)=\blk', r'$b=\bar y-m\bar x$. \; The line is $y=2.5x-1$.')], ['2','4','5','$-1$'])
def fit(p):
    n=len(p); u=Q(sum(a for a,b in p),n); v=Q(sum(b for a,b in p),n); m=sum((a-u)*(b-v) for a,b in p)/sum((a-u)**2 for a,b in p); return m,v-m*u
assert fit([(1,2),(2,3),(3,7)])==(Q(5,2),-1)
P(r'As hours of practice go up, the number of mistakes goes down. What kind of association?', r'negative', 'hand: one goes up, the other goes down')
P(r'$r=0.97$. What kind of fit?\\[26pt]\hspace*{1.9em}$r=-0.2$. What kind of fit?', r'strong positive; weak negative', 1-0.97<.1 and abs(-0.2)<.5)
P(r'A model is $y=-3x+40$. What does the slope tell you?', r'$y$ goes down 3 for each 1 more $x$.', ev('-3x+40',1)-ev('-3x+40',0)==-3)
P(r'A model is $y=-3x+40$. Predict $y$ when $x=7$.', r'19', ev('-3x+40',7)==19)
P(r'The data go from $x=1$ to $x=10$. Can we trust a prediction at $x=8$? At $x=50$?', r'yes, 8 is inside the data; no, 50 is far outside', 1<=8<=10<50)
P(r'The actual value is 26. The predicted value is 31. Find the residual.', r'$-5$', 26-31==-5)
P(r'Use $y=1.5x+4$. Find the residual for the point $(6,15)$. Is the point above or below the line?', r'2; above', 15-ev('1.5x+4',6)==2)
P(r'Use $y=-4x+30$. Find the residual for the point $(5,8)$. Is the point above or below the line?', r'$-2$; below', 8-ev('-4x+30',5)==-2)
G8=r'\begin{tikzpicture}[x=.85cm,y=.29cm]\draw[black!30,thin] (0,0) grid[xstep=1,ystep=2] (5,14);\draw[semithick,->,>=Stealth] (0,0)--(5.4,0) node[right]{\scriptsize$x$};\draw[semithick,->,>=Stealth] (0,0)--(0,15) node[above]{\scriptsize$y$};\foreach \i in {1,...,5}{\node[below,font=\tiny] at (\i,0){\i};}\foreach \i in {2,4,...,14}{\node[left,font=\tiny] at (0,\i){\i};}\end{tikzpicture}'
P(r'Plot $(1,6)$, $(2,8)$, $(3,13)$. Find the line of best fit. Draw it.\\[3pt]\hspace*{1.9em}'+G8, r'$y=3.5x+2$', fit([(1,6),(2,8),(3,13)])==(Q(7,2),2))
P(r'Find the line of best fit: $(0,9)$, $(1,8)$, $(2,4)$, $(3,3)$.', r'$y=-2.2x+9.3$', fit([(0,9),(1,8),(2,4),(3,3)])==(Q(-22,10),Q(93,10)))
M(r'Use $y=3x+1$ and the point $(4,10)$. Emil says that the residual is $13-10=3$. What went wrong? Write the correct answer.', r'Actual goes first. The residual is $10-13=-3$. The point is below the line.', 10-ev('3x+1',4)==-3)
W(r'One model for the highest heart rate at age $a$ is $y=208-0.7a$ beats per minute. Predict it at age 20. Ivan is 20 and reaches 189. Find the residual.', r'194 beats per minute; $-5$', 208-14==194 and near(208-.7*20,194) and 189-194==-5)
W(r'A class measures arm spans $x$ and heights $y$, in cm. The line of best fit is $y=0.9x+17$. Predict the height for an arm span of 160 cm. What does 0.9 mean?', r'161 cm; about 0.9 cm more height for each 1 cm more arm span', ev('0.9x+17',160)==161)
X(r'The actual value is 50. The predicted value is 44. Find the residual.', r'6', 50-44==6)
X(r'$r=-0.96$. What kind of fit?', r'strong negative', 1-abs(-.96)<.1)
X(r'A model is $y=2.4x+6$. Predict $y$ when $x=5$.', r'18', ev('2.4x+6',5)==18)
