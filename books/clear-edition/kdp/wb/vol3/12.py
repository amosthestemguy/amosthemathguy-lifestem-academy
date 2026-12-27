from api import *
exec(open('kdp/wb/vol3/08.py').read().split('#--END TOOLS--')[0].split('\n',1)[1])   # figure tools

def D(p,q): return sp.sqrt(sum((sp.sympify(a)-sp.sympify(b))**2 for a,b in zip(p,q)))
def MD(p,q): return tuple(Q(a+b,2) for a,b in zip(p,q))
def sl_(p,q): return Q(q[1]-p[1],q[0]-p[0])
def on(m,b,*pts): return all(m*p[0]+b==p[1] for p in pts)
def perp(p,q): return sl_(p,q)*sl_(q,p) and Q(-1)/sl_(p,q)
def bis(p,q):                                                         # m, b of the perpendicular bisector
    m=Q(-1)/sl_(p,q); M=MD(p,q); return m,M[1]-m*M[0]
def cut(A,B,C,t,nm='ABCDE',par=False,tick=False,la=(),st='',u=1):      # triangle ABC with DE parallel to BC, AD = t AB; la: labels for (AD,DB,AE,EC,DE,BC)
    d,e=A+t*(B-A),A+t*(C-A); o=tri((B,C,A),(nm[1],nm[2],nm[0]))+ln(d,e)+lb(d,'$%s$'%nm[3],150,2)+lb(e,'$%s$'%nm[4],30,2)
    if par: o+=pm(d,e)+pm(B,C)
    if tick: o+=tk(A,d)+tk(d,B)+tk(A,e,2)+tk(e,C,2)
    la=tuple(la)+('',)*(6-len(la))
    for (p,q,w),t_ in zip(((A,d,C),(d,B,C),(A,e,B),(e,C,B),(d,e,A),(B,C,A)),la):
        if t_: o+=sl(p,q,t_,w)
    return fig(o,u=u)
def cc(a,b,c):                                                        # circumcenter
    x0,y0=sp.symbols('x0 y0'); s=solve([(x0-a[0])**2+(y0-a[1])**2-(x0-b[0])**2-(y0-b[1])**2,(x0-a[0])**2+(y0-a[1])**2-(x0-c[0])**2-(y0-c[1])**2],[x0,y0]); return s[x0],s[y0]
def oc(a,b,c):                                                        # orthocenter
    x0,y0=sp.symbols('x0 y0'); s=solve([(x0-a[0])*(b[0]-c[0])+(y0-a[1])*(b[1]-c[1]),(x0-b[0])*(a[0]-c[0])+(y0-b[1])*(a[1]-c[1])],[x0,y0]); return s[x0],s[y0]
def gc(*p): return tuple(Q(sum(c),3) for c in zip(*p))

T('12-072',split=3)
R(r'A midsegment joins the midpoints of two sides. It is parallel to the third side and \textbf{half} as long. For a coordinate proof, use the midpoint, distance, and slope formulas.')
A,B,C=1.1+1.7j,0j,3+0j
F(side(r'$D$ and $E$ are midpoints. Find $x$, $DE$, and $BC$.',cut(A,B,C,.5,tick=True,la=('','','','','$x+5$','$3x-2$'))),[
 (r'3x-2=2(x+\blk)', r'The third side is 2 times the midsegment.'),
 (r'3x-2=2x+\blk', r'Distribute.'),
 (r'x=\blk', r'Subtract $2x$. Add 2.'),
 (r'DE=\blk,\quad BC=\blk', r'Check: 34 is 2 times 17.')], ['5','10','12','17','34'])
P(r'$D$ and $E$ are midpoints. Find $DE$.'+pic(cut(A,B,C,.5,tick=True,la=('','','','','?','$31$'),u=.9)), r'15.5', Q(31,2)==Q('15.5'))
P(r'$D$ and $E$ are midpoints of $\seg{AB}$ and $\seg{AC}$. $DE=12.5$. Find $BC$.', r'25', 2*Q('12.5')==25)
v=s1(6*x-8-2*(2*x+3))
P(r'A midsegment is $2x+3$. The side parallel to it is $6x-8$. Find $x$ and both lengths.', r'$x=7$; 17 and 34', v==7 and (2*v+3,6*v-8)==(17,34))
P(r'A triangle has sides 22, 26, and 30. Find the sides and the perimeter of the triangle made by its three midsegments.', r'11, 13, 15; 39', Q(22+26+30,2)==39)
P(r'$D$ and $E$ are midpoints of $\seg{AB}$ and $\seg{AC}$. $m∠B=57°$. Find $m∠ADE$. Why?', r'$57°$. $\seg{DE}∥\seg{BC}$, corresponding angles.', 'hand: Midsegment Theorem')
P(r'Find the midpoint of the segment from $(-6,1)$ to $(2,9)$.', r'$(-2,5)$', MD((-6,1),(2,9))==(-2,5))
a,b,c=(0,0),(14,0),(4,10)
P(r'$A(0,0)$, $B(14,0)$, $C(4,10)$. Find the midpoints $M$ of $\seg{AC}$ and $N$ of $\seg{BC}$. Then find $MN$ and $AB$.', r'$M(2,5)$, $N(9,5)$; $MN=7$, $AB=14$', MD(a,c)==(2,5) and MD(b,c)==(9,5) and D((2,5),(9,5))==7)
a,b,c=(-2,0),(2,6),(6,2)
P(r'$A(-2,0)$, $B(2,6)$, $C(6,2)$. $M$ and $N$ are the midpoints of $\seg{AB}$ and $\seg{BC}$. Use slopes to show $\seg{MN}∥\seg{AC}$.', r'$M(0,3)$, $N(4,4)$. Both slopes are $\frac14$.', MD(a,b)==(0,3) and MD(b,c)==(4,4) and sl_((0,3),(4,4))==sl_(a,c)==Q(1,4))
P(r'A right triangle has vertices $(0,0)$, $(16,0)$, $(0,30)$. Find the midpoint of the hypotenuse. Find its distance to each vertex.', r'$(8,15)$; 17', MD((16,0),(0,30))==(8,15) and D((0,0),(8,15))==D((16,0),(8,15))==17)
h_,k_=sp.symbols('a b',positive=True)
P(r'Prove: the diagonals of the rectangle $(0,0)$, $(a,0)$, $(a,b)$, $(0,b)$ have equal lengths.', r'From $(0,0)$ to $(a,b)$: $\sqrt{a^2+b^2}$. From $(a,0)$ to $(0,b)$: $\sqrt{(0-a)^2+(b-0)^2}=\sqrt{a^2+b^2}$. They are equal.', simplify(D((0,0),(h_,k_))-D((h_,0),(0,k_)))==0)
M(r'$D$ and $E$ are midpoints. A student sees $DE=2x$ and $BC=20$ and writes $2x=20$, so $x=10$. What went wrong? Find $x$.', r'The two lengths are not equal. $BC$ is 2 times $DE$: $2(2x)=20$, so $x=5$.', s1(4*x-20)==5)
W(r'A stepladder looks like the letter A. The legs are 74 cm apart on the floor. A brace joins the midpoints of the legs. How long is the brace?', r'37 cm', 74/2==37)
W(r'A park is a triangle. A path joins the midpoints of two sides. It is 245 m long. How long is the third side of the park?', r'490 m', 245*2==490)
X(r'A midsegment is parallel to a side of length 46. Find the midsegment.', r'23', 46/2==23)
X(r'A midsegment is 6.5 cm. Find the side parallel to it.', r'13 cm', 2*6.5==13)
X(r'Find the midpoint of the segment from $(-4,3)$ to $(10,7)$.', r'$(3,5)$', MD((-4,3),(10,7))==(3,5))

T('12-073',split=3)
R(r'A point on the perpendicular bisector of $\seg{AB}$ is the \textbf{same distance} from $A$ and $B$. To write its equation: midpoint, then negative reciprocal slope. All three meet at the \textbf{circumcenter}.')
F(r'Write the equation of the perpendicular bisector of the segment from $(1,-2)$ to $(5,6)$.',[
 (r'\text{midpoint}=(3,\blk)', r'$\frac{1+5}{2}$ and $\frac{-2+6}{2}$'),
 (r'm=\dfrac{6-(-2)}{5-1}=\blk,\quad\text{so use }-\dfrac12', r'Slope, then its negative reciprocal'),
 (r'y-2=-\dfrac12(x-\blk)', r'Use the midpoint.'),
 (r'y=-\dfrac12x+\dfrac{7}{2}', r'Check $(3,2)$: $-\frac32+\frac72=\blk$')], ['2','2','3','2'])
def pb(la,lb_,u=1):
    A,B,Pt=0j,2.8+0j,1.4+1.35j; M=mid(A,B)
    return fig(ln(A,B),ln(M-.5j,M+1.8j,st='<->'),ln(A,Pt),ln(B,Pt),lb(A,'$A$',215,2),lb(B,'$B$',325,2),dot(Pt,'P',40),tk(A,M),tk(M,B),ra(M,B,Pt),sl(A,Pt,la,B),sl(B,Pt,lb_,A),u=u)
P(r'Find $x$.'+pic(pb('$2x-5$','$19$',.9)), r'$x=12$', s1(2*x-24)==12)
v=s1(7*x-9-(4*x+6))
P(r'$P$ is on the perpendicular bisector of $\seg{AB}$. $PA=7x-9$ and $PB=4x+6$. Find $x$ and $PA$.', r'$x=5$; $PA=26$', v==5 and 7*v-9==26)
P(r'$QA=23$ and $QB=23$. Is $Q$ on the perpendicular bisector of $\seg{AB}$? Why?', r'Yes, by the converse. $QA=QB$', 'hand: converse')
P(r'Is $(4,7)$ on the perpendicular bisector of the segment from $(0,4)$ to $(8,3)$? Use distances.', r'No. The distances are 5 and $4\sqrt2$.', D((4,7),(0,4))==5 and D((4,7),(8,3))==4*sp.sqrt(2))
P(r'Write the perpendicular bisector of the segment from $(0,0)$ to $(6,2)$.', r'$y=-3x+10$', bis((0,0),(6,2))==(-3,10))
P(r'Write the perpendicular bisector of the segment from $(-4,5)$ to $(2,-1)$.', r'$y=x+3$', bis((-4,5),(2,-1))==(1,3))
P(r'Write the perpendicular bisector of the segment from $(-5,3)$ to $(-5,11)$.', r'$y=7$', MD((-5,3),(-5,11))==(-5,7))
P(r'$S$ is the circumcenter of $\triangle ABC$. $SA=3x+1$ and $SC=5x-13$. Find $SB$.', r'22', s1(3*x+1-5*x+13)==7 and 22==3*7+1)
P(r'Find the circumcenter and the radius: $A(0,0)$, $B(10,0)$, $C(0,24)$.', r'$(5,12)$; 13', cc((0,0),(10,0),(0,24))==(5,12) and D((0,0),(5,12))==13)
P(r'Find the circumcenter and the radius: $A(0,0)$, $B(8,0)$, $C(2,-6)$.', r'$(4,-2)$; $2\sqrt5$', cc((0,0),(8,0),(2,-6))==(4,-2) and D((0,0),(4,-2))==2*sp.sqrt(5))
M(r'Find the perpendicular bisector of the segment from $(2,1)$ to $(6,9)$. A student uses the point $(2,1)$ and slope $-\frac12$. What went wrong? Write the correct equation.', r'The line goes through the midpoint $(4,5)$, not the end. $y=-\frac12x+7$', bis((2,1),(6,9))==(Q(-1,2),7))
W(r'A new clinic must be the same distance from three towns. On a map in miles, they are at $(1,0)$, $(17,0)$, and $(1,12)$. Where does the clinic go? How far is it from each town?', r'$(9,6)$; 10 miles', cc((1,0),(17,0),(1,12))==(9,6) and D((1,0),(9,6))==10)
W(r'Two lifeguard chairs are 60 m apart. A buoy is 50 m from each chair. How far is the buoy from the line between the chairs?', r'40 m', 50**2-30**2==40**2)
X(r'$P$ is on the perpendicular bisector of $\seg{AB}$. $PA=4x$, $PB=52$. Find $x$.', r'$x=13$', 52/4==13)
X(r'Write the perpendicular bisector of the segment from $(3,8)$ to $(11,8)$.', r'$x=7$', MD((3,8),(11,8))[0]==7)
X(r'A segment has slope 4. What is the slope of its perpendicular bisector?', r'$-\frac14$', 4*Q(-1,4)==-1)

def incen(A,B,C):
    a,b,c=abs(B-C),abs(A-C),abs(A-B); return (a*A+b*B+c*C)/(a+b+c)
def bisfig(la,lb_,u=1):                                               # P on the bisector of angle ABC
    B=0j; Pt=2.3*cis(27); X_=2.3*math.cos(math.radians(27))*cis(54); Y_=complex(2.3*math.cos(math.radians(27)),0)
    return fig(ray(B,2.5*cis(54)),ray(B,2.6+0j),ray(B,2.6*cis(27),4),lb(B,'$B$',200),lb(2.6*cis(54),'$A$',150,3),lb(2.7+0j,'$C$',270,3),dot(Pt,'P',75),ln(Pt,X_),ln(Pt,Y_),ra(X_,B,Pt),ra(Y_,B,Pt),ang(B,Y_,Pt,r=.5),ang(B,Pt,X_,r=.56),sl(X_,Pt,la,B),sl(Y_,Pt,lb_,B),u=u)
T('12-074',split=3)
R(r'A point on an angle bisector is the \textbf{same distance from both sides}. The bisectors of a triangle meet at the \textbf{incenter}. Inscribed circle: $r=\dfrac{2\cdot\text{area}}{\text{perimeter}}$. Right triangle: $r=\dfrac{a+b-c}{2}$.')
F(side(r'Find $x$ and the distance from $P$ to each side.',bisfig('$5x-7$','$3x+5$')),[
 (r'5x-7=3x+\blk', r'$P$ is on the bisector, so the distances are equal.'),
 (r'2x=\blk,\quad x=\blk', r'Subtract $3x$. Add 7. Divide by 2.'),
 (r'5(6)-7=\blk', r'Put $x$ back. Check: $3(6)+5=23$.')], ['5','12','6','23'])
v=s1(2*x+7-(6*x-13))
P(r'$P$ is on the bisector of an angle. Its distances to the sides are $2x+7$ and $6x-13$. Find $x$ and the distance.', r'$x=5$; 17', v==5 and 2*v+7==17)
P(r'$\ray{AD}$ bisects $∠BAC$. $m∠BAD=(5x-4)°$ and $m∠DAC=(3x+12)°$. Find $m∠BAC$.', r'$72°$', s1(5*x-4-3*x-12)==8 and 2*36==72)
P(r'$P$ is inside $∠ABC$. It is 11 cm from $\ray{BA}$ and 12 cm from $\ray{BC}$. Is $P$ on the bisector?', r'No, $11\ne12$.', 11!=12)
P(r'$I$ is the incenter of $\triangle ABC$. It is $4x-3$ from $\seg{AB}$ and $x+9$ from $\seg{BC}$. How far is it from $\seg{AC}$?', r'13', s1(4*x-3-x-9)==4 and 4+9==13)
Zi=sss(3.0,2.8,2.6); I_=incen(*Zi); X_=foot(I_,Zi[0],Zi[1]); r_=abs(I_-X_)
P(r'$I$ is the incenter. $IX=9$ and $AX=12$. Find $IA$.'+pic(tri(Zi),circ(I_,r_),dot(I_,'I',60),ln(I_,X_),ln(I_,Zi[0]),ra(X_,Zi[0],I_),dot(X_,'X',270)), r'15', 9**2+12**2==15**2)
P(r'$I$ is the incenter of $\triangle ABC$. $m∠A=70°$ and $m∠B=50°$. Find $m∠IAB$, $m∠IBA$, and $m∠AIB$.', r'$35°$, $25°$, $120°$', 180-35-25==120)
P(r'A right triangle has legs 12 and 16. Find the radius of the inscribed circle.', r'4', 12**2+16**2==20**2 and Q(12+16-20,2)==4)
P(r'A right triangle has legs 24 and 10. Find the radius of the inscribed circle.', r'4', 24**2+10**2==26**2 and Q(24+10-26,2)==4)
P(r'A triangle has sides 13, 13, and 10 and area 60. Find the radius of the inscribed circle.', r'$\frac{120}{36}=\frac{10}{3}$', 13**2-5**2==12**2 and Q(2*60,36)==Q(10,3))
P(r'A triangle has perimeter 48 cm. Its inscribed circle has radius 3 cm. Find the area.', r'72 cm$^2$', Q(48*3,2)==72)
M(r'A right triangle has sides 9, 40, 41. A student writes $r=\dfrac{9+40+41}{2}=45$. What went wrong? Find $r$.', r'Subtract the hypotenuse: $r=\frac{9+40-41}{2}=4$.', 81+1600==1681 and Q(9+40-41,2)==4)
W(r'A round fountain must be as large as possible inside a triangular garden with sides 15 m, 20 m, and 25 m. Where is its center? Find its radius.', r'at the incenter; 5 m', 15**2+20**2==25**2 and Q(15+20-25,2)==5)
W(r'Two walls meet at a corner. A lamp must be the same distance from both walls. On what line does it go?', r'on the bisector of the angle between the walls', 'hand: converse of the theorem')
X(r'The incenter is 14 cm from one side. How far is it from the other two?', r'14 cm from each', 'hand: a theorem')
X(r'$\ray{BD}$ bisects $∠ABC$. $m∠ABD=33°$. Find $m∠ABC$.', r'$66°$', 2*33==66)
X(r'Right triangle: sides 15, 36, 39. Find the radius of the inscribed circle.', r'6', 15**2+36**2==39**2 and Q(15+36-39,2)==6)

T('12-075',split=3)
R(r'The medians meet at the \textbf{centroid} $G$: $AG=\frac23AD$, $GD=\frac13AD$, so $AG=2\cdot GD$. As a point, average the $x$’s and average the $y$’s. The altitudes meet at the \textbf{orthocenter}.')
Zm=(0j,3+0j,1.9+1.8j); Dm=mid(Zm[1],Zm[2]); Em=mid(Zm[0],Zm[2]); Fm=mid(Zm[0],Zm[1]); G_=sum(Zm)/3
F(side(r'$G$ is the centroid. $AG=5x-1$ and $GD=2x+3$. Find $x$ and $AD$.',fig(tri(Zm),ln(Zm[0],Dm),ln(Zm[1],Em),ln(Zm[2],Fm),dot(Dm,'D',30),dot(Em,'E',140),dot(Fm,'F',270),dot(G_),at(G_+.24-.17j,r'\footnotesize$G$'))),[
 (r'5x-1=\blk(2x+3)', r'$AG$ is 2 times $GD$.'),
 (r'5x-1=4x+\blk,\quad x=\blk', r'Distribute. Then solve.'),
 (r'AG=34,\quad GD=\blk,\quad AD=\blk', r'Add the two parts.')], ['2','6','7','17','51'])
P(r'$G$ is the centroid on median $\seg{AD}$. $AD=36$. Find $AG$ and $GD$.', r'24 and 12', Q(2*36,3)==24 and 36-24==12)
P(r'$G$ is the centroid on median $\seg{BE}$. $GE=8.5$. Find $BG$ and $BE$.', r'17 and 25.5', 2*8.5==17 and 3*8.5==25.5)
P(r'$G$ is the centroid on median $\seg{CF}$. $CG=22$. Find $GF$ and $CF$.', r'11 and 33', 22+11==33)
P(r'Find the centroid of $(1,2)$, $(7,-4)$, $(4,8)$.', r'$(4,2)$', gc((1,2),(7,-4),(4,8))==(4,2))
P(r'Find the centroid of $(-5,0)$, $(3,6)$, $(-1,-3)$.', r'$(-1,1)$', gc((-5,0),(3,6),(-1,-3))==(-1,1))
P(r'The centroid is $(4,1)$. Two vertices are $(3,-2)$ and $(7,4)$. Find the third.', r'$(2,1)$', gc((3,-2),(7,4),(2,1))==(4,1))
P(r'Find the orthocenter of $A(0,0)$, $B(7,0)$, $C(3,6)$.', r'$(3,2)$', oc((0,0),(7,0),(3,6))==(3,2))
P(r'Find the orthocenter of $A(0,0)$, $B(8,0)$, $C(6,4)$.', r'$(6,3)$', oc((0,0),(8,0),(6,4))==(6,3))
P(r'A right triangle has vertices $(2,1)$, $(9,1)$, $(2,6)$. Find the orthocenter.', r'$(2,1)$, the vertex of the right angle', oc((2,1),(9,1),(2,6))==(2,1))
P(r'A right triangle has legs 10 and 24. Find the altitude to the hypotenuse. (Write the area two ways.)', r'$\frac{120}{13}$ (about 9.2)', 10**2+24**2==26**2 and Q(10*24,26)==Q(120,13))
M(r'$G$ is the centroid and $GD=9$. A student writes $AD=18$. What went wrong? Find $AD$.', r'18 is $AG$. The whole median is $AD=3(9)=27$.', 3*9==27 and 2*9==18)
W(r'A flat metal triangle has corners at $(0,0)$, $(18,0)$, and $(6,12)$, in cm. It balances on a pin at the centroid. Where does the pin go?', r'$(8,4)$', gc((0,0),(18,0),(6,12))==(8,4))
W(r'A triangular sign has an area of $1{,}350$ cm$^2$ and a base of 60 cm. How tall is it?', r'45 cm', Q(2*1350,60)==45)
X(r'$G$ is the centroid. Median $AD=42$. Find $AG$.', r'28', Q(2*42,3)==28)
X(r'Find the centroid of $(0,3)$, $(6,0)$, $(3,9)$.', r'$(3,4)$', gc((0,3),(6,0),(3,9))==(3,4))
X(r'Which three segments meet at the orthocenter?', r'the altitudes', 'hand: a definition')

def order(d): return [k for k,_ in sorted(d.items(),key=lambda t:t[1])]
def opp(s): return {k:s[{'A':'BC','B':'AC','C':'AB'}[k]] for k in 'ABC'}
T('12-076',split=3)
R(r'The largest angle is opposite the longest side. Three lengths make a triangle if the two shorter ones add to \textbf{more than} the longest. With sides $a\ge b$, the third side is between $a-b$ and $a+b$.')
Z=sss(14/5,9/5,11/5)
F(side(r'$AB=14$, $BC=11$, $AC=9$. List the angles from smallest to largest.',fig(tri(Z),sl(Z[0],Z[1],'14',Z[2]),sl(Z[1],Z[2],'11',Z[0]),sl(Z[0],Z[2],'9',Z[1]))),[
 (r'9<11<\blk', r'Order the sides first.'),
 (r'\seg{AC}\text{ is opposite }∠\blk', r'The letter that is not in $AC$'),
 (r'\seg{BC}\text{ is opposite }∠\blk,\ \seg{AB}\text{ is opposite }∠C', r'Same way'),
 (r'∠B,\ ∠\blk,\ ∠C', r'Smallest to largest')], ['14','B','A','A'])
P(r'$AB=20$, $BC=13$, $AC=16$. List the angles from smallest to largest.', r'$∠A$, $∠B$, $∠C$', order(opp({'AB':20,'BC':13,'AC':16}))==['A','B','C'])
P(r'In $\triangle PQR$, $PQ=7$, $QR=18$, $PR=15$. Which angle is the largest? Which is the smallest?', r'$∠P$; $∠R$', 7<15<18)
P(r'$m∠A=81°$, $m∠B=36°$, $m∠C=63°$. List the sides from shortest to longest.', r'$\seg{AC}$, $\seg{AB}$, $\seg{BC}$', 81+36+63==180 and order({'BC':81,'AC':36,'AB':63})==['AC','AB','BC'])
P(r'$m∠A=44°$ and $m∠B=58°$. Which side of $\triangle ABC$ is the longest?', r'$\seg{AB}$ ($m∠C=78°$)', 180-44-58==78>58)
P(r'Can 8, 11, and 18 be the sides of a triangle? Why?', r'Yes, $8+11=19>18$.', 8+11>18)
P(r'Can 6, 10, and 16 be the sides of a triangle? Why?', r'No, $6+10=16$.', 6+10==16)
P(r'Two sides are 12 and 17. Find the possible lengths $x$ of the third side.', r'$5<x<29$', (17-12,17+12)==(5,29))
P(r'Two sides are 4 and 6. The third side is a whole number. List every possible length.', r'3, 4, 5, 6, 7, 8, 9', [n for n in range(1,30) if 6-4<n<10]==list(range(3,10)))
P(r'Two sides are $x$ and $4x$. The third side is 15. Find the possible values of $x$.', r'$3<x<5$', s1(5*x-15)==3 and s1(3*x-15)==5)
v=s1(3*x+5*x-20+2*x-180)
P(r'$m∠A=(3x)°$, $m∠B=(5x-20)°$, $m∠C=(2x)°$. Find the angles. Then name the longest side.', r'$x=20$; $60°$, $80°$, $40°$; $\seg{AC}$', v==20 and (3*v,5*v-20,2*v)==(60,80,40))
M(r'A student writes, “5, 9, 15 make a triangle, because $9+15>5$.” What went wrong?', r'Add the two \emph{shorter} lengths: $5+9=14<15$. They do not make a triangle.', 5+9<15)
W(r'Rosa lives 7 miles from school and 4 miles from the library. How far can the library be from the school? Rosa’s home, the school, and the library are not on one line.', r'more than 3 miles and less than 11 miles', (7-4,7+4)==(3,11))
W(r'A carpenter has boards of 3 ft, 4 ft, and 8 ft. Can the full boards make a triangle? Why?', r'No, $3+4=7<8$.', 3+4<8)
X(r'Can 7, 9, and 15 be the sides of a triangle?', r'yes, $16>15$', 7+9>15)
X(r'Two sides are 10 and 25. Find the possible lengths $x$ of the third side.', r'$15<x<35$', (25-10,25+10)==(15,35))
X(r'In $\triangle ABC$, $\seg{AB}$ is the longest side. Which angle is the largest?', r'$∠C$', set('ABC')-set('AB')=={'C'})

def third(a,b,t): return math.sqrt(a*a+b*b-2*a*b*math.cos(math.radians(t)))
T('12-077',split=3)
R(r'\textbf{Hinge:} two pairs of equal sides. The larger angle between them has the longer side across from it. The converse is also true. \textbf{Indirect proof:} assume the opposite. Find something impossible.')
def hinge(t,la='',lc='',nm='ABC',s=2.0,q=1.65):
    V=0j; P1=s*cis(0); P2=q*cis(t); return fig(poly(V,P1,P2),lb(V,'$%s$'%nm[0],200),lb(P1,'$%s$'%nm[1],330),lb(P2,'$%s$'%nm[2],90),tk(V,P1),tk(V,P2,2),ang(V,P1,P2,la) if la else '',sl(P1,P2,lc,V) if lc else '')
def pr2(a,b): return r'\par\vspace{4pt}{\centering '+a+r'\qquad '+b+r'\par}'
F(r'$AB=DE$ and $AC=DF$. $m∠A=(4x-6)°$, $m∠D=50°$, and $BC>EF$. Find the possible values of $x$.',[
 (r'm∠A>m∠D', r'Hinge \blkl: longer side, larger angle'),
 (r'4x-6>\blk,\quad x>\blk', r'Add 6. Divide by 4.'),
 (r'4x-6<180,\quad x<46.5', r'An angle of a triangle is less than $\blk°$.'),
 (r'\blk<x<46.5', r'Put both together.')], ['Converse','50','14','180','14'])
P(r'Compare $BC$ and $EF$.'+pr2(hinge(72,r'\footnotesize$72°$'),hinge(58,r'\footnotesize$58°$',nm='DEF')), r'$BC>EF$', third(1.7,1.3,72)>third(1.7,1.3,58))
P(r'Two triangles each have sides 11 and 15. The angles between them are $95°$ and $88°$. Which triangle has the longer third side?', r'the one with $95°$', third(11,15,95)>third(11,15,88))
P(r'$GH=KL$, $GJ=KM$, $HJ=21$, $LM=26$. Compare $m∠G$ and $m∠K$.', r'$m∠G<m∠K$', 21<26)
P(r'Two triangles have two pairs of equal sides. The angles between them are $(3x+6)°$ and $48°$. The first has the longer third side. Find the possible values of $x$.', r'$14<x<58$', s1(3*x+6-48)==14 and s1(3*x+6-180)==58)
P(r'Two triangles have two pairs of equal sides. The angles between them are $65°$ and $80°$. The third sides are $2x+1$ (opposite $65°$) and $3x-7$ (opposite $80°$). Find the values of $x$.', r'$x>8$', s1(2*x+1-(3*x-7))==8 and 2*9+1<3*9-7)
P(r'$AB=CB=9$, $m∠ABD=29°$, $m∠CBD=33°$. Compare $AD$ and $CD$. Why?', r'$AD<CD$. $BD=BD$, and $29°<33°$ (Hinge Theorem).', third(9,7,29)<third(9,7,33))
P(r'Write the first step of an indirect proof: “$x$ is less than 12.”', r'Assume $x\ge12$.', 'hand: words')
P(r'Write the first step of an indirect proof: “Lines $a$ and $b$ are not parallel.”', r'Assume $a∥b$.', 'hand: words')
P(r'Prove indirectly: if $5x-2\ne33$, then $x\ne7$.'+LINES%3, r'Assume $x=7$. Then $5(7)-2=33$. This contradicts $5x-2\ne33$. So $x\ne7$.', 5*7-2==33)
P(r'Prove indirectly: a triangle cannot have a right angle and an obtuse angle.'+LINES%3, r'Assume it has both. Their sum is more than $90°+90°=180°$. But all three angles add to $180°$. This is impossible, so the statement is true.', 90+91>180)
M(r'One triangle has sides 7, 10, 12. Another has sides 7, 9, 14. A student says, “$14>12$, so by the Hinge Converse the angle opposite 14 is larger.” What went wrong?', r'The theorem needs two pairs of equal sides. Here only 7 matches, because $10\ne9$.', len({7,10}&{7,9})==1)
W(r'Two cranes each have a 30 ft arm and a 20 ft base. The angle between arm and base is $62°$ on Crane A and $49°$ on Crane B. Which crane has its tip farther from the other end of the base?', r'Crane A', third(30,20,62)>third(30,20,49))
W(r'Kenji and Lucia each ride 5 km, turn, and ride 3 km. The angle at Kenji’s turn is $85°$. At Lucia’s turn it is $130°$. Who is farther from the start?', r'Lucia', third(5,3,130)>third(5,3,85))
X(r'Write the first step of an indirect proof: “$n$ is even.”', r'Assume $n$ is not even (it is odd).', 'hand: words')
X(r'$AB=DE$, $AC=DF$, $m∠A=47°$, $m∠D=51°$. Compare $BC$ and $EF$.', r'$BC<EF$', third(3,4,47)<third(3,4,51))
X(r'$AB=DE$, $AC=DF$, $BC=10$, $EF=8$. Compare $m∠A$ and $m∠D$.', r'$m∠A>m∠D$', 10>8)
