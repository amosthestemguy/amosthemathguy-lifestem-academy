from api import *
import api, re
# ---- room for tall fractions; answers keep a number and its unit together ----
def R(s): api.R(s.replace(r'\dfrac',r'\rule[-12pt]{0pt}{28pt}\dfrac'))
def F(q,steps,blanks): api.F(q,[((r'\rule[-19pt]{0pt}{37pt}' if re.search(r'\\dfrac\{[^{}]*\}\{[^{}]*\\blk',a) else r'\rule[-12pt]{0pt}{31pt}' if r'\dfrac' in a else '')+a,b) for a,b in steps],blanks)
tie=lambda a: re.sub(r'(?<=[\d$]) (?=(?:cm|mm|km|m|kg|g|L|mL|ha|h|min|p\.m\.)\b)','~',a)
def P(q,a,c): api.P(q,tie(a),c)
def M(q,a,c): api.M(q,tie(a),c)
def W(q,a,c): api.W(q,tie(a),c)
def X(q,a,c): api.X(q,tie(a),c)
# ---- figures: black and grey, to scale ----
def fig(body,s=1,k=1.35): return r'\par\smallskip\hspace*{1.9em}\begin{tikzpicture}[x='+str(round(s*k,3))+'cm,y='+str(round(s*k,3))+r'cm,line width=.7pt,font=\small,line join=round]'+body+r'\end{tikzpicture}'
def path(pts,o=''): return r'\draw['+o+']'+'--'.join('(%.4g,%.4g)'%p for p in pts)+';'
def poly(pts,o=''): return r'\draw['+o+']'+'--'.join('(%.4g,%.4g)'%p for p in pts)+'--cycle;'
def lab(*L): return ''.join(r'\node[%s,inner sep=2.5pt] at (%.4g,%.4g) {%s};'%(a,x_,y_,t) for x_,y_,a,t in L)
def ra(x_,y_,d,sx=1,sy=1): return path([(x_+sx*d,y_),(x_+sx*d,y_+sy*d),(x_,y_+sy*d)],'thin')
def at(b,r,o=(0,0)): return (o[0]+r*sin(math.radians(b)),o[1]+r*cos(math.radians(b)))   # the point r away on bearing b
def north(p,l=1.3,n='N'): return r'\draw[thin,-Stealth] (%.4g,%.4g)--+(0,%s) node[above,inner sep=1.5pt,font=\footnotesize]{%s};'%(p[0],p[1],l,n)
def dot(p,a,t): return r'\fill (%.4g,%.4g) circle(1.4pt);'%p+lab((p[0],p[1],a,t))
def arc(p,r,b1,b2): return r'\draw[thin,-Stealth] (%.4g,%.4g) arc(%s:%s:%s);'%(*at(b1,r,p),90-b1,90-b2,r)   # clockwise from bearing b1 to b2
# the textbook's table; every answer must also agree with a calculator
SIN={20:.3420,30:.5,35:.5736,40:.6428,45:.7071,50:.7660,60:.8660,70:.9397}
COS={a:SIN[90-a] for a in (20,30,40,45,50,60,70)}; COS[35]=.8192
TAN={20:.3640,30:.5774,35:.7002,40:.8391,45:1.,50:1.1918,60:1.7321,70:2.7475}
def dg(f,a): return f(math.radians(a))
def r_(v,d=2): return math.floor(float(v)*10**d+.5+1e-9)/10**d
def ok(ans,table,calc,d=2): return near(r_(table,d),ans,1e-9) and near(r_(calc,d),ans,1e-9)
TABLE=r'\par\smallskip{\centering\footnotesize\renewcommand{\arraystretch}{1.15}\setlength{\tabcolsep}{5pt}\begin{tabular}{|l|c|c|c|c|c|c|c|c|}\hline Angle&$20^\circ$&$30^\circ$&$35^\circ$&$40^\circ$&$45^\circ$&$50^\circ$&$60^\circ$&$70^\circ$\\\hline sin&0.3420&0.5000&0.5736&0.6428&0.7071&0.7660&0.8660&0.9397\\ cos&0.9397&0.8660&0.8192&0.7660&0.7071&0.6428&0.5000&0.3420\\ tan&0.3640&0.5774&0.7002&0.8391&1.0000&1.1918&1.7321&2.7475\\\hline\end{tabular}\par}'
def rt(A_,O_,s,th,la=None,lo=None,lh=None):  # right triangle: angle th at the left, right angle at the right
    m=.33*min(A_,O_)+.05*A_; a=math.degrees(atan(O_/A_)); L=[]
    if la: L.append((A_/2,0,'below',la))
    if lo: L.append((A_,O_/2,'right',lo))
    if lh: L.append((A_/2,O_/2,'above left',lh))
    return fig(poly([(0,0),(A_,0),(A_,O_)])+ra(A_,0,.07*A_,-1)+r'\draw[thin] (%.4g,0) arc(0:%.4g:%.4g);\node[font=\footnotesize] at (%.4g:%.4g) {%s};'%(m,a,m,a/2,m+.13*A_,th)+lab(*L),s)

T('13-01',split=3)
R(r'Face \textbf{north}. Turn \textbf{clockwise}. Write \textbf{three figures}. \; \textbf{Back bearing:} add $180^\circ$ if the bearing is less than $180^\circ$. Subtract $180^\circ$ if it is $180^\circ$ or more.')
_A=(0,0); _B=at(48,1.7); _C=at(160,1.6,_B)
F(r'The bearing of $B$ from $A$ is $048^\circ$. The bearing of $C$ from $B$ is $160^\circ$. Find angle $ABC$.'+fig(north(_A)+north(_B,.8)+path([_A,_B,_C],'line width=1pt')+dot(_A,'left','$A$')+dot(_B,'above left','$B$')+dot(_C,'below','$C$')+arc(_A,.45,0,48)+arc(_B,.4,0,160)+r'\node[font=\footnotesize] at (%.4g,%.4g) {$048^\circ$};\node[font=\footnotesize] at (%.4g,%.4g) {$160^\circ$};'%(*at(22,.78,_A),*at(80,.75,_B))), [
 (r'48^\circ+\blk^\circ=\blk^\circ', r'Back bearing: the bearing of $A$ from $B$.'),
 (r'\blk^\circ-160^\circ', r'Both bearings are now at $B$.'),
 (r'\text{angle }ABC=\blk^\circ', r'Subtract.')], ['180','228','228','68'])
assert 48+180-160==68
back=lambda b:(b+180)%360
P(r'Write south as a bearing.', r'$180^\circ$', 2*90==180)
P(r'Write S $25^\circ$ E as a bearing.', r'$155^\circ$', 180-25==155)
P(r'Write S $70^\circ$ W as a bearing.', r'$250^\circ$', 180+70==250)
P(r'Write N $15^\circ$ W as a bearing.', r'$345^\circ$', 360-15==345)
P(r'The bearing of $B$ from $A$ is $155^\circ$. Find the bearing of $A$ from $B$.', r'$335^\circ$', back(155)==335)
P(r'The bearing of $K$ from $L$ is $262^\circ$. Find the bearing of $L$ from $K$.', r'$082^\circ$', back(262)==82)
_Q=at(220,1.9)
P(r'Find the bearing of $Q$ from $P$.'+fig(north(_A)+path([_A,_Q],'line width=1pt')+dot(_A,'right','$P$')+dot(_Q,'below','$Q$')+r'\draw[thin] (0,.5) arc(90:230:.5);\node[font=\footnotesize] at (-.85,.3) {$140^\circ$};'), r'$360^\circ-140^\circ=220^\circ$', 360-140==220)
P(r'Use a protractor. Draw a line from $A$ on a bearing of $130^\circ$.'+fig(north(_A,1.5)+dot(_A,'left','$A$')+r'\path (1.6,-1.5);'), r'A line $130^\circ$ clockwise from north. It points between east and south.', 'hand: drawing; 90 < 130 < 180')
P(r'From a ship, a rock is on a bearing of $330^\circ$ and a buoy is on a bearing of $045^\circ$. Find the angle between them.', r'$30^\circ+45^\circ=75^\circ$', (45-330)%360==75)
P(r'A drone flies on a bearing of $070^\circ$. It turns $120^\circ$ counterclockwise. Find its new bearing.', r'$-50^\circ+360^\circ=310^\circ$', (70-120)%360==310)
M(r'The bearing of $B$ from $A$ is $230^\circ$. Tunde wrote: \; the bearing of $A$ from $B$ is $230^\circ+180^\circ=410^\circ$. \; What went wrong? Write the correct answer.', r'A bearing is never $360^\circ$ or more. $230^\circ$ is more than $180^\circ$, so subtract: $050^\circ$', back(230)==50)
W(r'A runway is named by its bearing divided by 10. What is the bearing of Runway 05? What is the same runway called from the other end?', r'$050^\circ$; Runway 23', back(5*10)==230)
W(r'A wind turbine turns to face the wind. It faces north-west. The wind changes, and the turbine must face a bearing of $020^\circ$. How many degrees clockwise does it turn?', r'$45^\circ+20^\circ=65^\circ$', (20-315)%360==65)
X(r'Write S $55^\circ$ W as a bearing.', r'$235^\circ$', 180+55==235)
X(r'The bearing of $B$ from $A$ is $035^\circ$. Find the bearing of $A$ from $B$.', r'$215^\circ$', back(35)==215)
X(r'You face east and turn $200^\circ$ clockwise. Find your new bearing.', r'$290^\circ$', (90+200)%360==290)

T('13-02',split=2)
R(r'$\sin\theta=\dfrac{\text{O}}{\text{H}}\quad\cos\theta=\dfrac{\text{A}}{\text{H}}\quad\tan\theta=\dfrac{\text{O}}{\text{A}}$\quad Say \textbf{SOH CAH TOA}. Label the sides O, A, H. Choose the ratio with the side you \textbf{know} and the side you \textbf{want}.'+TABLE)
F(r'The hypotenuse is 15 cm. The angle is $35^\circ$. Find the opposite side $x$ to 2 decimal places.', [
 (r'\blk\;35^\circ=\dfrac{x}{\blk}', r'Know H, want O. Which ratio?'),
 (r'x=15\cdot\blk=8.604', r'Multiply both sides by 15.'),
 (r'x\approx\blk\text{ cm}', r'Round to 2 decimal places.')], [r'$\sin$','15','0.5736','8.60'])
assert ok(8.60,15*SIN[35],15*dg(sin,35)) and near(15*.5736,8.604)
trip=lambda o,a,h: o*o+a*a==h*h
P(r'A right triangle has sides 20, 21 and 29 cm. The angle $\theta$ is opposite the 20 cm side. Write $\sin\theta$, $\cos\theta$ and $\tan\theta$.', r'$\frac{20}{29}$, $\frac{21}{29}$, $\frac{20}{21}$', trip(20,21,29) and gcd(20,21)==1)
P(r'A right triangle has sides 7, 24 and 25 cm. The angle $\theta$ is next to the 7 cm side. Write $\sin\theta$, $\cos\theta$ and $\tan\theta$.', r'$\frac{24}{25}$, $\frac{7}{25}$, $\frac{24}{7}$', trip(24,7,25))
P(r'The hypotenuse is 18 cm and an angle is $30^\circ$. Find the side opposite the angle.', r'9 cm', ok(9,18*SIN[30],18*dg(sin,30)))
P(r'The hypotenuse is 30 cm and an angle is $40^\circ$. Find the adjacent side to 2 decimal places.', r'22.98 cm', ok(22.98,30*COS[40],30*dg(cos,40)))
P(r'Find $x$ to 2 decimal places.'+rt(12*dg(cos,50),12*dg(sin,50),.22,r'$50^\circ$',None,'$x$','12 cm'), r'9.19 cm', ok(9.19,12*SIN[50],12*dg(sin,50)))
P(r'Find $x$ to 2 decimal places.'+rt(20,20*dg(tan,20),.16,r'$20^\circ$','20 cm','$x$'), r'7.28 cm', ok(7.28,20*TAN[20],20*dg(tan,20)))
P(r'The side adjacent to a $35^\circ$ angle is 40 cm. Find the opposite side to 2 decimal places.', r'28.01 cm', ok(28.01,40*TAN[35],40*dg(tan,35)))
P(r'The side opposite a $30^\circ$ angle is 11 cm. Find the hypotenuse.', r'22 cm', ok(22,11/SIN[30],11/dg(sin,30)))
P(r'The side opposite a $40^\circ$ angle is 8 cm. Find the adjacent side to 2 decimal places.', r'9.53 cm', ok(9.53,8/TAN[40],8/dg(tan,40)))
P(r'An isosceles triangle has two sides of 30 cm. Each base angle is $70^\circ$. Find its height and its base to 2 decimal places.', r'28.19 cm and 20.52 cm', ok(28.19,30*SIN[70],30*dg(sin,70)) and ok(20.52,60*COS[70],60*dg(cos,70)))
M(r'The hypotenuse is 14 cm and an angle is $60^\circ$. For the \textbf{adjacent} side, Kofi wrote: \; $x=14\cdot\sin60^\circ=12.12$ cm. \; What went wrong? Write the correct answer.', r'Sine is for the opposite side. Know H, want A: cosine. $x=14\cdot0.5=7$ cm', ok(12.12,14*SIN[60],14*dg(sin,60)) and ok(7,14*COS[60],14*dg(cos,60)))
W(r'A wheelchair ramp must rise 0.6 m. It makes $5^\circ$ with the ground, and $\sin5^\circ=0.0872$. How long is the ramp?', r'6.88 m', ok(6.88,.6/.0872,.6/dg(sin,5)))
W(r'A solar panel 1.7 m long is tilted at $20^\circ$ to a flat roof. How much higher is its top edge than its bottom edge?', r'0.58 m', ok(.58,1.7*SIN[20],1.7*dg(sin,20)))
X(r'Hypotenuse 26 cm, angle $30^\circ$. Find the side opposite the angle.', r'13 cm', ok(13,26*SIN[30],26*dg(sin,30)))
X(r'A right triangle has sides 6, 8, 10. $\theta$ is opposite the 6. Write $\tan\theta$.', r'$\frac34$', trip(6,8,10) and Q(6,8)==Q(3,4))
X(r'Hypotenuse 50 cm, angle $40^\circ$, $\cos40^\circ=0.7660$. Find the adjacent side.', r'38.3 cm', ok(38.3,50*COS[40],50*dg(cos,40),1))

T('13-03',split=2)
R(r'Label the two sides you \textbf{know}: O, A or H. Choose the ratio and divide. Then go \textbf{backward} from the ratio to the angle. Use the table, or the keys $\sin^{-1}$, $\cos^{-1}$, $\tan^{-1}$.'+TABLE)
F(r'The side adjacent to $\theta$ is 6.84 m and the hypotenuse is 20 m. Find $\theta$.', [
 (r'\blk\;\theta=\dfrac{6.84}{\blk}', r'Know A and H. Which ratio?'),
 (r'\cos\theta=\blk', r'Divide.'),
 (r'\theta=\blk^\circ', r'Look in the cos row. Go backward.')], [r'$\cos$','20','0.342','70'])
inv=lambda f,v: math.degrees(f(v))
def look(T_,v,a): return near(T_[a],v,6e-5)
assert look(COS,6.84/20,70)
P(r'The angle $\theta$ is acute. Find $\theta$ if $\cos\theta=0.8660$.', r'$30^\circ$', look(COS,.8660,30))
P(r'Find $\theta$ if $\tan\theta=0.3640$.', r'$20^\circ$', look(TAN,.3640,20))
P(r'Find $\theta$ if $\cos\theta=0.6428$.', r'$50^\circ$', look(COS,.6428,50))
P(r'The side opposite $\theta$ is 11.49 cm and the hypotenuse is 15 cm. Find $\theta$.', r'$50^\circ$', look(SIN,11.49/15,50) and round(inv(asin,11.49/15))==50)
P(r'Find $\theta$.'+rt(14*dg(cos,30),7,.27,r'$\theta$',None,'7 cm','14 cm'), r'$30^\circ$', look(SIN,7/14,30))
P(r'Find $\theta$.'+rt(10,17.321,.16,r'$\theta$','10 cm','17.321 cm'), r'$60^\circ$', look(TAN,17.321/10,60))
P(r'Use a calculator. Find $\theta$ to 2 decimal places if $\tan\theta=1.5$.', r'$56.31^\circ$', near(r_(inv(atan,1.5)),56.31))
P(r'Use a calculator. A right triangle has sides 8, 15 and 17 cm. Find its smallest angle to 1 decimal place.', r'$28.1^\circ$', trip(8,15,17) and near(r_(inv(asin,8/17),1),28.1))
P(r'The angle $\theta$ is acute and $\cos\theta=\frac{5}{13}$. Find $\sin\theta$ and $\tan\theta$.', r'$\frac{12}{13}$ and $\frac{12}{5}$', trip(12,5,13))
P(r'The angle $\theta$ is acute and $\tan\theta=\frac{20}{21}$. Find $\sin\theta$ and $\cos\theta$.', r'$\frac{20}{29}$ and $\frac{21}{29}$', trip(20,21,29))
M(r'Hana wrote: \; $\tan\theta=\dfrac{9}{9}=1$, so $\theta=1^\circ$. \; What went wrong? Write the correct answer.', r'1 is the ratio, not the angle. Go backward: $\tan45^\circ=1$, so $\theta=45^\circ$', look(TAN,9/9,45))
W(r'A road sign says 12\%. The road rises 12 m for every 100 m along the flat. Use a calculator to find its angle to 1 decimal place.', r'$6.8^\circ$', near(r_(inv(atan,.12),1),6.8))
W(r'A plane comes down 1 km while it moves 19 km along the ground. Use a calculator to find the angle of its path to the nearest degree.', r'$3^\circ$', round(inv(atan,1/19))==3)
X(r'The angle $\theta$ is acute and $\cos\theta=\frac12$. Find $\theta$.', r'$60^\circ$', round(inv(acos,.5),9)==60)
X(r'The angle $\theta$ is acute and $\sin\theta=\frac{7}{25}$. Find $\cos\theta$.', r'$\frac{24}{25}$', trip(7,24,25))
X(r'The side opposite $\theta$ is 12.5 cm. The hypotenuse is 25 cm. Find $\theta$.', r'$30^\circ$', round(inv(asin,12.5/25),9)==30)

T('13-04',split=2)
R(r'Measure both angles from the \textbf{horizontal}. height $=$ distance $\cdot\tan(\text{angle})$; distance $=$ height $\div\tan(\text{angle})$. Depression from the top $=$ elevation from the bottom.'+TABLE)
_h=20*dg(tan,50)
F(r"Ana's eyes are 1.6 m above the ground. From 20 m away, Ana looks up at $50^\circ$ to the top of a mast. How high is the mast?"+fig(path([(0,1.6),(20,1.6),(20,1.6+_h)],'thin,dashed')+path([(0,1.6),(20,1.6+_h)])+path([(20,0),(20,1.6+_h)],'line width=1.4pt')+path([(-2,0),(23,0)])+path([(0,0),(0,1.6)],'line width=1.2pt')+ra(20,1.6,1.3,-1)+r'\draw[thin] (4,1.6) arc(0:50:4);'+lab((3.6,4.2,'right',r'$50^\circ$'),(10,0,'below','20 m'),(0,.9,'left','1.6 m'),(20,13,'right','$h$')),.09), [
 (r'\tan50^\circ=\dfrac{h}{\blk}', r'$h$ is the height above eye level.'),
 (r'h=20\cdot\blk\approx23.84', r'Multiply both sides by 20.'),
 (r'23.84+\blk=\blk\text{ m}', r'Add the eye height.')], ['20','1.1918','1.6','25.44'])
assert ok(23.84,20*TAN[50],_h) and near(23.84+1.6,25.44)
P(r'From 27 m away, the angle of elevation of the top of a building is $45^\circ$. How high is it?', r'27 m', ok(27,27*TAN[45],27*dg(tan,45)))
P(r'From 80 m away, the angle of elevation of the top of a tower is $40^\circ$. How high is it to 2 decimal places?', r'67.13 m', ok(67.13,80*TAN[40],80*dg(tan,40)))
P(r'A kite string is 45 m long and straight. It makes $60^\circ$ with the ground. How high is the kite to 2 decimal places?', r'38.97 m', ok(38.97,45*SIN[60],45*dg(sin,60)))
P(r'A tree 7 m high has a shadow 10 m long. Find the angle of elevation of the Sun to the nearest degree.', r'$35^\circ$', round(inv(atan,7/10))==35 and near(TAN[35],.7,3e-4))
P(r'From the top of a cliff 90 m high, the angle of depression of a boat is $35^\circ$. How far is the boat from the foot of the cliff, to the nearest meter?', r'129 m', ok(129,90/TAN[35],90/dg(tan,35),0))
P(r'A plane flies 1,500 m high. Its angle of elevation is $20^\circ$. How far away is it along the ground, to the nearest meter?', r'4,121 m', ok(4121,1500/TAN[20],1500/dg(tan,20),0))
P(r'On a scale drawing, 1 cm stands for 8 m. A tower is 4.5 cm high on the drawing. How high is the real tower?', r'36 m', Q(45,10)*8==36)
P(r"Yusuf's eyes are 1.5 m above the ground. From 40 m away, Yusuf looks up at $35^\circ$ to the top of a tree. How high is the tree to 2 decimal places?", r'$28.01+1.5=29.51$ m', ok(29.51,40*TAN[35]+1.5,40*dg(tan,35)+1.5))
P(r'From a cliff 50 m high, two boats lie in line. Their angles of depression are $45^\circ$ and $20^\circ$. How far apart are they, to the nearest meter?', r'87 m', ok(87,50/TAN[20]-50/TAN[45],50/dg(tan,20)-50,0))
_xx=lambda t: 30/(t-1)
P(r'The angle of elevation of a tower is $45^\circ$. From 30 m nearer it is $60^\circ$. How high is the tower, to 1 decimal place?', r'71.0 m', ok(71.0,_xx(TAN[60])+30,_xx(sqrt(3))+30,1))
M(r'From the top of a cliff 70 m high, the angle of depression of a boat is $40^\circ$. For its distance $d$ from the foot of the cliff, Ivy wrote: \; $d=70\cdot\tan40^\circ=58.74$ m. \; What went wrong? Write the correct answer.', r'The height is opposite the angle at the boat: $\tan40^\circ=\frac{70}{d}$, so divide. $d=70\div0.8391\approx83.42$ m', ok(58.74,70*TAN[40],70*dg(tan,40)) and ok(83.42,70/TAN[40],70/dg(tan,40)))
W(r'An engineer stands 75 m from a phone mast on flat ground. From the ground, the angle of elevation of its top is $50^\circ$. How high is the mast, to 1 decimal place?', r'89.4 m', ok(89.4,75*TAN[50],75*dg(tan,50),1))
W(r'A plane is 900 m high. It comes down along a straight path at $3^\circ$ to the ground. How far away is the runway along the ground? Use $\tan3^\circ=0.0524$. Answer in km to 1 decimal place.', r'17.2 km', ok(17.2,.9/.0524,.9/dg(tan,3),1))
X(r'From 40 m away, the angle of elevation of a mast is $45^\circ$. How high is it?', r'40 m', ok(40,40*TAN[45],40*dg(tan,45)))
X(r'A 9 m pole has a 9 m shadow. Find the angle of elevation of the Sun.', r'$45^\circ$', round(inv(atan,9/9),9)==45)
X(r'A tree 50 m away has elevation $20^\circ$. $\tan20^\circ=0.364$. Find its height.', r'18.2 m', ok(18.2,50*.364,50*dg(tan,20),1))

T('13-05',split=2)
R(r'Draw a \textbf{north line}. Look for a \textbf{right triangle}. One leg $d$ on a bearing $\theta$ less than $90^\circ$ goes $d\cos\theta$ north and $d\sin\theta$ east. For other bearings, use the acute angle with the north--south line.'+TABLE)
F(r'A boat sails 24 km due north and then 10 km due east. Find its distance and bearing from the start.'+fig(north((0,24),4)+path([(0,0),(0,24),(10,24)],'line width=1pt')+path([(0,0),(10,24)],'dashed')+ra(0,24,1.6,1,-1)+dot((0,0),'below','start')+dot((10,24),'right','boat')+lab((0,12,'left','24 km'),(6.2,24,'above','10 km'),(5.4,12,'right','$d$'),(1.4,8.6,'above',r'$\theta$')),.1), [
 (r'd^2=24^2+\blk^2=676,\quad d=\blk', r'Pythagorean theorem. In km.'),
 (r'\tan\theta=\dfrac{\blk}{24}\approx0.4167', r'Opposite over adjacent.'),
 (r'\theta\approx\blk^\circ,\quad\text{bearing }\blk^\circ', r'Use the $\tan^{-1}$ key. Three figures.')], ['10','26','10','23','023'])
def go(*legs):
    e=sum(d*dg(sin,b) for d,b in legs); n=sum(d*dg(cos,b) for d,b in legs); return math.hypot(e,n), math.degrees(math.atan2(e,n))%360
def trip2(ans,*legs): d,b=go(*legs); return near(d,ans[0],1e-6) and round(b)==ans[1]
assert trip2((26,23),(24,0),(10,90))
P(r'A girl walks 6 km due east and then 8 km due north. How far is she from the start?', r'10 km', near(go((6,90),(8,0))[0],10))
P(r'A man drives 15 km due south and then 8 km due west. How far is he from the start?', r'17 km', near(go((15,180),(8,270))[0],17))
P(r'A boat goes 9 km due south and then 9 km due west. Find its bearing from the start.', r'$180^\circ+45^\circ=225^\circ$', near(go((9,180),(9,270))[1],225))
P(r'A ship sails 7 km due north and then 24 km due east. Find its distance and bearing from the start.', r'25 km, $074^\circ$', trip2((25,74),(7,0),(24,90)))
P(r'A cyclist rides 12 km due east and then 5 km due south. Find the distance and bearing from the start.', r'13 km, $113^\circ$', trip2((13,113),(12,90),(5,180)))
P(r'A ship sails 30 km on a bearing of $050^\circ$. How far north and how far east does it go? Use 2 decimal places.', r'19.28 km north, 22.98 km east', ok(19.28,30*COS[50],30*dg(cos,50)) and ok(22.98,30*SIN[50],30*dg(sin,50)))
P(r'A plane flies 200 km on a bearing of $120^\circ$. How far south and how far east does it go?', r'100 km south, 173.2 km east', ok(100,200*COS[60],-200*dg(cos,120)) and ok(173.2,200*SIN[60],200*dg(sin,120),1))
P(r'A bird flies 10 km on a bearing of $340^\circ$. How far north and how far west does it go?', r'9.40 km north, 3.42 km west', ok(9.40,10*COS[20],10*dg(cos,340)) and ok(3.42,10*SIN[20],-10*dg(sin,340)))
P(r'A truck drives 30 km on a bearing of $210^\circ$. How far south and how far west does it go?', r'25.98 km south, 15 km west', ok(25.98,30*COS[30],-30*dg(cos,210)) and ok(15,30*SIN[30],-30*dg(sin,210)))
P(r'A drone flies 6 km on a bearing of $040^\circ$ and then 8 km on a bearing of $130^\circ$. Find its distance and bearing from the start.', r'10 km, $093^\circ$', trip2((10,93),(6,40),(8,130)))
M(r'A boat goes 3 km due north and then 3 km due \textbf{west}. Femi wrote: \; $\tan\theta=\dfrac33=1$, so the bearing from the start is $045^\circ$. \; What went wrong? Write the correct answer.', r'The boat is west of north. $360^\circ-45^\circ=315^\circ$', near(go((3,0),(3,270))[1],315))
W(r'A rescue helicopter flies 40 km due south and then 30 km due west. How far is it from its base? On what bearing must it fly home?', r'50 km, $037^\circ$', near(go((40,180),(30,270))[0],50) and round((go((40,180),(30,270))[1]+180)%360)==37)
W(r'A map-making drone flies 300 m due east, then 400 m on a bearing of $150^\circ$. How far is it from the start, to the nearest meter?', r'346.4 m south, 500 m east; 608 m', ok(608,math.hypot(300+400*SIN[30],400*COS[30]),go((300,90),(400,150))[0],0) and ok(346.4,400*COS[30],-400*dg(cos,150),1))
X(r'You walk 5 km due west, then 12 km due north. How far are you from the start?', r'13 km', near(go((5,270),(12,0))[0],13))
X(r'A car goes 10 km on a bearing of $060^\circ$. How far north does it go?', r'5 km', near(10*dg(cos,60),5))
X(r'You walk 2 km north, then 2 km east. Find your bearing from the start.', r'$045^\circ$', near(go((2,0),(2,90))[1],45))
