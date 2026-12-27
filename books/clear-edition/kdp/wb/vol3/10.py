from api import *
exec(open('kdp/wb/vol3/08.py').read().split('#--END TOOLS--')[0].split('\n',1)[1])   # figure tools

def box(s,w=2.7,h=1.5,d=1.0+.7j):                                     # box: front s[0..3] = lower left, lower right, upper right, upper left; back s[4..7] the same
    V=[0j,w+0j,complex(w,h),complex(0,h)]; V+= [v+d for v in V]
    o=''.join(ln(V[a],V[b]) for a,b in ((0,1),(1,2),(2,3),(3,0),(1,5),(2,6),(3,7),(5,6),(6,7)))+''.join(ln(V[a],V[b],st='densely dashed') for a,b in ((0,4),(4,5),(4,7)))
    return fig(o,*[lb(v,'$%s$'%n,a,1.5) for v,n,a in zip(V,s,(225,315,180,135,45,315,45,135))][0:2],lb(V[2],'$%s$'%s[2],205,3),*[lb(V[i],'$%s$'%s[i],a,1.5) for i,a in ((3,180),(4,50),(5,315),(6,45),(7,135))])
def edges(s):                                                         # real 3-D edges of the same box: {name: (point, direction)}
    c=[(0,0,0),(1,0,0),(1,1,0),(0,1,0),(0,0,1),(1,0,1),(1,1,1),(0,1,1)]; E={}
    for i in range(8):
        for j in range(i+1,8):
            u=tuple(abs(q-p) for p,q in zip(c[i],c[j]))
            if sum(u)==1: E[frozenset(s[i]+s[j])]=(c[i],c[j],u)
    return E
def rel(s,e,f):
    a,b=edges(s)[frozenset(e)],edges(s)[frozenset(f)]
    return 'parallel' if a[2]==b[2] else 'perpendicular' if set(a[:2])&set(b[:2]) else 'skew'
def allrel(s,e,k): return {''.join(sorted(f)) for f in edges(s) if f!=frozenset(e) and rel(s,e,f)==k}
def S_(*t): return {''.join(sorted(i)) for i in t}
def pair(i,j):                                                        # name of a pair of angles in the figure trans()
    i,j=sorted((i,j)); same=i%2==j%2; ins=lambda k:k in(3,4,5,6)
    if j-i==4: return 'corresponding'
    if i<5<=j and ins(i) and ins(j): return 'consecutive interior' if same else 'alternate interior'
    if i<5<=j and not ins(i) and not ins(j): return 'alternate exterior' if not same else ''
    return {frozenset((1,4)):'vertical',frozenset((2,3)):'vertical',frozenset((5,8)):'vertical',frozenset((6,7)):'vertical'}.get(frozenset((i,j)),'linear pair' if j<5 or i>4 else '')
def eq8(i,j): return (i in(1,4,5,8))==(j in(1,4,5,8))                 # equal when the lines are parallel
def T8(th,h=1.4,**k): return trans(th,{int(a[1:]):r'\footnotesize$%s$'%b for a,b in k.items()},par=True,h=h)

T('10-058',split=3)
R(r'\textbf{Between} the lines: interior. \textbf{Outside}: exterior. \textbf{Same side} of the transversal: consecutive. \textbf{Opposite sides}: alternate. Same position at each crossing: corresponding.')
F(side(r'Name the pairs: $∠4$ and $∠5$, $∠4$ and $∠6$, $∠3$ and $∠7$.',trans(70,h=1.05)),[
 (r'∠4,\ ∠5:\ \text{between, opposite sides}', r'alternate \blkl'),
 (r'∠4,\ ∠6:\ \text{between, same side}', r'\blkl\ interior'),
 (r'∠3,\ ∠7:\ \text{same position}', r'\blkl')], ['interior','consecutive','corresponding'])
P(r'Which angle makes a corresponding pair with $∠6$?'+pic(trans(118,h=1.05)), r'$∠2$', [k for k in range(1,9) if k!=6 and pair(k,6)=='corresponding']==[2])
P(r'Which angle makes an alternate interior pair with $∠5$?'+pic(trans(118,h=1.05)), r'$∠4$', [k for k in range(1,9) if k!=5 and pair(k,5)=='alternate interior']==[4])
P(r'Which angle makes an alternate exterior pair with $∠7$?'+pic(trans(75,h=1.05)), r'$∠2$', [k for k in range(1,9) if k!=7 and pair(k,7)=='alternate exterior']==[2])
P(r'Which angle makes a consecutive interior pair with $∠4$?'+pic(trans(75,h=1.05)), r'$∠6$', [k for k in range(1,9) if k!=4 and pair(k,4)=='consecutive interior']==[6])
P(r'Write 1 to 8, as in the example. List both pairs of alternate exterior angles.'+pic(trans(100,{},h=1.05)), r'$∠1$ and $∠8$; $∠2$ and $∠7$', pair(1,8)==pair(2,7)=='alternate exterior')
s='STUVWXYZ'
P(r'Name all the edges parallel to $\seg{ST}$.'+pic(box(s)), r'$\seg{VU}$, $\seg{WX}$, $\seg{ZY}$', allrel(s,'ST','parallel')==S_('UV','WX','YZ'))
P(r'Use the box in Problem 6. Name all the edges perpendicular to $\seg{ST}$.', r'$\seg{SV}$, $\seg{SW}$, $\seg{TU}$, $\seg{TX}$', allrel(s,'ST','perpendicular')==S_('SV','SW','TU','TX'))
P(r'Use the box in Problem 6. Name all the edges skew to $\seg{ST}$.', r'$\seg{UY}$, $\seg{VZ}$, $\seg{WZ}$, $\seg{XY}$', allrel(s,'ST','skew')==S_('UY','VZ','WZ','XY'))
P(r'Use the box in Problem 6. Parallel, perpendicular, or skew? \newline (a)~$\seg{SW}$ and $\seg{TX}$ \; (b)~$\seg{SV}$ and $\seg{YZ}$', r'(a) parallel \; (b) skew', rel(s,'SW','TX')=='parallel' and rel(s,'SV','YZ')=='skew')
P(r'Point $K$ is not on line $n$. Draw the line through $K$ parallel to $n$, and the line through $K$ perpendicular to $n$. How many of each are there?'+pic(ln(0,4.2,st='<->'),lb(4.2,'$n$',0),dot(1.7+.95j,'K')), r'one of each (Parallel Postulate, Perpendicular Postulate)', 'hand: postulates')
M(r'A student says that $∠3$ and $∠7$ are alternate interior angles. What went wrong? Name the pair.'+pic(trans(65,h=1.05)), r'$∠7$ is not between the lines, and both are on the same side. They are corresponding.', pair(3,7)=='corresponding')
W(r'A power line runs north. Below it, a road runs east. They never meet. Are they parallel or skew? Why?', r'Skew. They never meet, but no plane holds both.', 'hand: a definition')
W(r'A guitar has 6 strings. Each fret crosses all of them. Which part is the transversal: a string or a fret?', r'the fret', 'hand: a definition')
X(r'Two lines are in one plane and never meet. What are they called?', r'parallel lines', 'hand: a definition')
X(r'Angles between two lines, on opposite sides of a transversal: name them.', r'alternate interior angles', 'hand: a definition')
X(r'How many angles does a transversal make with two lines?', r'8', 2*4==8)

T('10-059',split=3)
R(r'When $m∥n$: corresponding, alternate interior, and alternate exterior angles are \textbf{equal}. Consecutive interior angles add to $180°$.')
F(side(r'$m∥n$. Find $x$, $m∠4$, and $m∠6$.',trans(68,{4:r'\scriptsize$(4x+8)°$',6:r'\scriptsize$(3x-10)°$'},par=True)),[
 (r'(4x+8)+(3x-10)=\blk', r'Consecutive interior: add to 180.'),
 (r'7x-2=180,\quad x=\blk', r'Add like terms. Add 2. Divide by 7.'),
 (r'm∠4=\blk°,\quad m∠6=\blk°', r'Put $x$ back. Check: the sum is 180.')], ['180','26','112','68'])
P(r'$m∥n$. Find $m∠6$.'+pic(T8(73,k2='73°',k6='6')), r'$73°$ (corresponding)', eq8(2,6))
P(r'$m∥n$. Find $m∠5$.'+pic(T8(62,k4='118°',k5='5')), r'$118°$ (alternate interior)', eq8(4,5) and 180-62==118)
P(r'$m∥n$. Find $m∠7$.'+pic(T8(83,k2='83°',k7='7')), r'$83°$ (alternate exterior)', eq8(2,7))
P(r'$m∥n$. Find $m∠5$.'+pic(T8(56,k3='56°',k5='5')), r'$124°$ (consecutive interior)', not eq8(3,5) and 180-56==124)
P(r'$m∥n$. Find all the other angles.'+pic(T8(76,k1='104°',k2='2',k3='3',k4='4',k5='5',k6='6',k7='7',k8='8')), r'$m∠4=m∠5=m∠8=104°$; $m∠2=m∠3=m∠6=m∠7=76°$', [k for k in range(2,9) if eq8(1,k)]==[4,5,8] and 180-104==76)
v=s1(5*x-9-(3*x+17))
P(r'$m∥n$. Find $x$ and the angle.'+pic(T8(56,k3='(5x-9)°',k6='(3x+17)°')), r'$x=13$; $56°$', v==13 and 5*v-9==56 and eq8(3,6))
v=s1(8*x+3-(6*x+29))
P(r'$m∥n$. $m∠1=(8x+3)°$ and $m∠5=(6x+29)°$. Find $x$ and $m∠1$.', r'$x=13$; $107°$', v==13 and 8*v+3==107 and eq8(1,5))
v=s1((2*x+16)+(5*x+3)-180)
P(r'$m∥n$. $m∠3=(2x+16)°$ and $m∠5=(5x+3)°$. Find $x$ and both angles.', r'$x=23$; $62°$ and $118°$', v==23 and 2*v+16==62 and 5*v+3==118 and pair(3,5)=='consecutive interior')
v=s1(7*x+(3*x+10)-180)
P(r'$m∥n$. Find $x$ and both angles.'+pic(T8(61,1.0,k1='(7x)°',k6='(3x+10)°')), r'$x=17$; $119°$ and $61°$', v==17 and 7*v==119 and 3*v+10==61 and not eq8(1,6))
P(r'Given: $m∥n$. Prove: $∠2≅∠7$. Write the missing reasons.'+proof([(r'$m∥n$','_'),(r'$∠2≅∠6$','_'),(r'$∠6≅∠7$','_'),(r'$∠2≅∠7$','_')]), r'1.~Given \; 2.~Corresponding angles \; 3.~Vertical angles \; 4.~Transitive property', pair(2,6)=='corresponding' and pair(6,7)=='vertical')
M(r'$m∥n$ and $m∠3=71°$. A student writes $m∠5=71°$. What went wrong? Write the correct answer.'+pic(T8(71,1.0,k3='71°',k5='5')), r'Consecutive interior angles add to $180°$. They are not equal. $m∠5=109°$', 180-71==109 and not eq8(3,5))
W(r'Two parallel gas pipes cross under a road. The road makes a $58°$ angle with the first pipe. What two sizes of angle does it make with the second pipe?', r'$58°$ and $122°$', 180-58==122)
W(r'Eratosthenes measured Earth. Sun rays are parallel. In Alexandria they made a $7.2°$ angle with a vertical post. So the angle at the center of Earth is $7.2°$. Which angle pair is this? How many times does $7.2°$ go into $360°$?', r'alternate interior angles; 50 times', near(360/7.2,50))
X(r'$m∥n$. Alternate interior angles are $(4x)°$ and $88°$. Find $x$.', r'$x=22$', 88/4==22)
X(r'Parallel lines. One consecutive interior angle is $79°$. Find the other.', r'$101°$', 180-79==101)
X(r'Parallel lines. Corresponding angles are $(3x-5)°$ and $70°$. Find $x$.', r'$x=25$', s1(3*x-75)==25)

T('10-060',split=3)
R(r'Lines are parallel if corresponding, alternate interior, or alternate exterior angles are \textbf{equal}, or if consecutive interior angles \textbf{add to $180°$}. Vertical angles and linear pairs never prove it.')
F(side(r'Find $x$ so that $m∥n$.',trans(74,{4:r'\scriptsize$(5x+6)°$',5:r'\scriptsize$(7x-34)°$'})),[
 (r'\text{Name the pair: alternate \blkl}', r'Between the lines, opposite sides'),
 (r'5x+6=7x-\blk', r'They must be equal.'),
 (r'\blk=2x,\quad x=\blk', r'Subtract $5x$. Add 34. Divide by 2.'),
 (r'm∠4=m∠5=\blk°', r'Alternate Interior Angles Converse')], ['interior','34','40','20','106'])
def tw(th,t,**k): return trans(th,{int(a[1:]):r'\footnotesize$%s$'%b for a,b in k.items()},tilt=t)
P(r'Is $m∥n$? Why?'+pic(tw(69,0,k2='69°',k6='69°')), r'Yes; Corresponding Angles Converse', pair(2,6)=='corresponding')
P(r'Is $m∥n$? Why?'+pic(tw(61,3,k3='61°',k6='58°')), r'No; alternate interior angles are not equal.', 61!=61-3==58 and pair(3,6)=='alternate interior')
P(r'Is $m∥n$? Why?'+pic(tw(67,0,k4='113°',k6='67°')), r'Yes; $113+67=180$, Consecutive Interior Angles Converse', 113+67==180 and pair(4,6)=='consecutive interior')
P(r'Is $m∥n$? Why?'+pic(tw(85,0,k1='95°',k2='85°')), r'Cannot tell. A linear pair uses only one crossing.', pair(1,2)=='linear pair' and 95+85==180)
P(r'$m∠1=118°$ and $m∠8=118°$. Is $m∥n$? Why?', r'Yes; Alternate Exterior Angles Converse', pair(1,8)=='alternate exterior')
P(r'$m∠3=92°$ and $m∠5=92°$. Is $m∥n$? Why?', r'No; $92+92=184\ne180$', pair(3,5)=='consecutive interior' and 92+92==184)
v=s1(4*x+15-(6*x-13))
P(r'Find $x$ so that $m∥n$.'+pic(tw(71,0,k2='(4x+15)°',k6='(6x-13)°')), r'$x=14$', v==14 and 4*v+15==71)
v=s1((3*x+17)+(2*x+18)-180)
P(r'Find $x$ so that $m∥n$.'+pic(tw(76,0,k4='(3x+17)°',k6='(2x+18)°')), r'$x=29$', v==29 and 3*v+17==104 and 2*v+18==76)
v=s1(9*x-20-(5*x+28))
P(r'$m∠2=(9x-20)°$ and $m∠7=(5x+28)°$. Find $x$ so that $m∥n$. Then find $m∠2$.', r'$x=12$; $88°$', v==12 and 9*v-20==88 and pair(2,7)=='alternate exterior')
P(r'Given: $∠4≅∠5$. Prove: $m∥n$. Write the missing reasons.'+proof([(r'$∠4≅∠5$','_'),(r'$∠4≅∠1$','_'),(r'$∠1≅∠5$','_'),(r'$m∥n$','_')]), r'1.~Given \; 2.~Vertical angles \; 3.~Transitive property \; 4.~Corresponding Angles Converse', pair(1,4)=='vertical' and pair(1,5)=='corresponding')
M(r'$m∠3=m∠2=64°$. A student writes, “The angles are equal, so $m∥n$.” What went wrong?'+pic(tw(64,-6,k2='64°',k3='64°')), r'$∠2$ and $∠3$ are vertical angles. They are equal for any lines. They say nothing about line $n$.', pair(2,3)=='vertical')
W(r'A carpenter checks two sides of a door frame. The top board makes a $90°$ angle inside each side. Are the sides parallel? Why?', r'Yes. $90+90=180$, Consecutive Interior Angles Converse', 90+90==180)
W(r'A road worker paints parking lines. The first line makes a $60°$ angle with the curb. What angle must every other line make, in the same position? Why?', r'$60°$. Corresponding angles must be equal.', 'hand: Corresponding Angles Converse')
X(r'Consecutive interior angles are $84°$ and $96°$. Are the lines parallel?', r'yes, $84+96=180$', 84+96==180)
X(r'Corresponding angles are $(6x)°$ and $(4x+30)°$. Find $x$ so the lines are $∥$.', r'$x=15$', s1(2*x-30)==15)
X(r'Alternate interior angles are $77°$ and $103°$. Are the lines parallel?', r'no, $77\neq103$', 77!=103)

def sl_(p,q): return Q(q[1]-p[1],q[0]-p[0])
def par_(a,b,c,d):
    u,v=sl_(a,b),sl_(c,d); return 'parallel' if u==v else 'perpendicular' if u*v==-1 else 'neither'
T('10-061',split=3)
R(r'$m=\dfrac{\text{rise}}{\text{run}}=\dfrac{y_2-y_1}{x_2-x_1}$. \; \textbf{Parallel:} equal slopes. \; \textbf{Perpendicular:} the product of the slopes is $-1$. Flip the fraction and change the sign.')
F(r'Line 1 goes through $(-1,2)$ and $(5,6)$. Line 2 goes through $(0,4)$ and $(4,-2)$. Parallel, perpendicular, or neither?',[
 (r'\rule[-15pt]{0pt}{36pt}m_1=\dfrac{6-2}{5-(-1)}=\dfrac{4}{\blk}=\dfrac23', r'Slope of line 1'),
 (r'\rule[-15pt]{0pt}{36pt}m_2=\dfrac{-2-4}{4-0}=\dfrac{\blk}{4}=-\dfrac{3}{\blk}', r'Slope of line 2'),
 (r'\dfrac23\cdot\left(-\dfrac32\right)=\blk', r'So the lines are \blkl.')], ['6','$-6$','2','$-1$','perpendicular'])
P(r'Find the slope of the line.'+pic(gr(-4,5,-3,4,lin(-3+3j,4-1j,8),gd(-3+3j,'',90),gd(4-1j,'',90),u=.36)), r'$-\frac47$', sl_((-3,3),(4,-1))==Q(-4,7))
P(r'Find the slope of the line.'+pic(gr(-4,5,-3,4,lin(-1-2j,2+4j,3),gd(-1-2j,'',90),gd(2+4j,'',90),u=.36)), r'$2$', sl_((-1,-2),(2,4))==2)
P(r'Find the slope through $(-5,2)$ and $(3,8)$.', r'$\frac34$', sl_((-5,2),(3,8))==Q(3,4))
P(r'Find the slope through $(7,-3)$ and $(-2,-3)$. Then find the slope through $(6,0)$ and $(6,5)$.', r'0; undefined', sl_((7,-3),(-2,-3))==0 and 6-6==0)
P(r'A line has slope $\dfrac37$. Find the slope of a parallel line and of a perpendicular line.', r'$\frac37$; $-\frac73$', Q(3,7)*Q(-7,3)==-1)
P(r'Parallel, perpendicular, or neither?\newline Line 1: $(1,1)$ and $(5,4)$. Line 2: $(0,-2)$ and $(8,4)$.', r'parallel (both $\frac34$)', par_((1,1),(5,4),(0,-2),(8,4))=='parallel')
P(r'Parallel, perpendicular, or neither?\newline Line 1: $(0,3)$ and $(2,8)$. Line 2: $(-1,4)$ and $(4,2)$.', r'perpendicular ($\frac52$ and $-\frac25$)', par_((0,3),(2,8),(-1,4),(4,2))=='perpendicular')
P(r'The line through $(3,k)$ and $(8,11)$ has slope $\dfrac65$. Find $k$.', r'$k=5$', s1((11-x)/5-Rational(6,5))==5)
P(r'The line through $(2,k)$ and $(6,1)$ is perpendicular to a line with slope $\dfrac43$. Find $k$.', r'$k=4$', s1((1-x)/4+Rational(3,4))==4)
P(r'Draw $A(-3,0)$, $B(1,-2)$, $C(3,2)$. Is $\triangle ABC$ a right triangle? Use slopes.'+blank(4,.34), r'Yes. Slope $\seg{AB}=-\frac12$, slope $\seg{BC}=2$, product $-1$. So $∠B=90°$.', sl_((-3,0),(1,-2))*sl_((1,-2),(3,2))==-1)
M(r'A line has slope $-\frac25$. A student writes, “A perpendicular line has slope $\frac25$.” What went wrong? Write the correct slope.', r'The student changed the sign but did not flip. $\frac52$', Q(-2,5)*Q(5,2)==-1)
W(r'A roof rises 5 feet over a run of 12 feet. The roof next door rises 7.5 feet over a run of 18 feet. Are the two roofs equally steep?', r'Yes. Both slopes are $\frac{5}{12}$.', Q(5,12)==Q('7.5')/18)
W(r'A road rises 180 feet over 3,000 feet of flat distance. Find the slope as a percent.', r'$\frac{180}{3000}=0.06=6\%$', Q(180,3000)==Q(6,100))
X(r'Find the slope through $(2,-1)$ and $(6,7)$.', r'$2$', sl_((2,-1),(6,7))==2)
X(r'A line has slope 5. Find the slope of a perpendicular line.', r'$-\frac15$', 5*Q(-1,5)==-1)
X(r'The line through $(1,k)$ and $(3,9)$ has slope 4. Find $k$.', r'$k=1$', s1((9-x)/2-4)==1)

def on(m,b,*pts): return all(m*p[0]+b==p[1] for p in pts)
T('10-062',split=3)
R(r'Find the slope. Find one point. Put them in $y-y_1=m(x-x_1)$ and solve for $y$. \; Parallel: same slope. \; Perpendicular: negative reciprocal.')
F(r'Write the equation of the line through $(6,-2)$, perpendicular to $y=\dfrac34x+5$.',[
 (r'\rule[-15pt]{0pt}{36pt}m=-\dfrac{\blk}{3}', r'Negative reciprocal of $\frac34$'),
 (r'y-(\blk)=-\dfrac43(x-6)', r'Use the point $(6,-2)$.'),
 (r'y+2=-\dfrac43x+\blk', r'Distribute.'),
 (r'y=-\dfrac43x+\blk', r'Subtract 2. Check: $-\frac43(6)+6=-2$.')], ['4','$-2$','8','6'])
P(r'Write the equation: slope $4$, through $(2,3)$.', r'$y=4x-5$', on(4,-5,(2,3)))
P(r'Write the equation: slope $-\dfrac12$, through $(6,1)$.', r'$y=-\frac12x+4$', on(Q(-1,2),4,(6,1)))
P(r'Write the equation: through $(-2,1)$ and $(3,11)$.', r'$y=2x+5$', on(2,5,(-2,1),(3,11)))
P(r'Write the horizontal line and the vertical line through $(-4,9)$.', r'$y=9$; $x=-4$', 'hand: read the point')
P(r'Write the equation: through $(-1,4)$, parallel to $y=-5x+2$.', r'$y=-5x-1$', on(-5,-1,(-1,4)))
P(r'Write the equation: through $(8,5)$, perpendicular to $y=-4x+3$.', r'$y=\frac14x+3$', on(Q(1,4),3,(8,5)) and Q(1,4)*-4==-1)
P(r'Write the equation: through $(3,1)$, parallel to $4x-2y=7$.', r'$y=2x-5$', on(2,-5,(3,1)) and Q(4,2)==2)
P(r'Find the perpendicular bisector of the segment from $(-2,3)$ to $(6,7)$.', r'$y=-2x+9$', on(-2,9,(2,5)) and (Q(-2+6,2),Q(3+7,2))==(2,5) and sl_((-2,3),(6,7))*-2==-1)
P(r'Graph $y=\dfrac23x-1$. Give two points on the line.'+blank(5,.3), r'Line through $(0,-1)$ and $(3,1)$', on(Q(2,3),-1,(0,-1),(3,1)))
P(r'Graph $5x+2y=10$. Give both intercepts.'+blank(5,.3), r'Line through $(2,0)$ and $(0,5)$', 5*2==10 and 2*5==10)
M(r'Write the line through $(2,5)$ with slope 3. A student writes $y=3x+5$. What went wrong? Write the correct equation.', r'5 is not the $y$-intercept, because $(2,5)$ is not on the $y$-axis. $y-5=3(x-2)$, so $y=3x-1$.', on(3,-1,(2,5)) and not on(3,5,(2,5)))
W(r'A water tank holds 40 gallons and drains 2.5 gallons each minute. Write the amount $y$ after $x$ minutes. When is the tank empty?', r'$y=-2.5x+40$; after 16 minutes', 40/2.5==16)
W(r'On a city map, Oak Street is $y=\frac12x+3$. A new street must be parallel to it and pass through $(4,1)$. Write its equation.', r'$y=\frac12x-1$', on(Q(1,2),-1,(4,1)))
X(r'Write the equation: slope $-2$, through $(1,5)$.', r'$y=-2x+7$', on(-2,7,(1,5)))
X(r'Find the slope of a line parallel to $3x+y=8$.', r'$-3$', solve(Eq(3*x+y,8),y)[0].diff(x)==-3)
X(r'Write the equation: through $(0,1)$, perpendicular to $y=x+6$.', r'$y=-x+1$', on(-1,1,(0,1)))

def dl(a,b,c,p): return sp.Abs(a*p[0]+b*p[1]+c)/sp.sqrt(a*a+b*b)
T('10-063',split=3)
R(r'Perpendicular lines make four $90°$ angles. If $a∥b$ and $t⊥a$, then $t⊥b$. The distance from $(x_1,y_1)$ to $Ax+By+C=0$ is $d=\dfrac{|Ax_1+By_1+C|}{\sqrt{A^2+B^2}}$.')
F(r'Find the distance from $(3,1)$ to the line $4x+3y=30$.',[
 (r'4x+3y-\blk=0', r'Move 30 first. $C$ is negative.'),
 (r'd=\dfrac{|4(3)+3(1)-30|}{\sqrt{4^2+3^2}}', r'Substitute $A$, $B$, $C$, and the point.'),
 (r'\rule[-15pt]{0pt}{36pt}d=\dfrac{|\blk|}{\sqrt{\blk}}=\dfrac{\blk}{5}=\blk', r'Absolute value on top. Square root on the bottom.')], ['30','$-15$','25','15','3'])
P(r'$\seg{BA}⊥\seg{BC}$. Find $m∠DBC$.'+pic(split(90,49,'?','$41°$',sq=True)), r'$49°$', 90-41==49)
v=s1((4*x+3)+(3*x+3)-90)
P(r'$\seg{BA}⊥\seg{BC}$. $m∠ABD=(4x+3)°$ and $m∠DBC=(3x+3)°$. Find $x$ and both angles.', r'$x=12$; $51°$ and $39°$', v==12 and 4*v+3==51 and 3*v+3==39)
P(r'$∠1$ and $∠2$ are congruent and form a linear pair. $m∠1=(8x+2)°$. Find $x$.', r'$x=11$', s1(8*x+2-90)==11)
ab=fig(ln(0,3.6,st='<->'),ln(1.1j,3.6+1.1j,st='<->'),lb(3.6+1.1j,'$a$',0),lb(3.6,'$b$',0),ln(1.6-.6j,1.6+1.8j,st='<->'),lb(1.6+1.8j,'$t$',90),ra(1.6+1.1j,1.7+1.1j,1.6+2j),pm(.4+1.1j,.8+1.1j),pm(.4+0j,.8+0j),at(1.68+.06j,r'\footnotesize$(6x-12)°$','anchor=south west'))
P(r'$a∥b$ and $t⊥a$. Find $x$.'+pic(ab), r'$x=17$', s1(6*x-12-90)==17)
P(r'Find the distance from $(4,-6)$ to the line $y=3$.', r'9 units', abs(-6-3)==9)
P(r'Find the distance from $(0,0)$ to $5x+12y=26$.', r'2 units', dl(5,12,-26,(0,0))==2)
P(r'Find the distance from $(-1,5)$ to $y=x$.', r'$3\sqrt2$ units', dl(1,-1,0,(-1,5))==3*sp.sqrt(2))
P(r'Find the distance from $(4,2)$ to $3x-4y=-16$.', r'4 units', dl(3,-4,16,(4,2))==4)
P(r'Find the distance between the parallel lines $y=x+5$ and $y=x-3$.', r'$4\sqrt2$ units', dl(1,-1,-3,(0,5))==4*sp.sqrt(2))
P(r'Given: $a∥b$, $t⊥b$. Prove: $t⊥a$. Write the missing reasons.'+proof([(r'$a∥b$, $t⊥b$','_'),(r'The angle at $b$ is $90°$.','_'),(r'The angle at $a$ is $90°$.','_'),(r'$t⊥a$','_')]), r'1.~Given \; 2.~Definition of perpendicular \; 3.~Corresponding angles \; 4.~Definition of perpendicular', 'hand: proof')
M(r'Find the distance from $(2,1)$ to $x+y=7$. A student writes $d=\dfrac{|2+1+7|}{\sqrt2}=\dfrac{10}{\sqrt2}$. What went wrong? Write the correct answer.', r'$x+y-7=0$, so $C=-7$. $d=\frac{|2+1-7|}{\sqrt2}=\frac{4}{\sqrt2}=2\sqrt2$', dl(1,1,-7,(2,1))==2*sp.sqrt(2))
W(r'On a map in miles, a gas pipe is the line $3x+4y=24$. A farm is at $(1,4)$. What is the shortest pipe from the farm to the line?', r'1 mile', dl(3,4,-24,(1,4))==1)
W(r'A plumber sets two pipes, each perpendicular to the same wall edge, on one flat floor. What is true about the two pipes? Why?', r'They are parallel. Two lines in a plane that are perpendicular to one line are parallel.', 'hand: a theorem')
X(r'Find the distance from $(0,0)$ to $3x+4y=35$.', r'7', dl(3,4,-35,(0,0))==7)
X(r'Find the distance from $(5,2)$ to the line $x=-3$.', r'8', abs(5+3)==8)
X(r'In a plane, $a⊥t$ and $b⊥t$. What is true about $a$ and $b$?', r'$a∥b$', 'hand: a theorem')
