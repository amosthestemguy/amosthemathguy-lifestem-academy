from api import *
import api as _api
# ° may be typed in every text
def _w(name):
    f=getattr(_api,name); d=lambda s: s.replace('°',r'\degree{}') if isinstance(s,str) else [tuple(map(d,v)) if isinstance(v,tuple) else d(v) for v in s] if isinstance(s,list) else s
    return lambda *v: f(*[d(u) for u in v])
R,F,P,M,W,X=[_w(n) for n in 'RFPMWX']
G0=r'{\input{foundations/geo11}\colorlet{navy}{black}\colorlet{orange}{black!60}\colorlet{side}{black!55}'
def pic(t): return r'\par\vspace{4pt}\hspace*{1.6em}'+G0+t+'}'
def fig(t,o=''): return pic(r'\begin{tikzpicture}[g'+(','+o if o else '')+']'+t+r'\end{tikzpicture}')
def wide(t): return r'\par\vspace{4pt}\noindent '+G0+r'\begin{tikzpicture}[g]'+t+r'\end{tikzpicture}}'
def gpl(t,l): return pic(r'\gpl{%s}{%s}'%(t,l))
def grid(d,x0,x1,y0,y1,s=.45):
    lab=''.join(r'\node[below,font=\tiny,inner sep=1.5pt]at(%d,0){$%d$};'%(i,i) for i in range(x0,x1+1) if i and i%2==0)+''.join(r'\node[left,font=\tiny,inner sep=1.5pt]at(0,%d){$%d$};'%(i,i) for i in range(y0,y1+1) if i and i%2==0)
    return pic(r'\begin{tikzpicture}[x=%scm,y=%scm,font=\small]\draw[black!35,thin,step=1](%d,%d)grid(%d,%d);\draw[semithick,->,>=Stealth](%d,0)--(%s,0);\draw[semithick,->,>=Stealth](0,%d)--(0,%s);'%(s,s,x0,y0,x1,y1,x0,x1+.7,y0,y1+.7)+lab+d+r'\end{tikzpicture}')
DIR=['N','NE','E','SE','S','SW','W','NW']
def turn(a,deg): return DIR[(DIR.index(a)+deg//45)%8]
def on(s): return solve(s,x)

T('11-01',split=2)
R(r'Full turn $360°$, half turn $180°$, quarter turn $90°$. Acute: less than $90°$. Obtuse: between $90°$ and $180°$. Reflex: more than $180°$. Complement: make $90°$. Supplement: make $180°$.')
F(r'You face southeast (SE). You turn $135°$ counterclockwise. Which way do you face now?', [
 (r'360\div 8=\blk°', r'8 directions. The angle between two of them'),
 (r'135\div 45=\blk\text{ steps}', r'Each step is $45°$.'),
 (r'\text{SE}\to\text{E}\to\blk\to\blk', r'Counterclockwise: go the other way from a clock.')], ['45','3','NE','N'])
P(r'Is the top of the water in a still lake horizontal or vertical? Is a hanging rope horizontal or vertical?', r'horizontal; vertical', 'hand: meaning of the words')
P(r'What kind of angle is each one: $37°$, $155°$, $90°$ and $265°$?', r'acute, obtuse, right, reflex', 37<90<155<180<265<360)
P(r'Measure this angle with a protractor. What kind of angle is it?'+fig(r'\draw[navy](3,0)--(0,0)--(125:2.7);\coordinate(O)at(0,0);\garc{O}{0}{125}{.4}{.7}{}'), r'$125°$; obtuse', 90<125<180)
P(r'Use a protractor. Draw an angle of $70°$ at $A$.'+fig(r'\useasboundingbox(-.4,-.4)rectangle(4.6,3);\draw[navy](0,0)--(4.3,0);\fill(0,0)circle(1.6pt);\node[below]at(0,0){$A$};'), r'Check it with the protractor: $70°$', 'hand: drawing')
P(r'Find the complement and the supplement of $27°$.', r'$63°$ and $153°$', (90-27,180-27)==(63,153))
P(r'Through what angle does the minute hand turn in 35 minutes?', r'$210°$', 35*Q(360,60)==210)
P(r"Through what angle does the hour hand turn from 1 o'clock to 6 o'clock?", r'$150°$', (6-1)*30==150)
P(r'You face south and turn $90°$ counterclockwise. Which way do you face?', r'east', turn('S',-90)=='E')
P(r'You face northwest and turn $135°$ clockwise. Which way do you face?', r'east', turn('NW',135)=='E')
P(r'Two angles are supplementary. One is 5 times the other. Find them.', r'$30°$ and $150°$', on(x+5*x-180)==[30])
M(r'Ben measured this angle and wrote $130°$. What went wrong? What is the correct size?'+fig(r'\draw[navy](2.6,0)--(0,0)--(50:2.2);\coordinate(O)at(0,0);\garc{O}{0}{50}{.4}{.7}{}'), r'Ben read the wrong row of numbers. The angle is acute: $180-130=50°$', 180-130==50<90)
W(r'The arm of a crane points west. It turns $225°$ clockwise. Which way does it point now?', r'southeast', turn('W',225)=='SE')
W(r'Earth makes one full turn in 24 hours. Through what angle does it turn in 1 hour? In 5 hours?', r'$15°$; $75°$', Q(360,24)==15 and 5*15==75)
X(r'Find the supplement of $118°$.', r'$62°$', 180-118==62)
X(r'You face north and turn $135°$ clockwise. Which way do you face?', r'southeast', turn('N',135)=='SE')
X(r'Through what angle does the minute hand turn in 25 minutes?', r'$150°$', 25*6==150)

T('11-02',split=3)
R(r'Angles on a line add to $180°$. Angles at a point add to $360°$. Vertical angles are equal.')
F(r'Three angles on a line are $(x+15)°$, $3x°$ and $45°$. Find $x$ and all three angles.', [
 (r'(x+15)+3x+45=\blk', r'Angles on a line'),
 (r'\blk\,x+60=180', r'Add like terms.'),
 (r'x=\blk', r'Subtract 60. Divide by 4.'),
 (r'\blk°,\ \blk°,\ 45°', r'Put in $x$. Check that they add to $180°$.')], ['180','4','30','45','90'])
P(r'Two angles on a line are $134°$ and $x°$. Find $x$.', r'$x=46$', 180-134==46)
P(r'Find $x$.'+fig(r'\gfan{57/$57°$,139/$x°$,180/$41°$}'), r'$x=82$', 180-57-41==82==139-57)
P(r'Find $x$.'+fig(r'\gfan[1.4]{85/$85°$,215/$130°$,360/$x°$}'), r'$x=145$', 360-85-130==145)
P(r'Find $a$, $b$ and $c$.'+fig(r'\gcross{56}{$56°$}{$a$}{$b$}{$c$}'), r'$a=124°$, $b=56°$, $c=124°$', 180-56==124)
P(r'Eight equal angles meet at a point. Find the size of each.', r'$45°$', Q(360,8)==45)
P(r'Two angles on a line are $4x°$ and $5x°$. Find both angles.', r'$80°$ and $100°$', on(9*x-180)==[20])
P(r'Two angles are on a line. One is $26°$ more than the other. Find them.', r'$77°$ and $103°$', on(2*x+26-180)==[77])
P(r'Four angles at a point are $x°$, $2x°$, $2x°$ and $3x°$. Find $x$.', r'$x=45$', on(8*x-360)==[45])
P(r'Vertical angles are $(5x-10)°$ and $(3x+24)°$. Find $x$ and the angle.', r'$x=17$; $75°$', on(5*x-10-3*x-24)==[17] and 5*17-10==75)
P(r'Two lines cross. One angle is 4 times the angle next to it. Find all four angles.', r'$36°$, $144°$, $36°$, $144°$', on(5*x-180)==[36])
M(r'Two straight lines cross. One angle is $65°$. Mei wrote that the angle \textbf{next to} it is also $65°$. What went wrong? Find the other three angles.', r'Only the angle across is equal. The next one is on a line: $180-65=115°$. The angles are $115°$, $65°$, $115°$.', 180-65==115 and 2*(65+115)==360)
W(r'A pie chart shows how students travel to school. The parts for walking, bus and bicycle are $144°$, $90°$ and $72°$. The rest is car. Find its angle. What percent of the students come by car?', r'$54°$; $\frac{54}{360}=15\%$', 360-144-90-72==54 and Q(54,360)==Q(15,100))
W(r'A wind turbine has 3 equal blades. What is the angle between two blades? The blades make 15 full turns each minute. Through what angle do they turn in 1 second?', r'$120°$; $90°$', Q(360,3)==120 and Q(15*360,60)==90)
X(r'Two angles on a line are $97°$ and $x°$. Find $x$.', r'$x=83$', 180-97==83)
X(r'Three angles at a point are $140°$, $125°$ and $x°$. Find $x$.', r'$x=95$', 360-140-125==95)
X(r'Vertical angles are $(x+40)°$ and $3x°$. Find $x$.', r'$x=20$', on(x+40-3*x)==[20])

T('11-03',split=3)
R(r'When a line crosses two parallel lines: corresponding angles (F) are equal. Alternate angles (Z) are equal. Co-interior angles (C) add to $180°$.')
F(r'Two co-interior angles are $(3x+10)°$ and $(2x+5)°$. Find $x$ and both angles.', [
 (r'(3x+10)+(2x+5)=\blk', r'Co-interior angles'),
 (r'5x+\blk=180', r'Add like terms.'),
 (r'x=\blk', r'Subtract 15. Divide by 5.'),
 (r'\blk°\text{ and }\blk°', r'Put in $x$. Check that they add to $180°$.')], ['180','15','33','109','71'])
P(r'Which angle is corresponding to $d$? Which is alternate to $e$? Which is co-interior with $c$?'+gpl(60,'1/$a$,2/$b$,3/$c$,4/$d$,5/$e$,6/$f$,7/$g$,8/$h$'), r'$h$; $d$; $e$', 'hand: read from the drawing')
P(r'Find $x$. Name the kind of angles.'+gpl(62,r'4/$118°$,5/$2x°$'), r'$x=59$; alternate angles', on(2*x-118)==[59] and 180-62==118)
P(r'Use the picture in Problem 1. $b=55°$. Find $a$, $f$ and $h$.', r'$a=125°$, $f=55°$, $h=125°$', 180-55==125)
P(r'Find $x$. Name the kind of angles.'+gpl(73,r'3/$x°$,5/$107°$'), r'$x=73$; co-interior angles', 180-107==73)
P(r'Two corresponding angles are $(2x+20)°$ and $84°$. Find $x$.', r'$x=32$', on(2*x+20-84)==[32])
P(r'Two alternate angles are $(5x-20)°$ and $(3x+16)°$. Find $x$ and the angles.', r'$x=18$; both are $70°$', on(2*x-36)==[18] and 5*18-20==70)
P(r'Two co-interior angles are $(4x+8)°$ and $(2x+22)°$. Find both.', r'$108°$ and $72°$', on(6*x+30-180)==[25] and (4*25+8,2*25+22)==(108,72))
P(r'The line through $A$ is parallel to $BC$. Find $p$, $q$ and angle $BAC$.'+fig(r'\gtri{3.2}{42}{73}\draw[orange,gpar]($(C)+(-1.7,0)$)--($(C)+(1.5,0)$);\draw[navy,gpar](A)--(B);\node[below left,inner sep=1pt]at(A){$B$};\node[below right,inner sep=1pt]at(B){$C$};\node[above]at(C){$A$};\garc{A}{0}{42}{.3}{.8}{$42°$}\garc{B}{107}{180}{.3}{.65}{$73°$}\garc{C}{180}{222}{.3}{.7}{$p$}\garc{C}{287}{360}{.3}{.6}{$q$}'), r'$p=42°$, $q=73°$, angle $BAC=65°$', 180-42-73==65)
P(r'$AB$ is parallel to $CD$. Find angle $BED$. (Draw a line through $E$ parallel to $AB$.)'+fig(r'\coordinate(B)at(0,0);\coordinate(E)at(-40:1.7);\coordinate(D)at($(E)+(245:1.4)$);\draw[navy,gpar](B)--(2.6,0);\draw[navy,gpar](D)--+(2,0);\draw[navy](B)--(E)--(D);\node[left]at(B){$B$};\node[right]at(2.6,0){$A$};\node[left]at(D){$D$};\node[right]at($(D)+(2,0)$){$C$};\node[right]at(E){$E$};\garc{B}{-40}{0}{.4}{1.05}{$40°$}\garc{D}{0}{65}{.3}{.7}{$65°$}'), r'$40+65=105°$', (180-(-40+180))+65==105)
P(r'One angle of a parallelogram is $x°$. The angle next to it is $(x+36)°$. Opposite sides are parallel. Find both angles.', r'$72°$ and $108°$', on(2*x+36-180)==[72])
M(r'Liam said, ``The lines are parallel, so $x=115$.\textquotedblright\ What went wrong? Find $x$.'+gpl(65,r'4/$115°$,6/$x°$'), r'These are co-interior angles. They add to $180°$: $x=180-115=65$', 180-115==65)
W(r'The white lines of a \ifng{car park}{parking lot} are parallel. Each line meets the \ifng{kerb}{curb} at $63°$ on one side. What angle does it make with the \ifng{kerb}{curb} on the other side? What angle does the next line make?', r'$180-63=117°$; the same two angles, $63°$ and $117°$', 180-63==117)
W(r'About 240 BC Eratosthenes in Egypt used parallel rays of the Sun. Alternate angles showed him that the angle at the center of Earth between two cities was $7.2°$. How many of these angles make $360°$? The cities are about 800 km apart. How far is it round Earth?', r'$360\div 7.2=50$; $50\times 800=40{,}000$ km', 360/Q(72,10)==50 and 50*800==40000)
X(r'Two alternate angles are $5x°$ and $95°$. Find $x$.', r'$x=19$', on(5*x-95)==[19])
X(r'Two co-interior angles are $x°$ and $124°$. Find $x$.', r'$x=56$', 180-124==56)
X(r'Two corresponding angles are $(x+12)°$ and $60°$. Find $x$.', r'$x=48$', on(x+12-60)==[48])

T('11-04',split=3)
R(r'The three angles of a triangle add to $180°$. Two equal sides: two equal base angles. An exterior angle equals the two far inside angles added.')
F(r'The angles of a triangle are $(x+20)°$, $(2x-10)°$ and $50°$. Find $x$ and all three angles.', [
 (r'(x+20)+(2x-10)+50=\blk', r'The angles of a triangle'),
 (r'\blk\,x+\blk=180', r'Add like terms.'),
 (r'x=\blk', r'Subtract 60. Divide by 3.'),
 (r'\blk°,\ \blk°,\ 50°', r'Put in $x$. Check the sum.')], ['180','3','60','40','60','70'])
P(r'A triangle has sides of 7 cm, 7 cm and 4 cm. Name it by its sides.', r'isosceles', len({7,7,4})==2)
P(r'Two angles of a triangle are $48°$ and $67°$. Find the third. Name the triangle by its angles.', r'$65°$; acute', 180-48-67==65<90)
P(r'Find $x$.'+fig(r'\gtri{3.4}{90}{28}\gsq{A}{0}\garc{B}{152}{180}{.4}{1}{$28°$}\garc{C}{270}{332}{.3}{.65}{$x°$}'), r'$x=62$', 180-90-28==62)
P(r'Find $x$.'+fig(r'\gtri{1.7}{72}{72}\path[gt1](A)--(C);\path[gt1](B)--(C);\garc{A}{0}{72}{.25}{.55}{$72°$}\garc{C}{252}{288}{.35}{1.1}{$x°$}'), r'$x=36$', 180-2*72==36)
P(r'The top angle of an isosceles triangle is $84°$. Find each base angle.', r'$48°$', Q(180-84,2)==48)
P(r'The angles of a triangle are in the ratio $1:4:5$. Find them.', r'$18°$, $72°$, $90°$', [k*Q(180,10) for k in (1,4,5)]==[18,72,90])
P(r'Find $y$.'+fig(r'\gtri{2.6}{52}{67}\draw[navy](B)--+(1.2,0);\gA{$52°$}\gC{$61°$}\garc{B}{0}{113}{.3}{.6}{$y°$}'), r'$y=113$', 52+61==113)
P(r'Find $x$ and both far angles.'+fig(r'\gtri{4.4}{40}{55}\draw[navy](B)--+(1.1,0);\gA{$x°$}\garc{C}{220}{305}{.3}{1.35}{$(2x+5)°$}\garc{B}{0}{125}{.3}{.65}{$125°$}'), r'$x=40$; $40°$ and $85°$', on(3*x+5-125)==[40] and 2*40+5==85)
P(r'$AB$ goes through the center. Find angle $B$.'+fig(r'\coordinate(A)at(-1.3,0);\coordinate(B)at(1.3,0);\coordinate(C)at(82:1.3);\draw[side](0,0)circle(1.3);\draw[navy](A)--(B)--(C)--cycle;\fill(0,0)circle(1.3pt);\garc{A}{0}{41}{.35}{.85}{$41°$}\garc{B}{131}{180}{.3}{.45}{}\node[left]at(A){$A$};\node[right]at(B){$B$};\node[above,inner sep=2pt]at(C){$C$};'), r'$49°$', 180-90-41==49)
P(r'In triangle $ABC$, $B$ is 3 times $A$, and $C$ is $30°$ more than $A$. Find all three angles.', r'$A=30°$, $B=90°$, $C=60°$', on(5*x+30-180)==[30])
M(r'Each base angle of an isosceles triangle is $50°$. Sara found the top angle like this: \; $180-50=130$, $130\div 2=65°$. What went wrong? Write the correct answer.', r'There are \textbf{two} base angles of $50°$. The top angle is $180-100=80°$.', 180-2*50==80)
W(r'A radio mast stands straight up on flat ground. A wire goes from its top to the ground and makes $64°$ with the ground. What angle does the wire make with the mast?', r'$26°$', 180-90-64==26)
W(r'A bridge is held by two equal beams that meet at the top. Each beam makes $48°$ with the flat road. What is the angle between the beams?', r'$84°$', 180-2*48==84)
X(r'Two angles of a triangle are $39°$ and $81°$. Find the third.', r'$60°$', 180-39-81==60)
X(r'The top angle of an isosceles triangle is $30°$. Find each base angle.', r'$75°$', Q(150,2)==75)
X(r'The angles of a triangle are $x°$, $4x°$ and $4x°$. Find $x$.', r'$x=20$', on(9*x-180)==[20])

T('11-05',split=3)
R(r'Name the shape first. Then use its facts. Parallelogram: opposite angles are equal; angles next to each other add to $180°$. The four angles of every quadrilateral add to $360°$.')
F(r'Two angles next to each other in a parallelogram are $(4x+10)°$ and $(2x+20)°$. Find $x$ and all four angles.', [
 (r'(4x+10)+(2x+20)=\blk', r'Next to each other'),
 (r'6x=\blk,\quad x=\blk', r'Subtract 30. Divide by 6.'),
 (r'\blk°,\ \blk°,\ 110°,\ 70°', r'Opposite angles are equal.')], ['180','150','25','110','70'])
P(r'A parallelogram has 4 right angles. Its sides are 9 cm and 4 cm. Name it.', r'rectangle', 9!=4)
P(r'A shape has two pairs of equal sides. The equal sides are next to each other. Its opposite sides are not equal. Name it.', r'kite', 'hand: definition')
h=1.5
cot=lambda d:1/tan(d*pi/180)
P(r'$ABCD$ is a parallelogram. Find angles $B$, $C$ and $D$.'+fig(r'\coordinate(A)at(0,0);\coordinate(B)at(2.9,0);\coordinate(D)at(72:1.6);\coordinate(C)at($(B)+(D)$);\draw[navy](A)--(B)--(C)--(D)--cycle;\path[gpar](A)--(B);\path[gpar](D)--(C);\path[gparr](A)--(D);\path[gparr](B)--(C);\garc{A}{0}{72}{.3}{.72}{$72°$}\node[below left,inner sep=1.5pt]at(A){$A$};\node[below right,inner sep=1.5pt]at(B){$B$};\node[above right,inner sep=1.5pt]at(C){$C$};\node[above left,inner sep=1.5pt]at(D){$D$};'), r'$108°$, $72°$, $108°$', 180-72==108)
P(r'$AB$ is parallel to $DC$. Find angles $C$ and $D$.'+fig(r'\coordinate(A)at(0,0);\coordinate(B)at(3.7,0);\coordinate(D)at(%.3f,1.5);\coordinate(C)at(%.3f,1.5);\draw[navy](A)--(B)--(C)--(D)--cycle;\path[gpar](A)--(B);\path[gpar](D)--(C);\garc{A}{0}{64}{.3}{.72}{$64°$}\garc{B}{127}{180}{.3}{.75}{$53°$}\node[below left,inner sep=1.5pt]at(A){$A$};\node[below right,inner sep=1.5pt]at(B){$B$};\node[above right,inner sep=1.5pt]at(C){$C$};\node[above left,inner sep=1.5pt]at(D){$D$};'%(h*cot(64),3.7-h*cot(53))), r'$C=127°$, $D=116°$', (180-53,180-64)==(127,116))
P(r'The perimeter of a rhombus is 52 cm. Find each side.', r'13 cm', Q(52,4)==13)
P(r'A kite has two equal angles of $110°$. The top angle is $50°$. Find the bottom angle.', r'$90°$', 360-220-50==90)
P(r'One angle of a rhombus is $118°$. Find the angle next to it. Find the angle between a side and the diagonal from the $118°$ corner.', r'$62°$; $59°$', 180-118==62 and Q(118,2)==59)
P(r'Two opposite angles of a parallelogram are $(6x-15)°$ and $(4x+25)°$. Find $x$ and all four angles.', r'$x=20$; $105°$, $75°$, $105°$, $75°$', on(2*x-40)==[20] and 6*20-15==105)
P(r'$P$, $Q$, $R$ and $S$ are on a circle, in order. Angle $P=98°$ and angle $Q=81°$. Find angles $R$ and $S$ of $PQRS$.', r'$R=82°$, $S=99°$', (180-98,180-81)==(82,99))
P(r'Plot $A(1,0)$, $B(5,1)$, $C(6,4)$ and $D(2,3)$. Use the middles of $AC$ and $BD$. Is $ABCD$ a parallelogram?'+grid('',0,7,0,5,.42), r'Yes. Both middles are $(3.5,\,2)$.', (Q(1+6,2),Q(0+4,2))==(Q(5+2,2),Q(1+3,2))==(Q(7,2),2))
M(r'In a trapezoid, $AB$ is parallel to $DC$ and angle $A=70°$. Pat wrote $D=70°$, ``because the sides are parallel.\textquotedblright\ What went wrong? Find $D$.', r'$A$ and $D$ are on one slanted side. They are co-interior and add to $180°$: $D=110°$', 180-70==110)
W(r'A builder marks out a floor. The opposite sides are equal: 5 m and 4 m. One diagonal is 6.2 m and the other is 6.6 m. Is the floor a rectangle? Why?', r'No. The diagonals of a rectangle are equal.', Q('6.2')!=Q('6.6'))
W(r'A car jack is a rhombus with sides of 18 cm. The angle at the top is $76°$. Find the angle at each side. Find the total length of the four bars.', r'$104°$; 72 cm', 180-76==104 and 4*18==72)
X(r'One angle of a parallelogram is $57°$. Find the other three.', r'$123°$, $57°$, $123°$', 180-57==123)
X(r'Three angles of a kite are $95°$, $95°$ and $60°$. Find the fourth.', r'$110°$', 360-190-60==110)
X(r'A rhombus has sides of 8.5 cm. Find its perimeter.', r'34 cm', 4*Q(17,2)==34)

def poly(angs,lens):
    "corners of a polygon with these inside angles; the last two sides are worked out so that it closes"
    d=0; ds=[]; 
    for v in angs[1:]+angs[:1]: ds.append(d*pi/180); d+=180-v
    n=len(angs); px=sum(l*cos(u) for l,u in zip(lens,ds)); py=sum(l*sin(u) for l,u in zip(lens,ds)); a,b=ds[n-2],ds[n-1]
    D=cos(a)*sin(b)-cos(b)*sin(a); l1=(-px*sin(b)+py*cos(b))/D; l2=(-cos(a)*py+sin(a)*px)/D; assert l1>0 and l2>0 and near(d,360)
    pts=[(0,0)]
    for l,u in zip(lens+[l1],ds): pts.append((pts[-1][0]+l*cos(u),pts[-1][1]+l*sin(u)))
    return pts
def polyfig(angs,lens,labs,s=1):
    p=poly(angs,lens); n=len(p); cx=sum(q[0] for q in p)/n; cy=sum(q[1] for q in p)/n; t=r'\draw[navy]'+'--'.join('(%.3f,%.3f)'%q for q in p)+'--cycle;'
    for i,(q,l) in enumerate(zip(p,labs)):
        u=[(p[j][0]-q[0],p[j][1]-q[1]) for j in ((i+1)%n,i-1)]; u=[(e/math.hypot(e,g),g/math.hypot(e,g)) for e,g in u]; b=(u[0][0]+u[1][0],u[0][1]+u[1][1]); m=math.hypot(*b); w=.5
        t+=r'\node[inner sep=0pt]at(%.3f,%.3f){%s};'%(q[0]+b[0]/m*w,q[1]+b[1]/m*w,l)
    return fig(t)
T('11-06',split=3)
R(r'The interior angles of a polygon with $n$ sides add to $(n-2)\times 180°$. The exterior angles always add to $360°$. Interior and exterior angles are on a line: they add to $180°$.')
F(r'Find each interior angle of a regular decagon (10 sides). Check it with the exterior angle.', [
 (r'(10-\blk)\times 180=\blk°', r'The sum of the interior angles'),
 (r'1{,}440\div 10=\blk°', r'10 equal angles'),
 (r'360\div 10=\blk°', r'Each exterior angle'),
 (r'180-36=144°', r'Check: interior and exterior are on a line.')], ['2','1,440','144','36'])
P(r'Three angles of a quadrilateral are $92°$, $68°$ and $115°$. Find the fourth.', r'$85°$', 360-92-68-115==85)
P(r'Find $x$.'+polyfig([100,125,95,120,100],[2.1,1.5,1.7],[r'$100°$',r'$125°$',r'$95°$',r'$120°$',r'$x°$']), r'$x=100$', 540-100-125-95-120==100)
P(r'Find the sum of the interior angles of a heptagon (7 sides).', r'$900°$', (7-2)*180==900)
P(r'Find the sum of the interior angles of a polygon with 14 sides.', r'$2{,}160°$', 12*180==2160)
P(r'The interior angles of a polygon add to $1{,}980°$. How many sides does it have?', r'13', Q(1980,180)+2==13)
P(r'Find each exterior angle and each interior angle of a regular polygon with 20 sides.', r'$18°$ and $162°$', Q(360,20)==18 and Q(18*180,20)==162)
P(r'Each exterior angle of a regular polygon is $15°$. How many sides does it have?', r'24', Q(360,15)==24)
P(r'Each interior angle of a regular polygon is $168°$. How many sides does it have?', r'30', Q(360,180-168)==30)
P(r'The angles of a quadrilateral are $(x+10)°$, $2x°$, $(3x-20)°$ and $(x+20)°$. Find $x$ and the largest angle.', r'$x=50$; $130°$', on(7*x+10-360)==[50] and max(60,100,130,70)==130 and 60+100+130+70==360)
P(r'Each interior angle of a regular polygon is 8 times its exterior angle. How many sides does it have?', r'18', on(9*x-180)==[20] and Q(360,20)==18)
M(r'Nora wrote that the interior angles of a hexagon add to $6\times 180=1{,}080°$. What went wrong? Write the correct answer.', r'A hexagon cuts into 4 triangles from one corner, not 6: $(6-2)\times 180=720°$', (6-2)*180==720)
W(r'On a \ifng{football}{soccer ball}, one regular pentagon and two regular hexagons meet at each corner. Add their angles. How much less than $360°$ is it? (The gap makes the ball round.)', r'$108+120+120=348°$; $12°$ less', Q(540,5)+2*Q(720,6)==348 and 360-348==12)
W(r'A floor is made of regular octagon tiles and one other kind of tile. Two octagons meet at each corner. What angle is left? Which regular tile fits there?', r'$360-2\times 135=90°$; a square', 360-2*Q(6*180,8)==90)
X(r'Find the sum of the interior angles of an octagon.', r'$1{,}080°$', 6*180==1080)
X(r'Each exterior angle of a regular polygon is $40°$. How many sides?', r'9', Q(360,40)==9)
X(r'Find each interior angle of a regular polygon with 15 sides.', r'$156°$', Q(13*180,15)==156)

def cube(i,j,k): return r'\begin{scope}[shift={(%.2f,%.2f)}]\filldraw[draw=black,fill=black!12](0,0)rectangle(.6,.6);\filldraw[draw=black,fill=white](0,.6)--(.24,.81)--(.84,.81)--(.6,.6)--cycle;\filldraw[draw=black,fill=black!35](.6,0)--(.84,.21)--(.84,.81)--(.6,.6)--cycle;\end{scope}'%(i*.6+j*.24,k*.6+j*.21)
def cubes(c): return fig(''.join(cube(*q) for q in sorted(c,key=lambda q:(-q[1],q[2],q[0]))))
T('11-07',split=3)
R(r'A line of symmetry is a fold line: the two halves match exactly. In a mirror beside a shape, left and right swap. Up and down stay the same.')
F(r'How many lines of symmetry does a regular hexagon have?'+fig(r'\draw[navy](0:.9)\foreach\a in{60,120,...,300}{--(\a:.9)}--cycle;'), [
 (r'\text{corner to opposite corner: }\blk\text{ lines}', r'6 corners make 3 pairs. Draw these lines.'),
 (r'\text{side to opposite side: }\blk\text{ lines}', r'6 sides make 3 pairs. Draw these lines.'),
 (r'3+3=\blk\text{ lines}', r'A regular polygon has as many lines as sides.')], ['3','3','6'])
P(r'Name the shape with 8 straight sides.', r'octagon', 'hand: name')
P(r'How many lines of symmetry does a regular octagon have?', r'8', Q(8,2)+Q(8,2)==8)
P(r'Draw every line of symmetry. How many has each shape?'+fig(r'\draw[navy](0,0)rectangle(1,1.8);\draw[navy](2,0)--(3.4,0)--(2.7,1.8)--cycle;\draw[navy](5.2,.05)--(6,.95)--(5.2,1.85)--(4.4,.95)--cycle;'), r'rectangle 2; isosceles triangle 1; rhombus 2', 'hand: fold test')
P(r'The dashed line is a line of symmetry. Draw the other half.'+fig(r'\draw[black!35,thin,step=1](0,0)grid(10,6);\draw[navy,line width=1.2pt](5,0)--(2,0)--(2,2)--(1,2)--(3,5)--(5,5);\draw[dashed,line width=1pt](5,-.5)--(5,6.5);','x=.55cm,y=.55cm'), r'corners of the other half, counted from the left: $(8,0)$, $(8,2)$, $(9,2)$, $(7,5)$', [10-u for u in (2,2,1,3)]==[8,8,9,7])
P(r'Which letters in WINDOW have a line of symmetry?', r'W, I, D and O (not N)', 'hand: fold test')
P(r'What does the letter q look like in a mirror beside it?', r'p', 'hand: left and right swap')
P(r"A clock has no numbers on it. In a mirror beside it, it looks like 4 o'clock. What is the real time?", r"8 o'clock", 12-4==8)
P(r'A tower has three layers. The bottom is 4 by 3 cubes, the middle is 2 by 2 cubes and the top is 1 cube. How many cubes is that?', r'17', 4*3+2*2+1==17)
C=[(i,j,0) for i in range(4) for j in range(2)]+[(i,1,1) for i in range(4)]+[(0,1,2)]
P(r'How many cubes are in this model? Some cubes at the back are hidden.'+cubes(C), r'$8+4+1=13$', len(set(C))==13==8+4+1)
P(r'Is a diagonal of a square a line of symmetry? Is a diagonal of an 8 cm by 5 cm rectangle one?', r'square: yes; rectangle: no', 'hand: fold test')
M(r'Nina drew this parallelogram. Nina said, ``It has 2 lines of symmetry: the two diagonals.\textquotedblright\ What went wrong? How many lines does it have?'+fig(r'\draw[navy](0,0)--(2.4,0)--(3.1,1.2)--(.7,1.2)--cycle;\draw[dashed](0,0)--(3.1,1.2)(2.4,0)--(.7,1.2);'), r'Fold along a diagonal: the halves do not match. It has 0 lines.', 'hand: fold test')
W(r'A butterfly has a line of symmetry down the middle of its body. Each wing is 4.8 cm wide and the body is 0.6 cm wide. How wide is the whole butterfly?', r'$2\times 4.8+0.6=10.2$ cm', 2*Q('4.8')+Q('0.6')==Q('10.2'))
W(r'The flag of Nigeria has three equal upright stripes: green, white, green. The flag of Italy has green, white, red. How many lines of symmetry does each flag have?', r'Nigeria 2; Italy 1 (the line across the middle)', 'hand: fold test')
X(r'How many lines of symmetry does a regular pentagon have?', r'5', 'hand: one through each corner')
X(r'Cubes: 3 by 3 at the bottom and 2 by 2 on top. How many?', r'13', 9+4==13)
X(r'How many lines of symmetry does a kite have? (It is not a rhombus.)', r'1', 'hand: fold test')

seg=lambda l,n1='A',n2='B',H=3.4,up=1.7: wide(r'\useasboundingbox(-.15,-%s)rectangle(%s,%s);\draw[navy](0,0)--(%s,0);\fill(0,0)circle(1.5pt)(%s,0)circle(1.5pt);\node[below]at(0,0){$%s$};\node[below]at(%s,0){$%s$};'%(H-up,l+.15,up,l,l,n1,l,n2))
line=lambda H=2.7: fig(r'\useasboundingbox(-3,-.5)rectangle(3,%s);\draw[navy](-3,0)--(3,0);\fill(0,0)circle(1.5pt);\node[below]at(0,0){$A$};'%H)
T('11-08',split=2)
R(r'Keep the compass at the \textbf{same width} for each pair of arcs. The place where two arcs cross is the point you need. Leave all your arcs showing. Equal steps on an arc make $60°$. Bisect to cut an angle in half.')
F(r'Construct the perpendicular bisector of a line $AB$ that is 9 cm long.', [
 (r'\text{Open the compass to more than }\blk\text{ cm.}', r'More than half of $AB$'),
 (r'\text{Center }A\text{: arcs above and below.}', r'Then center $\blk$, same width.'),
 (r'\text{Join the two crossings.}', r'The angle with $AB$ is $\blk°$.'),
 (r'AM=MB=\blk\text{ cm}', r'$M$ is the middle.')], ['4.5','$B$','90','4.5'])
P(r'Construct the perpendicular bisector of $AB$. Measure each half.'+seg(6.4,H=4,up=2), r'each half is 3.2 cm', Q('6.4')/2==Q('3.2'))
P(r'Bisect this angle with a compass. It is $76°$. How big is each part?'+fig(r'\draw[navy](4,0)--(0,0)--(76:3.6);\node[below left,inner sep=1pt]at(0,0){$B$};'), r'$38°$', Q(76,2)==38)
P(r'Construct an angle of $60°$ at $A$.'+line(), r'Same width for both arcs. Check: $60°$', 'hand: drawing')
P(r'Construct an angle of $90°$ at $A$. Then bisect it.'+line(), r'$90°$, then two angles of $45°$', Q(90,2)==45)
P(r'Construct an angle of $120°$ at $A$.'+line(2.3), r'Step $60°$ twice along the arc: $120°$', 2*60==120)
P(r'Construct an angle of $30°$ at $A$.'+line(2.3), r'Make $60°$, then bisect it: $30°$', Q(60,2)==30)
P(r'You bisect an angle of $130°$. Then you bisect one of the parts. How big is each new angle?', r'$32.5°$', Q(130,4)==Q(65,2))
P(r'Which two angles do you put side by side to make $105°$? How do you construct each one?', r'$60+45$. Make $60°$. Make $90°$ and bisect it.', 60+45==105)
P(r'You can construct $30°$. How do you get $7.5°$?', r'Bisect it twice: $30\to 15\to 7.5$', Q(30,4)==Q(15,2))
P(r'A right triangle has sides of 9 cm, 12 cm and 15 cm. Find the radius of the circle through its corners.', r'7.5 cm', 9**2+12**2==15**2 and Q(15,2)==Q('7.5'))
M(r'$AB$ is 8 cm long. Ola set the compass to 3 cm and drew arcs from $A$ and from $B$. The arcs did not meet. What went wrong?', r'3 cm is less than half of $AB$. The compass must be open more than 4 cm.', 2*3<8 and Q(8,2)==4)
W(r'Two doors are 14 m apart on a straight wall. A lamp on the wall must be the same distance from both. Which construction finds the place? How far is the lamp from each door?', r'the perpendicular bisector; 7 m', Q(14,2)==7)
W(r'A carpenter makes a frame with 8 equal sides. Each corner angle is $135°$. The cut goes along the bisector of the corner. At what angle is each piece of wood cut?', r'$67.5°$', Q(135,2)==Q('67.5') and Q(6*180,8)==135)
X(r'You bisect an angle of $98°$. How big is each part?', r'$49°$', Q(98,2)==49)
X(r'Which angle do you bisect to construct $45°$?', r'$90°$', 2*45==90)
X(r'$AB$ is 11 cm long. Its perpendicular bisector cuts it at $M$. Find $AM$.', r'5.5 cm', Q(11,2)==Q('5.5'))

T('11-09',split=2)
R(r'An arc shows every point at one distance from its center. Where two arcs cross, the point fits both distances. Points the same distance from $A$ and $B$ are on the perpendicular bisector of $AB$.')
F(r'Two points $A$ and $B$ are 16 cm apart. A point $P$ is 10 cm from each. How far is $P$ from the line $AB$?', [
 (r'16\div 2=\blk\text{ cm}', r'$P$ is on the perpendicular bisector.'),
 (r'h^2=10^2-\blk^2=\blk', r'The Pythagorean theorem'),
 (r'h=\blk\text{ cm}', r'Square root')], ['8','8','36','6'])
P(r'Construct triangle $ABC$ with $AC=5$ cm and $BC=4$ cm. $AB$ is drawn.'+seg(6,H=4.3,up=3.7), r'Arc of 5 cm from $A$, arc of 4 cm from $B$. They cross at $C$.', 5+4>6)
P(r'Construct triangle $ABC$ with angle $A=50°$ and $AC=4$ cm. $AB$ is drawn.'+seg(5,H=4.3,up=3.7), r'Make $50°$ at $A$. Mark $C$ at 4 cm. Join $CB$, about 3.9 cm.', near(sqrt(25+16-40*cos(50*pi/180)),3.9,.05))
P(r'Copy this angle at $A$ with a compass. Do not measure in degrees.'+wide(r'\useasboundingbox(-.2,-.5)rectangle(6.6,2.4);\draw[navy](40:2.7)--(0,0)--(2.7,0);\draw[navy](3.6,0)--(6.5,0);\node[below]at(3.6,0){$A$};\node[below]at(0,0){$O$};\fill(3.6,0)circle(1.5pt);'), r'Same arc at $O$ and at $A$. Set the compass to the width of the arc. The two angles are equal ($40°$).', 'hand: drawing')
P(r'Draw the locus of points 1.5 cm from $O$. Shade the points less than 1.5 cm from $O$.'+fig(r'\useasboundingbox(-3,-1.7)rectangle(3,1.7);\fill(0,0)circle(1.5pt);\node[below right,inner sep=2pt]at(0,0){$O$};'), r'a circle, center $O$, radius 1.5 cm; shade the inside', 'hand: drawing')
P(r'Can you construct a triangle with sides of 4 cm, 6 cm and 11 cm? Why?', r'No. $4+6<11$', 4+6<11)
P(r'Triangle $PQR$ has $PQ=8$ cm, $P=45°$ and $Q=65°$. Which angle can you use to check your drawing? How big is it?', r'angle $R=70°$', 180-45-65==70)
P(r'What is the locus of points 3 cm from a long straight line?', r'two parallel lines, 3 cm from it on each side', 'hand: definition')
P(r'Two straight walls meet at a corner. What is the locus of points the same distance from both walls?', r'the bisector of the angle between the walls', 'hand: definition')
P(r'Is $(5,12)$ on the circle $x^2+y^2=169$? Is $(9,9)$?', r'yes, $25+144=169$; no, $81+81=162$', 5**2+12**2==169 and 9**2+9**2==162!=169)
P(r'Two points are 30 cm apart. A point is 17 cm from each. How far is it from the line that joins them?', r'8 cm', 17**2-15**2==8**2)
M(r'Tess said, ``Sides of 3 cm, 5 cm and 9 cm make a triangle, because $9+3$ is more than 5.\textquotedblright\ What went wrong?', r'Add the two \textbf{shortest} sides. $3+5=8$, and $8<9$. The arcs never cross. No triangle', 3+5<9)
W(r'A Wi-Fi box stands in the corner of a big hall. Its signal reaches 20 m. Over how much floor can you use it? Use $\pi\approx 3.14$.', r'$\frac14\times 3.14\times 20^2=314$ m$^2$', Q(1,4)*Q('3.14')*400==314)
W(r'Two phone towers are 48 km apart on a straight road. A phone is 25 km from each tower. How far is the phone from the road?', r'7 km', 25**2-24**2==7**2)
X(r'Can sides of 6 cm, 7 cm and 12 cm make a triangle?', r'yes, $6+7>12$', 6+7>12)
X(r'What is the locus of points 7 cm from a point $O$?', r'a circle, center $O$, radius 7 cm', 'hand: definition')
X(r'Is $(8,15)$ on the circle $x^2+y^2=289$?', r'yes', 8**2+15**2==289)

T('11-10',split=3)
R(r'Drawing to real: \textbf{multiply} by the scale. Real to drawing: \textbf{divide}. Use the real lengths to find a real area.\\ 1 m $=100$ cm \quad 1 km $=100{,}000$ cm')
F(r'Two farms are 7.5 cm apart on a map with a scale of $1:40{,}000$. How far apart are they?', [
 (r'7.5\times\blk=300{,}000\text{ cm}', r'Drawing to real: multiply.'),
 (r'300{,}000\div\blk=\blk\text{ km}', r'Change centimeters to kilometers.')], ['40,000','100,000','3'])
P(r'The scale is 1 cm to 8 m. A wall is 5.5 cm long on the drawing. How long is the real wall?', r'44 m', Q('5.5')*8==44)
P(r'The scale is 1 cm to 12 m. A hall is 90 m long. How long is it on the drawing?', r'7.5 cm', Q(90,12)==Q('7.5'))
P(r'A map has a scale of $1:20{,}000$. A path is 9 cm long on it. How long is the path in km?', r'1.8 km', Q(9*20000,100000)==Q('1.8'))
P(r'A road is 12 km long. How long is it on a $1:50{,}000$ map?', r'24 cm', Q(12*100000,50000)==24)
P(r'Write 1 cm to 3 m in the form $1:n$. Then write 5 cm to 1 km in the form $1:n$.', r'$1:300$; $1:20{,}000$', 3*100==300 and Q(100000,5)==20000)
P(r'Two towns are 56 km apart. On a map they are 8 cm apart. Find the scale.', r'$1:700{,}000$', Q(56*100000,8)==700000)
P(r'A plan has a scale of $1:50$. A room is 8 cm by 6 cm on it. Find its real size and area.', r'4 m by 3 m; 12 m$^2$', (Q(8*50,100),Q(6*50,100))==(4,3) and 4*3==12)
P(r'A lake covers 8 cm$^2$ on a $1:25{,}000$ map. Find its real area.', r'0.5 km$^2$', 8*Q(25000,100000)**2==Q(1,2))
P(r'Draw a plan of a yard 30 m by 18 m. Use 1 cm to 6 m.\vspace{3cm}', r'a rectangle, 5 cm by 3 cm', (Q(30,6),Q(18,6))==(5,3))
P(r'Walk 3 km east, then 4 km north. Make a scale drawing (1 cm to 1 km). How far are you from the start in a straight line?\vspace{3.6cm}', r'5 km', 3**2+4**2==5**2)
M(r'On a $1:50{,}000$ map two schools are 4 cm apart. Zeb wrote: $4\times 50{,}000=200{,}000$, so 200 km. What went wrong? Write the correct answer.', r'200,000 is in \textbf{centimeters}. $200{,}000\div 100{,}000=2$ km', Q(4*50000,100000)==2)
W(r'An ant is 6 mm long. A science book shows it 20 times as long. How long is the drawing in cm?', r'12 cm', Q(6*20,10)==12)
W(r'The wings of a big airplane measure 80 m from tip to tip. A model is made at $1:200$. How long is that on the model, in cm?', r'40 cm', Q(80*100,200)==40)
X(r'The scale is 1 cm to 15 m. A road is 6 cm on the drawing. How long is it?', r'90 m', 6*15==90)
X(r'A map has a scale of $1:100{,}000$. Two towns are 13 cm apart on it. How far is that?', r'13 km', Q(13*100000,100000)==13)
X(r'Write 1 cm to 25 m in the form $1:n$.', r'$1:2{,}500$', 25*100==2500)

T('11-11',split=3)
R(r'Congruent: same size and shape. Four tests: \textbf{SSS}, \textbf{SAS} (the angle is between the sides), \textbf{ASA or AAS}, \textbf{HL} (right angle, hypotenuse, leg). Write the letters in matching order.')
F(r'$\triangle ABC\cong\triangle PQR$. Angle $A=48°$, angle $B=75°$, $AB=3x+2$ and $PQ=20$. Find angle $R$ and $x$.', [
 (r'C=180-48-75=\blk°', r'The angles of a triangle'),
 (r'R=C=\blk°', r'Last letter matches last letter.'),
 (r'3x+2=\blk', r'$AB$ matches $PQ$.'),
 (r'x=\blk', r'Subtract 2. Divide by 3.')], ['57','57','20','6'])
P(r'Two triangles both have sides of 4 cm, 9 cm and 11 cm. Which test shows that they are congruent?', r'SSS', 4+9>11)
P(r'Are the triangles congruent? Which test?'+fig(r'\foreach\s/\a/\b/\c in{0/A/B/C,3.35/D/E/F}{\begin{scope}[xshift=\s cm]\coordinate(P)at(0,0);\coordinate(Q)at(2.4,0);\coordinate(S)at(35:2);\draw[navy](P)--(Q)--(S)--cycle;\garc{P}{0}{35}{.35}{.8}{\footnotesize$35°$}\node[below left,inner sep=0pt]at(P){$\a$};\node[below right,inner sep=0pt]at(Q){$\b$};\node[above]at(S){$\c$};\node[below,font=\footnotesize]at(1.2,0){6 cm};\node[above left,font=\footnotesize,inner sep=1pt]at(35:1){5 cm};\end{scope}}'), r'Yes, SAS: $\triangle ABC\cong\triangle DEF$', 'hand: the angle is between the two sides')
P(r'Two triangles both have angles of $42°$ and $71°$ with a side of 10 cm between them. Which test? Find the third angle.', r'ASA; $67°$', 180-42-71==67)
P(r'Two right triangles both have a hypotenuse of 17 cm and a leg of 8 cm. Which test? Find the other leg.', r'HL; 15 cm', 17**2-8**2==15**2)
P(r'Two triangles both have sides of 5 cm and 9 cm and an angle of $30°$ that is not between them. Must they be congruent?', r'No. SSA is not a test.', 'hand: SSA gives two triangles, since 9 sin 30 = 4.5 < 5 < 9')
P(r'$\triangle JKL\cong\triangle RST$. Which side matches $KL$? Which angle matches $J$?', r'$ST$; angle $R$', dict(zip('JKL','RST'))['K']+dict(zip('JKL','RST'))['L']=='ST' and dict(zip('JKL','RST'))['J']=='R')
P(r'$\triangle ABC\cong\triangle MNO$, $A=38°$ and $C=92°$. Find angle $N$.', r'$50°$', 180-38-92==50)
P(r'$\triangle ABC\cong\triangle DEF$, $BC=5x-4$ and $EF=2x+11$. Find $x$ and $BC$.', r'$x=5$; $BC=21$', on(3*x-15)==[5] and 5*5-4==21)
P(r'Two congruent triangles have a perimeter of 30 cm each. Two sides are 8 cm and 13 cm. Find the third side.', r'9 cm', 30-8-13==9)
P(r'$M$ is the middle of $AC$ and the middle of $BD$. Prove that $AB=CD$.'+fig(r'\coordinate(A)at(0,0);\coordinate(B)at(.5,1.6);\coordinate(C)at(3.2,1.6);\coordinate(D)at(2.7,0);\coordinate(M)at(1.6,.8);\draw[navy](A)--(C)(B)--(D)(A)--(B)(C)--(D);\path[gt1](A)--(M);\path[gt1](M)--(C);\path[gt2](B)--(M);\path[gt2](M)--(D);\node[below left,inner sep=1pt]at(A){$A$};\node[above left,inner sep=1pt]at(B){$B$};\node[above right,inner sep=1pt]at(C){$C$};\node[below right,inner sep=1pt]at(D){$D$};\node[above,inner sep=4pt]at(M){$M$};'), r'$AM=CM$, $BM=DM$ (given). The angles at $M$ are vertical, so equal. $\triangle ABM\cong\triangle CDM$ by SAS. So $AB=CD$.', 'hand: proof')
M(r'In two triangles $AB=DE$, $BC=EF$ and $CA=FD$. Jo wrote $\triangle ABC\cong\triangle FED$. What went wrong? Write it correctly.', r'The letters are not in matching order. $A$ matches $D$, $B$ matches $E$, $C$ matches $F$: $\triangle ABC\cong\triangle DEF$', {'A','B'}&{'C','A'}=={'A'} and {'D','E'}&{'F','D'}=={'D'} and {'A','B'}&{'B','C'}=={'B'} and {'D','E'}&{'E','F'}=={'E'})
W(r'Zoe wants the width $AB$ of a pond. Zoe walks from $A$ to a pole $M$ and the same distance on to $C$. Then Zoe walks from $B$ to $M$ and the same distance on to $D$. $CD$ is 38 m. How wide is the pond? Which test shows it?', r'38 m; SAS, with equal vertical angles at $M$', 'hand: the triangles ABM and CDM are congruent')
W(r'A builder makes 5 congruent roof frames. Each is a triangle with beams of 2.5 m, 2.5 m and 4 m. How many meters of beam are needed? Must all the angles match?', r'45 m; yes, by SSS', 5*(Q(5,2)*2+4)==45)
X(r'$\triangle ABC\cong\triangle DEF$ and $AC=14$ cm. Which side of $DEF$ is 14 cm?', r'$DF$', ''.join(dict(zip('ABC','DEF'))[k] for k in 'AC')=='DF')
X(r'Two triangles both have sides 7, 7 and 9 cm. Which congruence test?', r'SSS', 7+7>9)
X(r'$\triangle ABC\cong\triangle XYZ$, $A=33°$, $B=57°$. Find angle $Z$.', r'$90°$', 180-33-57==90)

def tri(l,o='scale=.95'):
    ad,db,ae,ec,bc,de,r=l
    return fig(r'\coordinate(A)at(1.1,2.4);\coordinate(B)at(0,0);\coordinate(C)at(3.1,0);\coordinate(D)at($(A)!%s!(B)$);\coordinate(E)at($(A)!%s!(C)$);\draw[navy](A)--(B)--(C)--cycle;\draw[navy](D)--(E);\path[gpar](D)--(E);\path[gpar](B)--(C);\node[above]at(A){$A$};\node[below left,inner sep=1pt]at(B){$B$};\node[below right,inner sep=1pt]at(C){$C$};\node[left,inner sep=5pt]at(D){$D$};\node[right,inner sep=5pt]at(E){$E$};\node[left]at($(A)!.5!(D)$){%s};\node[left]at($(D)!.55!(B)$){%s};\node[right,inner sep=5pt]at($(A)!.5!(E)$){%s};\node[right,inner sep=5pt]at($(E)!.55!(C)$){%s};\node[below]at($(B)!.5!(C)$){%s};\node[below]at($(D)!.5!(E)$){%s};'%(r,r,ad,db,ae,ec,bc,de),o)
T('11-12',split=3)
R(r'Similar triangles: the angles are equal and all pairs of matching sides have the same ratio. A line parallel to one side of a triangle cuts the other two sides in the same ratio.')
F(r'In triangle $ABC$, $DE\parallel BC$. $AD=6$, $DB=3$, $AE=8$ and $BC=12$. Find $EC$ and $DE$.', [
 (r'\dfrac{AD}{DB}=\dfrac{AE}{EC}:\quad \dfrac63=\dfrac{8}{EC}', r'The same ratio on both sides'),
 (r'6\times EC=\blk,\quad EC=\blk', r'Cross multiply. Divide by 6.'),
 (r'AB=6+3=\blk', r'Use the whole side.'),
 (r'DE=12\times\dfrac{6}{9}=\blk', r'Small triangle to big triangle')], ['24','4','9','8'])
P(r'Triangle 1 has angles of $40°$ and $75°$. Triangle 2 has angles of $65°$ and $75°$. Are they similar?', r'Yes. Both have $40°$, $65°$ and $75°$.', sorted([40,75,180-115])==sorted([65,75,180-140]))
P(r'Are triangles with sides of 4, 5, 7 and 12, 15, 21 similar? What is the scale factor?', r'Yes; 3', {Q(12,4),Q(15,5),Q(21,7)}=={3})
P(r'$DE\parallel BC$. Find $EC$.'+tri(('5 cm','10 cm','4 cm','?','','','.3333')), r'8 cm', Q(5,10)==Q(4,8))
P(r'$DE\parallel BC$. Find $DE$.'+tri(('6','4','','','20','?','.6')), r'12', 20*Q(6,10)==12)
P(r'Two triangles are similar. Sides of 6 cm and 10 cm match 15 cm and $x$ cm. Find $x$.', r'$x=25$', Q(15,6)*10==25)
P(r'$M$ and $N$ are the middles of two sides of a triangle. $MN=6.5$ cm. How long is the third side?', r'13 cm', 2*Q('6.5')==13)
P(r'Three parallel lines cut one line into 6 cm and 9 cm. They cut another into 8 cm and $x$ cm. Find $x$.', r'$x=12$', Q(6,9)==Q(8,12))
P(r'In triangle $ABC$, $AD=5$, $DB=4$, $AE=10$ and $EC=9$. Is $DE\parallel BC$?', r'No. $\frac54\ne\frac{10}{9}$', Q(5,4)!=Q(10,9))
P(r'Enlarge the triangle from $(0,0)$ by a scale factor of 2. Write the new corners.'+grid(r'\filldraw[draw=black,fill=black!20,line width=.9pt](1,1)--(3,1)--(1,2)--cycle;',0,7,0,5,.45), r'$(2,2)$, $(6,2)$, $(2,4)$', [(2*u,2*v) for u,v in ((1,1),(3,1),(1,2))]==[(2,2),(6,2),(2,4)])
P(r'Enlarge $(-4,6)$ from $(0,0)$ by a scale factor of $-\frac12$.', r'$(2,-3)$', (-4*Q(-1,2),6*Q(-1,2))==(2,-3))
M(r'Two triangles are similar. Sides of 4 cm and 10 cm match 6 cm and $x$ cm. Vic wrote: $6-4=2$, so $x=10+2=12$. What went wrong? Write the correct answer.', r'Similar shapes multiply, they do not add. $k=\frac64=1.5$, so $x=15$.', Q(6,4)*10==15)
W(r'A person 1.6 m tall has a shadow of 2 m. At the same time a building has a shadow of 35 m. How tall is the building?', r'28 m', Q('1.6')/2*35==28)
W(r'Light from a tree goes through a small hole into a dark box. The tree is 12 m high and 30 m from the hole. The back of the box is 20 cm from the hole. The two triangles are similar. How high is the picture of the tree?', r'8 cm', Q(1200,3000)*20==8)
X(r'Similar triangles: 3 cm matches 12 cm, and 7 cm matches $x$ cm. Find $x$.', r'$x=28$', Q(12,3)*7==28)
X(r'Enlarge $(5,-2)$ from $(0,0)$ by a scale factor of 3.', r'$(15,-6)$', (5*3,-2*3)==(15,-6))
X(r'A 2 m pole has a shadow of 5 m. A tree has a shadow of 20 m. How tall is it?', r'8 m', Q(2,5)*20==8)

T('11-13',split=3)
R(r'Every length $k$ times as long: the area is $k^2$ times as big, and the volume is $k^3$ times as big. \quad $k=\dfrac{\text{new length}}{\text{old length}}$')
F(r'Two similar tins are 6 cm and 9 cm high. The label of the small tin is 40 cm$^2$, and the tin holds 48 cm$^3$. Find the label and the volume of the big tin.', [
 (r'k=\dfrac96=\dfrac{3}{\blk}', r'New divided by old'),
 (r'40\times\dfrac{9}{\blk}=\blk\text{ cm}^2', r'Area: use $k^2$.'),
 (r'48\times\dfrac{27}{\blk}=\blk\text{ cm}^3', r'Volume: use $k^3$.')], ['2','4','90','8','162'])
P(r'Two similar shapes have matching sides of 6 cm and 42 cm. Find the scale factor from small to big.', r'7', Q(42,6)==7)
P(r'A drawing 18 cm wide is made smaller with $k=\frac13$. How wide is it now?', r'6 cm', 18*Q(1,3)==6)
P(r'A shape is enlarged with $k=6$. How many times as big is its area?', r'36', 6**2==36)
P(r'Two triangles are similar with $k=5$. The small one has an area of 8 cm$^2$. Find the area of the big one.', r'200 cm$^2$', 8*5**2==200)
P(r'A box of 30 cm$^3$ is enlarged with $k=4$. Find its new volume.', r'1,920 cm$^3$', 30*4**3==1920)
P(r'A shape of 90 cm$^2$ is made smaller with $k=\frac13$. Find its new area.', r'10 cm$^2$', 90*Q(1,3)**2==10)
P(r'Two similar shapes have areas in the ratio $16:81$. Find the ratio of their lengths.', r'$4:9$', (4**2,9**2)==(16,81))
P(r'Two similar solids have volumes in the ratio $27:64$. Find the ratio of their lengths. Find the ratio of their surfaces.', r'$3:4$; $9:16$', (3**3,4**3)==(27,64) and (3**2,4**2)==(9,16))
P(r'Two similar shapes have areas of 20 cm$^2$ and 45 cm$^2$. A side of the small one is 10 cm. Find the matching side.', r'15 cm', Q(15,10)**2==Q(45,20))
P(r'A pyramid of 320 m$^3$ has the top half of its height cut off. What volume is left?', r'280 m$^3$', 320-320*Q(1,2)**3==280)
M(r'Two similar buckets have $k=3$. The small one holds 5 liters. Idris wrote $5\times 3=15$ liters for the big one. What went wrong? Write the correct answer.', r'Volume uses $k^3$, not $k$: $5\times 27=135$ liters', 5*3**3==135)
W(r'An engineer makes a drone twice as long, twice as wide and twice as high, of the same material. The first one is 1.5 kg and its wings are 0.2 m$^2$. Find the mass and the wing area of the new one. (Mass goes with volume.)', r'12 kg; 0.8 m$^2$', Q(3,2)*8==12 and Q(2,10)*4==Q(8,10))
W(r'Two TV screens are similar. One is 40 inches from corner to corner and the other is 60 inches. How many times as big is the area of the big screen?', r'$\left(\frac{60}{40}\right)^2=2.25$ times', Q(60,40)**2==Q('2.25'))
X(r'A solid is enlarged with $k=5$. How many times as big is its volume?', r'125', 5**3==125)
X(r'Two similar shapes have areas in the ratio $25:36$. Find the ratio of lengths.', r'$5:6$', (5**2,6**2)==(25,36))
X(r'A photo of 50 cm$^2$ is enlarged with $k=2$. Find its new area.', r'200 cm$^2$', 50*4==200)
