from api import *
def cv(a,b): return r'\begin{pmatrix}%s\\%s\end{pmatrix}'%(a,b)
def dg(r): return r*180/pi
def rd(d): return d*pi/180
def fig(s): return r'\par\vspace{3pt}{\centering '+s+r'\par}'
def TK(b,o=''): return r'\begin{tikzpicture}[font=\footnotesize,line cap=round,line join=round,>=Stealth'+o+']'+b+r'\end{tikzpicture}'
def rot(p,k): # k quarter turns anticlockwise about the origin
    w=complex(*p)*1j**(k%4); return (round(w.real),round(w.imag))
def about(p,c,k): q=rot((p[0]-c[0],p[1]-c[1]),k); return (q[0]+c[0],q[1]+c[1])
def ang(P,V,U): # angle PVU in degrees
    a=atan2(P[1]-V[1],P[0]-V[0])-atan2(U[1]-V[1],U[0]-V[0]); a=abs(dg(a))%360; return min(a,360-a)
from math import atan2,hypot
def circ(ang_,segs,marks,r=1.25,O=True,extra='',pts=None,skip=()):
    """circle with named points at the given degrees; marks = (from, vertex, to, label, distance)"""
    p={k:(r*cos(rd(v)),r*sin(rd(v))) for k,v in ang_.items()}; p['O']=(0,0); p.update(pts or {})
    s=r'\draw[semithick] (0,0) circle (%.3f);'%r
    for u in segs: s+=r'\draw (%.3f,%.3f)--(%.3f,%.3f);'%(*p[u[0]],*p[u[1]])
    for k,v in p.items():
        if k=='O' or k in skip: continue
        d=hypot(*v) or 1; s+=r'\node at (%.3f,%.3f){$%s$};'%(v[0]*(1+.2/d),v[1]*(1+.2/d),k)
    if O: s+=r'\fill (0,0) circle (1.2pt);'
    for a,v,b,l,d in marks:
        A,V_,B_=p[a],p[v],p[b]; t1=atan2(A[1]-V_[1],A[0]-V_[0]); t2=atan2(B_[1]-V_[1],B_[0]-V_[0]); w=(t2-t1)%(2*pi)
        if w>pi: t1,t2=t2,t1; w=2*pi-w
        s+=r'\draw[thin] (%.3f,%.3f) arc (%.2f:%.2f:.24);'%(V_[0]+.24*cos(t1),V_[1]+.24*sin(t1),dg(t1),dg(t1+w))
        m=t1+w/2; s+=r'\node[inner sep=0pt] at (%.3f,%.3f){\scriptsize$%s$};'%(V_[0]+d*cos(m),V_[1]+d*sin(m),l)
    return p,TK(s+extra)
def G(n,s,b=''): return r'\begin{tikzpicture}[x=%scm,y=%scm,>=Stealth]\draw[black!30,thin,step=1] (-%d,-%d) grid (%d,%d);\draw[semithick,<->] (-%s,0)--(%s,0) node[right]{\scriptsize$x$};\draw[semithick,<->] (0,-%s)--(0,%s) node[above]{\scriptsize$y$};\foreach \i in {2,4,...,%d}{\node[below,font=\tiny,inner sep=1.5pt] at (\i,0){\i};\node[left,font=\tiny,inner sep=1.5pt] at (0,\i){\i};}%s\end{tikzpicture}'%(s,s,n,n,n,n,n+.5,n+.5,n+.5,n+.5,n,b)

T('09-01',split=2)
R(r'Leave every arc on the page. Same distance from two points: the perpendicular bisector. Same distance from two lines: the angle bisector. Fixed distance from a point: a circle. Fixed distance from a line: two parallel lines. For a large drawing, use a clean sheet.')
F(r'$AB$ is 6 cm long. Find the points that are 4 cm from the line $AB$ and equidistant from $A$ and $B$. How far are they from $A$?', [
 (r'\text{Two lines, }\blk\text{ cm from }AB', r'Locus 1: one line on each side of $AB$'),
 (r'\text{Bisect }AB\text{: each half is }\blk\text{ cm.}', r'Locus 2: the perpendicular bisector'),
 (r'AX=\sqrt{3^2+4^2}=\blk\text{ cm}', r'The loci cross at two points, $X$ and $Y$.')], ['4','3','5'])
P(r'Construct the perpendicular bisector of $AB$. It cuts $AB$ at $M$. Measure $AM$.'+r'\par\vspace{1.5cm}'+TK(r'\draw[semithick] (0,0)--(6,0);\fill (0,0) circle (1.2pt) (6,0) circle (1.2pt);\node[below] at (0,0){$A$};\node[below] at (6,0){$B$};'), r'3 cm', 6/2==3)
P(r'Construct an angle of $60^\circ$ at $A$. Then bisect it to make $30^\circ$.'+r'\par\vspace{2.6cm}'+TK(r'\draw[semithick] (0,0)--(6,0);\fill (0,0) circle (1.2pt);\node[below] at (0,0){$A$};'), r'Two equal arcs, from $A$ and from the point on the line, give $60^\circ$. Equal arcs from the two points give the $30^\circ$ line.', 'hand: a drawing')
P(r'Construct triangle $ABC$ with $AB=6$ cm, $\angle ABC=90^\circ$ and $BC=4.5$ cm. Measure $AC$.', r'7.5 cm', near(hypot(6,4.5),7.5))
P(r'Construct parallelogram $ABCD$ with $AB=6$ cm, $AD=4$ cm and $\angle DAB=60^\circ$. Measure $BD$ to 1 decimal place.', r'5.3 cm', round(sqrt(36+16-2*6*4*cos(rd(60))),1)==5.3)
P(r'Construct a rhombus with diagonals 6 cm and 4 cm. Measure its side to 1 decimal place.\par\vspace{2.6cm}', r'3.6 cm', round(hypot(3,2),1)==3.6)
P(r'Construct a triangle with sides 3 cm, 4 cm and 5 cm, and its circumscribed circle. Measure the radius.', r'2.5 cm', 3**2+4**2==5**2 and 5/2==2.5)
P(r'The circle has centre $O$ and radius 1.5 cm. $OP=3.9$ cm. Construct a tangent from $P$. Measure it.'+fig(TK(r'\draw[semithick] (0,0) circle (1.5);\fill (0,0) circle (1.2pt) (3.9,0) circle (1.2pt);\node[left] at (0,0){$O$};\node[right] at (3.9,0){$P$};')), r'3.6 cm', near(sqrt(3.9**2-1.5**2),3.6))
P(r'$\angle ABC=60^\circ$. Construct the point $X$ inside the angle that is equidistant from $BA$ and $BC$ and is 3 cm from $B$. How far is $X$ from $BC$?'+fig(TK(r'\draw[semithick] (60:3)--(0,0)--(4,0);\node[left] at (0,0){$B$};\node[right] at (60:3){$A$};\node[right] at (4,0){$C$};')), r'1.5 cm', near(3*sin(rd(30)),1.5))
P(r'(JAMB style) The locus of points that are the same distance from two points $P$ and $Q$ is\wbopts{a circle}{an angle bisector}{two parallel lines}{the perpendicular bisector of $PQ$}', r'D', 'hand: definition in the lesson')
P(r'(WAEC style) On a clean sheet, construct triangle $ABC$ with $AB=6$ cm, $BC=5$ cm and $\angle ABC=60^\circ$. Measure $AC$. Construct the inscribed circle and measure its radius. Give 1 decimal place.', r'$AC=5.6$ cm; radius 1.6 cm', round(sqrt(31),1)==5.6 and near(36+25-2*30*cos(rd(60)),31) and round(.5*30*sin(rd(60))/((11+sqrt(31))/2),1)==1.6)
M(r'$AB$ is 7 cm long. To bisect $AB$, Zainab drew arcs of radius 3 cm from $A$ and from $B$. The arcs did not meet. What went wrong?', r'The radius must be more than half of $AB$: more than 3.5 cm.', 3<7/2 and 2*3<7)
W(r'Villages $P$ and $Q$ are 5 km apart. A borehole must be the same distance from both villages, and 4 km from $P$. How many places are possible? How far are they from the straight road $PQ$, to 1 decimal place?', r'2 places; 3.1 km', round(sqrt(16-2.5**2),1)==3.1)
X(r'A rhombus has diagonals 16 cm and 12 cm. Find its side.', r'10 cm', hypot(8,6)==10)
X(r'Describe the locus of points that are 5 cm from a point $O$.', r'A circle with centre $O$ and radius 5 cm', 'hand: definition')
X(r'$OP=17$ cm and the radius is 8 cm. Find the tangent from $P$.', r'15 cm', 17**2-8**2==15**2)

T('09-02',split=3)
R(r'Centre angle = \textbf{twice} the circumference angle on the same arc. Semicircle: $90^\circ$. Same segment: equal. Opposite angles of a cyclic quadrilateral: $180^\circ$. Tangent and radius: $90^\circ$. Tangent and chord: the angle in the alternate segment. $O$ is the centre.')
F(r'$AB$ is a diameter and $\angle BAC=32^\circ$. Find $\angle ABC$ and $\angle BOC$.', [
 (r'\angle ACB=\blk^\circ', r'Angle in a semicircle'),
 (r'\angle ABC=90^\circ-32^\circ=\blk^\circ', r'Angle sum of a triangle'),
 (r'\angle BOC=2\times 32^\circ=\blk^\circ', r'Centre angle on arc $BC$')], ['90','58','64'])
p,f=circ(dict(A=212,B=328,C=80),['AO','OB','AC','CB'],[('A','O','B',r'116^\circ',.42),('A','C','B','x',.42)])
P(r'Find $x$.'+fig(f), r'$58^\circ$', near(ang(p['A'],p['O'],p['B']),116) and near(ang(p['A'],p['C'],p['B']),58))
p,f=circ(dict(A=222,B=318,C=110),['AO','OB','AC','CB'],[('A','O','B','y',.4),('A','C','B',r'48^\circ',.62)])
P(r'Find $y$.'+fig(f), r'$96^\circ$', near(ang(p['A'],p['C'],p['B']),48) and near(ang(p['A'],p['O'],p['B']),96))
p,f=circ(dict(A=180,B=0,C=74),['AB','AC','CB'],[('B','A','C',r'37^\circ',.55),('A','B','C','x',.4)])
P(r'$AB$ is a diameter. Find $x$.'+fig(f), r'$53^\circ$', near(ang(p['B'],p['A'],p['C']),37) and near(ang(p['A'],p['B'],p['C']),53))
p,f=circ(dict(A=224,B=316,C=55,D=130),['AD','DB','AC','CB'],[('A','D','B',r'46^\circ',.62),('A','C','B','x',.42)],O=False)
P(r'Find $x$.'+fig(f), r'$46^\circ$', near(ang(p['A'],p['D'],p['B']),46) and near(ang(p['A'],p['C'],p['B']),46))
p,f=circ(dict(P=200,Q=274,R=348,S=78),['PQ','QR','RS','SP'],[('Q','P','S',r'82^\circ',.46),('P','Q','R',r'106^\circ',.42),('Q','R','S','r',.4),('R','S','P','s',.42)],O=False)
P(r'Find $r$ and $s$.'+fig(f), r'$r=98^\circ$, $s=74^\circ$', near(ang(p['Q'],p['P'],p['S']),82) and near(ang(p['P'],p['Q'],p['R']),106) and near(ang(p['Q'],p['R'],p['S']),98) and near(ang(p['R'],p['S'],p['P']),74))
A=(1.05*cos(rd(58)),1.05*sin(rd(58))); Pp=(1.05/cos(rd(58)),0)
p,f=circ(dict(A=58,B=-58),['OA','OB','AB','PA','PB'],[('A','P','B',r'64^\circ',.5)],r=1.05,pts=dict(P=Pp),extra=r'\node[left] at (0,0){$O$};')
P(r'$PA$ and $PB$ are tangents. Find $\angle AOB$ and $\angle OAB$.'+fig(f), r'$116^\circ$ and $32^\circ$', near(ang(p['O'],p['A'],p['P']),90) and near(ang(p['A'],p['P'],p['B']),64) and near(ang(p['A'],p['O'],p['B']),116) and near(ang(p['O'],p['A'],p['B']),32))
P(r'(JAMB style) Two opposite angles of a cyclic quadrilateral are $3x$ and $2x+30^\circ$. Find $x$.\wbopts{$10^\circ$}{$30^\circ$}{$36^\circ$}{$42^\circ$}', r'B ($30^\circ$)', solve(3*x+2*x+30-180)==[30])
P(r'$PT$ is a tangent to a circle of radius 7 cm, and $OP=25$ cm. Find $PT$.', r'24 cm', 25**2-7**2==24**2)
P(r'$C$ is on the \textbf{short} arc $AB$ and $\angle ACB=125^\circ$. Find the obtuse angle $AOB$.', r'$110^\circ$', 360-2*125==110)
p,f=circ(dict(T=-90,B=42,A=166),['TA','AB','BT'],[('Q','T','B',r'66^\circ',.5),('A','B','T',r'52^\circ',.5)],O=False,r=1.1,pts=dict(P=(-1.5,-1.1),Q=(1.5,-1.1)),skip=('P','Q','T'),extra=r'\draw (-1.5,-1.1)--(1.5,-1.1);\node[left] at (-1.5,-1.1){$P$};\node[right] at (1.5,-1.1){$Q$};\node[below] at (0,-1.1){$T$};')
P(r'(WAEC style) $PTQ$ is a tangent. Find $\angle TAB$ and $\angle ATB$.'+fig(f), r'$66^\circ$ and $62^\circ$', near(ang(p['Q'],p['T'],p['B']),66) and near(ang(p['A'],p['B'],p['T']),52) and near(ang(p['T'],p['A'],p['B']),66) and near(ang(p['A'],p['T'],p['B']),62))
M(r'$C$ is on the \textbf{short} arc $AB$ and the obtuse angle $AOB=140^\circ$. Joy wrote: $\angle ACB=140^\circ\div 2=70^\circ$. What went wrong? Write the correct answer.', r'$\angle ACB$ stands on the long arc, so use the reflex angle $360^\circ-140^\circ=220^\circ$. $\angle ACB=110^\circ$', (360-140)/2==110)
W(r'A carpenter puts the $90^\circ$ corner of a set square on the edge of a round table. The two sides of the set square cross the edge at $A$ and $B$. $AB=90$ cm. What is $AB$? Find the radius of the table.', r'$AB$ is a diameter (angle in a semicircle); 45 cm', 90/2==45)
W(r'A satellite is 10,000 km from the centre of the Earth. The radius of the Earth is 6,400 km. Find the length of a tangent from the satellite to the Earth, to the nearest km.', r'7,684 km', round(sqrt(10000**2-6400**2))==7684)
X(r'The centre angle is $88^\circ$. Find the circumference angle on the same arc.', r'$44^\circ$', 88/2==44)
X(r'One angle of a cyclic quadrilateral is $112^\circ$. Find the opposite angle.', r'$68^\circ$', 180-112==68)
X(r'$AB$ is a diameter, $C$ is on the circle, $\angle BAC=24^\circ$. Find $\angle ABC$.', r'$66^\circ$', 180-90-24==66)

T('09-03',split=3)
R(r'The perpendicular from the centre cuts a chord in half: $(\text{half chord})^2+d^2=r^2$. \; With an angle $\theta$ at the centre: chord $=2r\sin\dfrac{\theta}{2}$. \; Chords $AB$ and $CD$ that cross at $X$: $AX\times XB=CX\times XD$.')
F(r'The radius is 17 cm. A chord is 15 cm from the centre. Find its length.', [
 (r'(\text{half chord})^2=17^2-\blk^2', r'Pythagoras$\,$: $r$ is the hypotenuse.'),
 (r'(\text{half chord})^2=289-225=\blk', r''),
 (r'\text{Half chord}=\blk', r'Take the square root.'),
 (r'\text{Chord}=\blk\text{ cm}', r'Double it.')], ['15','64','8','16'])
P(r'$r=25$ cm and the chord is 7 cm from the centre. Find the chord.', r'48 cm', 2*sqrt(25**2-49)==48)
P(r'A chord of 40 cm is in a circle of radius 29 cm. How far is it from the centre?', r'21 cm', sqrt(29**2-20**2)==21)
P(r'A chord of 22 cm is 60 cm from the centre. Find the radius.', r'61 cm', hypot(11,60)==61)
P(r'$r=8$ cm and the chord is 5 cm from the centre. Find the chord to 1 decimal place.', r'12.5 cm', round(2*sqrt(64-25),1)==12.5)
P(r'$r=15$ cm and the angle at the centre is $110^\circ$. Find the chord to 1 decimal place.', r'24.6 cm', round(30*sin(rd(55)),1)==24.6)
P(r'(JAMB style) A chord of 18 cm is in a circle of radius 18 cm. Find the angle at the centre.\wbopts{$30^\circ$}{$45^\circ$}{$60^\circ$}{$90^\circ$}', r'C ($60^\circ$)', near(2*dg(asin(9/18)),60))
P(r'Chords $AB$ and $CD$ cross at $X$. $AX=6$ cm, $XB=10$ cm, $CX=4$ cm. Find $XD$ and $CD$.', r'$XD=15$ cm, $CD=19$ cm', 6*10/4==15 and 4+15==19)
P(r'Chords $AB$ and $CD$ cross at $X$. $AX=6$ cm, $XB=4$ cm and $CD=14$ cm. $CX$ is shorter than $XD$. Find $CX$ and $XD$.', r'2 cm and 12 cm', sorted(solve(x*(14-x)-24))==[2,12])
P(r'Parallel chords of 14 cm and 48 cm are on opposite sides of the centre of a circle of radius 25 cm. How far apart are they?', r'31 cm', sqrt(625-49)+sqrt(625-24**2)==31)
P(r'(WAEC style) $AB$ is a chord of 30 cm and $M$ is its midpoint. $C$ is on the circle, $MC$ is perpendicular to $AB$ and $MC=9$ cm. Find the radius.', r'17 cm', Q(15*15,9)+9==2*17)
M(r'A chord of 10 cm is in a circle of radius 13 cm. Amina wrote: $d^2=13^2-10^2=69$, so $d\approx 8.3$ cm. What went wrong? Write the correct distance from the centre.', r'Amina used the whole chord. Use half: $d^2=13^2-5^2=144$, so $d=12$ cm.', sqrt(169-25)==12)
W(r'A bridge has an arch that is part of a circle. The arch is 40 m wide. Its highest point is 8 m above the middle. Find the radius of the circle.', r'29 m', Q(20*20,8)+8==2*29)
W(r'A round water pipe has a radius of 50 cm. It is less than half full. The surface of the water is 80 cm wide. How deep is the water?', r'20 cm', 50-sqrt(50**2-40**2)==20)
X(r'$r=26$ cm. A chord is 10 cm from the centre. Find the chord.', r'48 cm', 2*sqrt(26**2-100)==48)
X(r'Chords cross at $X$. $AX=3$, $XB=8$, $CX=4$. Find $XD$.', r'6', 3*8/4==6)
X(r'$r=11$ cm; a chord makes $60^\circ$ at the centre. Find the chord.', r'11 cm', near(22*sin(rd(30)),11))

T('09-04',split=4)
R(r'$x$-axis: $(x,-y)$. \; $y$-axis: $(-x,y)$. \; $y=x$: $(y,x)$. \; $y=-x$: $(-y,-x)$. \; In $x=a$ or $y=b$, count the units to the mirror, then the same number on the other side. \; Translation: add the vector. The vector is image minus object.')
F(r'Reflect $(7,2)$ in the line $x=4$.', [
 (r'7-4=\blk', r'The point is this many units to the right of the mirror.'),
 (r'4-3=\blk', r'The image is the same distance to the left.'),
 (r'\text{Image }(\blk,\ \blk)', r'$y$ does not change.')], ['3','1','1','2'])
P(r'Reflect $(4,7)$ in the $x$-axis.', r'$(4,-7)$', tuple(sp.Matrix([[1,0],[0,-1]])*sp.Matrix([4,7]))==(4,-7))
P(r'Reflect $(-6,-2)$ in the $y$-axis.', r'$(6,-2)$', tuple(sp.Matrix([[-1,0],[0,1]])*sp.Matrix([-6,-2]))==(6,-2))
P(r'Reflect $(3,8)$ in the line $y=x$.', r'$(8,3)$', tuple(sp.Matrix([[0,1],[1,0]])*sp.Matrix([3,8]))==(8,3))
P(r'Reflect $(5,-4)$ in the line $y=-x$.', r'$(4,-5)$', tuple(sp.Matrix([[0,-1],[-1,0]])*sp.Matrix([5,-4]))==(4,-5))
P(r'Reflect $(2,3)$ in the line $x=5$.', r'$(8,3)$', 5+(5-2)==8)
P(r'(JAMB style) Reflect $(1,-3)$ in the line $y=2$.\wbopts{$(1,3)$}{$(1,5)$}{$(1,7)$}{$(3,-3)$}', r'C $(1,7)$', 2+(2-(-3))==7)
P(f'Translate $(-4,6)$ by ${cv(7,-2)}$.', r'$(3,4)$', (-4+7,6-2)==(3,4))
P(r'A translation sends $(3,-2)$ to $(-1,5)$. Find the vector. Then find the image of $(6,0)$.', f'${cv(-4,7)}$; $(2,7)$', (-1-3,5-(-2))==(-4,7) and (6-4,0+7)==(2,7))
P(r'Draw triangle $A(1,1)$, $B(4,1)$, $C(4,3)$. Reflect it in the $y$-axis. Write the image points.'+fig(G(5,.44)), r"$A'(-1,1)$, $B'(-4,1)$, $C'(-4,3)$", [(-u,v) for u,v in [(1,1),(4,1),(4,3)]]==[(-1,1),(-4,1),(-4,3)])
P(r'(WAEC style) $P(-4,1)$, $Q(-1,1)$, $R(-1,4)$. Draw $PQR$. Translate it by $'+cv(5,0)+r'$. Then reflect the image in the $x$-axis. Write the final points.'+fig(G(5,.44)), r'$(1,-1)$, $(4,-1)$, $(4,-4)$', [(u+5,-v) for u,v in [(-4,1),(-1,1),(-1,4)]]==[(1,-1),(4,-1),(4,-4)])
M(r'Nnamdi reflected $(2,-7)$ in the $x$-axis and wrote $(-2,-7)$. What went wrong? Write the correct image.', r'Nnamdi changed the sign of $x$. In the $x$-axis only $y$ changes sign: $(2,7)$', tuple(sp.Matrix([[1,0],[0,-1]])*sp.Matrix([2,-7]))==(2,7))
W(r'Ada stands 2 m in front of a flat mirror. Then Ada walks 0.5 m nearer to it. How far is Ada from the image in the mirror now?', r'3 m', 2*(2-.5)==3)
W(r'A robot arm moves a part from $(120,45)$ to $(85,70)$. The units are millimeters. Find the vector. It moves a second part from $(200,10)$ by the same vector. Where does it stop?', f'${cv(-35,25)}$; $(165,35)$', (85-120,70-45)==(-35,25) and (200-35,10+25)==(165,35))
X(r'Reflect $(-3,9)$ in the $x$-axis.', r'$(-3,-9)$', tuple(sp.Matrix([[1,0],[0,-1]])*sp.Matrix([-3,9]))==(-3,-9))
X(r'Reflect $(6,-1)$ in the line $y=x$.', r'$(-1,6)$', tuple(sp.Matrix([[0,1],[1,0]])*sp.Matrix([6,-1]))==(-1,6))
X(r'A translation sends $(2,9)$ to $(7,3)$. Find the vector.', f'${cv(5,-6)}$', (7-2,3-9)==(5,-6))

T('09-05',split=4)
R(r'About the origin: $90^\circ$ anticlockwise $(-y,x)$; $90^\circ$ clockwise $(y,-x)$; $180^\circ$ $(-x,-y)$. Enlargement with scale factor $k$: $(kx,ky)$; areas are multiplied by $k^2$. For another centre: subtract the centre, use the rule, add the centre back.')
F(r'Rotate $A(6,3)$ through $90^\circ$ anticlockwise about $C(2,1)$.', [
 (r'(6-2,\ 3-1)=(4,\blk)', r'Measure from the centre.'),
 (r'(4,2)\to(\blk,\blk)', r'Turn: $(x,y)\to(-y,x)$'),
 (r'(2-2,\ 1+4)=(\blk,\blk)', r'Add the centre back.')], ['2','$-2$','4','0','5'])
P(r'Rotate $(5,3)$ through $90^\circ$ anticlockwise about the origin.', r'$(-3,5)$', rot((5,3),1)==(-3,5))
P(r'Rotate $(5,3)$ through $90^\circ$ clockwise about the origin.', r'$(3,-5)$', rot((5,3),-1)==(3,-5))
P(r'Rotate $(-4,-7)$ through $180^\circ$ about the origin.', r'$(4,7)$', rot((-4,-7),2)==(4,7))
P(r'Rotate $(2,-6)$ through $270^\circ$ anticlockwise about the origin.', r'$(-6,-2)$', rot((2,-6),3)==(-6,-2))
P(r'Rotate $(4,1)$ through $90^\circ$ clockwise about $(1,3)$.', r'$(-1,0)$', about((4,1),(1,3),-1)==(-1,0))
P(r'Enlarge $(-3,5)$ from the origin with scale factor 4.', r'$(-12,20)$', (4*-3,4*5)==(-12,20))
P(r'(JAMB style) An enlargement from the origin sends $(4,-6)$ to $(-2,3)$. Find the scale factor.\wbopts{$-2$}{$-\frac{1}{2}$}{$\frac{1}{2}$}{$2$}', r'B ($-\frac{1}{2}$)', Q(-2,4)==Q(3,-6)==Q(-1,2))
P(r'Enlarge $(5,2)$ from the centre $(3,-1)$ with scale factor 2.', r'$(7,5)$', (3+2*(5-3),-1+2*(2+1))==(7,5))
P(r'A shape of area 7 square cm is enlarged with scale factor 5. Find the area of the image. What scale factor gives an area of 28 square cm?', r'175 square cm; 2', 7*25==175 and 7*2**2==28)
P(r'(WAEC style) Draw triangle $A(1,1)$, $B(3,1)$, $C(1,2)$. Rotate it through $90^\circ$ anticlockwise about the origin. Then enlarge the image from the origin with scale factor 2. Write the final points and the final area.'+fig(G(6,.37)), r'$(-2,2)$, $(-2,6)$, $(-4,2)$; 4 square units', [tuple(2*c for c in rot(q,1)) for q in [(1,1),(3,1),(1,2)]]==[(-2,2),(-2,6),(-4,2)] and Q(1,2)*2*1*4==4)
M(r'A rectangle is 3 cm by 2 cm. It is enlarged with scale factor 3. Grace wrote: area of the image $=6\times 3=18$ square cm. What went wrong? Write the correct area.', r'Areas are multiplied by $k^2=9$, not by $k$. The area is 54 square cm. (The sides are 9 cm and 6 cm.)', (3*3)*(2*3)==54==6*9)
W(r'The centre of a clock is the origin. The tip of the minute hand is at $(0,12)$. Where is the tip after 15 minutes, and after 30 minutes? Through what angle does the hand turn in 40 minutes?', r'$(12,0)$; $(0,-12)$; $240^\circ$', rot((0,12),-1)==(12,0) and rot((0,12),-2)==(0,-12) and 40*6==240)
W(r'A photo is 10 cm wide and 15 cm long. It is enlarged so that its width is 25 cm. Find the scale factor and the new length. How many times as large is the area?', r'2.5; 37.5 cm; 6.25 times', 25/10==2.5 and 15*2.5==37.5 and 2.5**2==6.25)
X(r'Rotate $(7,-2)$ through $180^\circ$ about the origin.', r'$(-7,2)$', rot((7,-2),2)==(-7,2))
X(r'Rotate $(1,6)$ through $90^\circ$ anticlockwise about the origin.', r'$(-6,1)$', rot((1,6),1)==(-6,1))
X(r'A shape of area 4 square cm is enlarged, $k=3$. Find the new area.', r'36 square cm', 4*9==36)

T('09-06',split=3)
AB,PQ=r'\overrightarrow{AB}',r'\overrightarrow{PQ}'
R(r'$\overrightarrow{AB}=\begin{pmatrix}x_2-x_1\\y_2-y_1\end{pmatrix}$: \textbf{end minus start}. \; Magnitude of $\begin{pmatrix}x\\y\end{pmatrix}$: $\sqrt{x^2+y^2}$. \; Angle with the $x$-direction: $\tan\theta=\dfrac{y}{x}$. Draw the vector to see which way it points.')
F(r'$A$ is $(2,3)$ and $B$ is $(8,11)$. Find $\overrightarrow{AB}$ and its magnitude.', [
 (r'\overrightarrow{AB}=\begin{pmatrix}8-2\\11-3\end{pmatrix}=\begin{pmatrix}\blk\\[7pt]\blk\end{pmatrix}', r'End minus start'),
 (r'|\overrightarrow{AB}|=\sqrt{36+\blk}=\blk\text{ units}', r'Square, add, then take the square root.')], ['6','8','64','10'])
P(r'$A$ is $(3,2)$ and $B$ is $(9,4)$. Find $\overrightarrow{AB}$.', f'${cv(6,2)}$', (9-3,4-2)==(6,2))
P(r'$P$ is $(5,-1)$ and $Q$ is $(-2,4)$. Find $\overrightarrow{PQ}$ and $\overrightarrow{QP}$.', f'${cv(-7,5)}$ and ${cv(7,-5)}$', (-2-5,4+1)==(-7,5))
P(f'$\\overrightarrow{{AB}}={cv(5,-4)}$ and $A$ is $(-1,6)$. Find $B$.', r'$(4,2)$', (-1+5,6-4)==(4,2))
P(r'Write $\overrightarrow{AB}$ and $\overrightarrow{CD}$ as column vectors.'+fig(TK(r'\draw[black!30,thin,step=1] (0,0) grid (8,6);\draw[->,very thick] (0,1)--(4,4);\draw[->,very thick] (8,5)--(5,0);\node[below right,inner sep=1.5pt] at (0,1){$A$};\node[above,inner sep=2pt] at (4,4){$B$};\node[above right,inner sep=1.5pt] at (8,5){$C$};\node[below,inner sep=2pt] at (5,0){$D$};',',x=.48cm,y=.48cm')), f'$\\overrightarrow{{AB}}={cv(4,3)}$, $\\overrightarrow{{CD}}={cv(-3,-5)}$', (4-0,4-1)==(4,3) and (5-8,0-5)==(-3,-5))
P(f'Find the magnitude of ${cv(9,-12)}$.', r'15', hypot(9,-12)==15)
P(f'Find the magnitude of ${cv(4,6)}$ as a surd.', r'$2\sqrt{13}$', sp.sqrt(16+36)==2*sp.sqrt(13))
P(f'(JAMB style) The vector ${cv("x",5)}$ has magnitude 13 and $x$ is positive. Find $x$.'+r'\wbopts{8}{12}{18}{144}', r'B (12)', set(solve(x**2+25-169))=={12,-12})
P(f'Find the angle that ${cv(3,5)}$ makes with the $x$-direction, to 1 decimal place.', r'$59.0^\circ$', round(dg(atan(5/3)),1)==59.0)
P(f'${cv("3x","y-2")}={cv(-9,4)}$. Find $x$ and $y$.', r'$x=-3$, $y=6$', solve([3*x+9,y-2-4])=={x:-3,y:6})
P(r'(WAEC style) $KLMN$ is a parallelogram with $K(1,0)$, $L(6,2)$ and $M(8,7)$. Find $N$. Then find $|\overrightarrow{KM}|$ to 2 decimal places.', r'$N(3,5)$; 9.90', (1+8-6,0+7-2)==(3,5) and round(hypot(7,7),2)==9.90)
M(f'Tola found the magnitude of ${cv(-6,8)}$ like this: '+r'\; $\sqrt{-36+64}=\sqrt{28}\approx 5.29$. What went wrong? Write the correct answer.', r'$(-6)^2$ is $36$, not $-36$. $\sqrt{36+64}=10$', hypot(-6,8)==10)
W(r'A ranger walks 8 km east and then 6 km north. How far is the ranger from the start, and on what bearing, to the nearest degree?', r'10 km, $053^\circ$', hypot(8,6)==10 and round(dg(atan(8/6)))==53)
W(r'A drone flies in a straight line from $(200,150)$ to $(500,550)$. The units are meters. How far does it fly? How long does it take at 10 m/s?', r'500 m; 50 s', hypot(300,400)==500 and 500/10==50)
X(f'Find the magnitude of ${cv(7,-24)}$.', r'25', hypot(7,24)==25)
X(r'Find the vector from $(1,5)$ to $(4,3)$.', f'${cv(3,-2)}$', (4-1,3-5)==(3,-2))
X(f'Find the angle that ${cv(6,6)}$ makes with the $x$-direction.', r'$45^\circ$', near(dg(atan(1)),45))

T('09-07',split=3)
a_v,b_v=cv(5,2),cv(-1,3)
R(r'Add or subtract top with top and bottom with bottom. To multiply by a number, multiply \textbf{both} components. $\overrightarrow{AB}+\overrightarrow{BC}=\overrightarrow{AC}$. \; $\overrightarrow{AB}=\overrightarrow{OB}-\overrightarrow{OA}$. \; Midpoint: $\overrightarrow{OM}=\frac12(\mathbf{a}+\mathbf{b})$.')
F(r'$\mathbf{p}=\begin{pmatrix}3\\1\end{pmatrix}$ and $\mathbf{q}=\begin{pmatrix}2\\4\end{pmatrix}$. Find $|2\mathbf{p}+\mathbf{q}|$.', [
 (r'2\mathbf{p}=\begin{pmatrix}\blk\\[7pt]2\end{pmatrix}', r'Multiply both components by 2.'),
 (r'2\mathbf{p}+\mathbf{q}=\begin{pmatrix}8\\[7pt]\blk\end{pmatrix}', r'Add $\mathbf{q}$.'),
 (r'\sqrt{64+36}=\blk', r'Find the magnitude last.')], ['6','6','10'])
V2=lambda *a: sp.Matrix(a)
a,b=V2(5,2),V2(-1,3)
P(f'$\\mathbf{{a}}={a_v}$ and $\\mathbf{{b}}={b_v}$. Find $\\mathbf{{a}}+\\mathbf{{b}}$ and $\\mathbf{{a}}-\\mathbf{{b}}$.', f'${cv(4,5)}$ and ${cv(6,-1)}$', a+b==V2(4,5) and a-b==V2(6,-1))
P(r'Use $\mathbf{a}$ and $\mathbf{b}$ from Problem 1. Find $2\mathbf{a}-3\mathbf{b}$.', f'${cv(13,-5)}$', 2*a-3*b==V2(13,-5))
P(r'Use $\mathbf{a}$ and $\mathbf{b}$ from Problem 1. Find $|\mathbf{a}+2\mathbf{b}|$ to 2 decimal places.', r'8.54', round(float((a+2*b).norm()),2)==8.54)
P(f'$\\overrightarrow{{AB}}={cv(4,-2)}$ and $\\overrightarrow{{BC}}={cv(1,14)}$. Find $\\overrightarrow{{AC}}$ and its magnitude.', f'${cv(5,12)}$; 13', V2(4,-2)+V2(1,14)==V2(5,12) and V2(5,12).norm()==13)
P(f'$\\overrightarrow{{OA}}={cv(2,-3)}$ and $\\overrightarrow{{OB}}={cv(9,21)}$. Find $\\overrightarrow{{AB}}$ and its magnitude.', f'${cv(7,24)}$; 25', V2(9,21)-V2(2,-3)==V2(7,24) and V2(7,24).norm()==25)
P(f'(JAMB style) Find $k$ if ${cv("k",-6)}$ is parallel to ${cv(3,2)}$.'+r'\wbopts{$-9$}{$-4$}{$4$}{$9$}', r'A ($-9$)', solve(2*x-(-6)*3)==[-9])
P(f'Find $x$ and $y$ if $x{cv(1,3)}+y{cv(2,-1)}={cv(8,3)}$.', r'$x=2$, $y=3$', solve([x+2*y-8,3*x-y-3])=={x:2,y:3})
P(f'$M$ is the midpoint of $AB$. $\\overrightarrow{{OA}}={cv(-5,2)}$ and $\\overrightarrow{{OB}}={cv(3,8)}$. Find $\\overrightarrow{{OM}}$.', f'${cv(-1,5)}$', (V2(-5,2)+V2(3,8))/2==V2(-1,5))
P(f'$\\overrightarrow{{AC}}={cv(6,1)}$ and $\\overrightarrow{{BC}}={cv(-2,5)}$. Find $\\overrightarrow{{AB}}$.', f'${cv(8,-4)}$', V2(8,-4)+V2(-2,5)==V2(6,1))
P(f'(WAEC style) The position vectors of $P$, $Q$ and $R$ are ${cv(1,2)}$, ${cv(4,8)}$ and ${cv(6,12)}$. Show that $P$, $Q$ and $R$ are on one straight line.', f'$\\overrightarrow{{PQ}}={cv(3,6)}$, $\\overrightarrow{{QR}}={cv(2,4)}=\\frac23\\overrightarrow{{PQ}}$: parallel, and both contain $Q$', V2(4,8)-V2(1,2)==V2(3,6) and V2(6,12)-V2(4,8)==V2(2,4)==V2(3,6)*Rational(2,3))
M(f'$\\mathbf{{a}}={cv(3,4)}$ and $\\mathbf{{b}}={cv(5,-12)}$. Chidi wrote: $|\\mathbf{{a}}+\\mathbf{{b}}|=5+13=18$. What went wrong? Find the correct answer to 1 decimal place.', f'Do not add the lengths. Add the vectors first: ${cv(8,-8)}$. Its magnitude is $\\sqrt{{128}}\\approx 11.3$.', V2(3,4)+V2(5,-12)==V2(8,-8) and round(sqrt(128),1)==11.3)
W(r'A boat moves straight across a river at 2.4 m/s. The water carries it down the river at 0.7 m/s. Find the real speed of the boat.', r'2.5 m/s', near(hypot(2.4,.7),2.5))
W(f'Two ropes pull a truck. The forces, in newtons, are ${cv(300,80)}$ and ${cv(180,60)}$. Find the resultant force and its magnitude.', f'${cv(480,140)}$; 500 newtons', V2(300,80)+V2(180,60)==V2(480,140) and hypot(480,140)==500)
X(f'Find ${cv(6,-1)}+{cv(-2,4)}$.', f'${cv(4,3)}$', V2(6,-1)+V2(-2,4)==V2(4,3))
X(f'Find $3{cv(2,-5)}$.', f'${cv(6,-15)}$', 3*V2(2,-5)==V2(6,-15))
X(f'Find $k$ if ${cv(10,"k")}$ is parallel to ${cv(2,3)}$.', r'$k=15$', solve(2*x-30)==[15])
