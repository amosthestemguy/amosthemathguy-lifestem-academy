from api import *
from math import hypot
def rd(d): return d*pi/180
def dg(r): return r*180/pi
def sn(d): return sin(rd(d))
def cs(d): return cos(rd(d))
def tn(d): return tan(rd(d))
def cr(b,c,A): return sqrt(b*b+c*c-2*b*c*cs(A))       # cosine rule, side
def ca(a,b,c): return dg(acos((b*b+c*c-a*a)/(2*b*c)))  # cosine rule, angle opposite a
dgs=lambda u: sp.rad(u)
Sn,Cs,Tn=(lambda d: sp.sin(sp.rad(d))),(lambda d: sp.cos(sp.rad(d))),(lambda d: sp.tan(sp.rad(d)))
def roots(f): return [d for d in range(361) if abs(f(d))<1e-9]
def leg(br,d,at=(0,0)): return (at[0]+d*sn(br),at[1]+d*cs(br))
def bear(p,q): return dg(math.atan2(q[0]-p[0],q[1]-p[1]))%360
def dist(p,q): return hypot(p[0]-q[0],p[1]-q[1])
def fig(s): return r'\par\vspace{3pt}{\centering '+s+r'\par}'
def TK(b,o=''): return r'\begin{tikzpicture}[font=\footnotesize,line cap=round,line join=round,>=Stealth'+o+']'+b+r'\end{tikzpicture}'
def trg(b,c,A,k,la='',lb='',lc='',ang=''):
    """triangle ABC to scale, A at left, AB = c along the base"""
    C=(b*k*cs(A),b*k*sn(A)); B=(c*k,0)
    s=r'\draw[semithick] (0,0)--(%.3f,0)--(%.3f,%.3f)--cycle;'%(B[0],*C)
    s+=r'\node[left] at (0,0){$A$};\node[right] at (%.3f,0){$B$};\node[above] at (%.3f,%.3f){$C$};'%(B[0],*C)
    if lc: s+=r'\node[below] at (%.3f,0){\scriptsize %s};'%(B[0]/2,lc)
    if lb: s+=r'\node[left] at (%.3f,%.3f){\scriptsize %s};'%(C[0]/2,C[1]/2,lb)
    if la: s+=r'\node[right] at (%.3f,%.3f){\scriptsize %s};'%((B[0]+C[0])/2,C[1]/2,la)
    if ang: s+=r'\draw (0:.3) arc (0:%s:.3);\node at (%.2f:.62){\scriptsize$%s^\circ$};'%(A,A/2,ang)
    return s
def north(p,l=.75): return r'\draw[thin,->] (%.3f,%.3f)--++(0,%s) node[above,inner sep=1pt]{\tiny N};'%(p[0],p[1],l)
def axes(ys,u=.75,w=.5,X=12,body=''):
    s=r'\draw[black!30,thin,xstep=%scm,ystep=%scm] (0,%.3f) grid (%.3f,%.3f);'%(w,u/2,-ys*u,X*w,ys*u)
    s+=r'\draw[semithick,->] (0,0)--(%.3f,0) node[right]{\scriptsize$x$};\draw[semithick,->] (0,%.3f)--(0,%.3f) node[above]{\scriptsize$y$};'%(X*w+.35,-ys*u-.1,ys*u+.3)
    for i in range(2 if X<=6 else 3,X+1,2 if X<=6 else 3): s+=r'\node[below,inner sep=1.5pt,font=\tiny,fill=white] at (%.3f,-.05){$%d$};'%(i*w,i*30)
    for j in range(-ys,ys+1): s+=r'\node[left,font=\tiny,inner sep=2pt] at (0,%.3f){$%d$};'%(j*u,j)
    return TK(s+body)
def curve(expr,u=.75,w=.5,X=12): return r'\draw[semithick,domain=0:%d,samples=120,smooth] plot ({\x/30*%s},{%s*(%s)});'%(X*30,w,u,expr)
def table(xs,ys): return r'{\scriptsize\setlength{\tabcolsep}{0pt}\renewcommand{\arraystretch}{1.35}\begin{tabular}{|'+r'>{\centering\arraybackslash}p{.075\linewidth}|'*(len(xs)+1)+r'}\hline $x$&'+'&'.join(map(str,xs))+r'\\\hline $y$&'+'&'.join(ys)+r'\\\hline\end{tabular}}'

T('11-01',split=3)
R(r'Exact values: $\sin 30^\circ=\cos 60^\circ=\frac12$, \; $\sin 60^\circ=\cos 30^\circ=\frac{\sqrt3}2$, \; $\sin 45^\circ=\cos 45^\circ=\frac1{\sqrt2}$, \; $\tan 30^\circ=\frac1{\sqrt3}$, \; $\tan 45^\circ=1$, \; $\tan 60^\circ=\sqrt3$. With two triangles, find the shared side first.')
F(r'Without tables, find $\sin^2 45^\circ+\tan 60^\circ\cos 30^\circ$.', [
 (r'\sin^2 45^\circ=\left(\tfrac{1}{\sqrt2}\right)^2=\dfrac{1}{\blk}', r'Square the top and the bottom.'),
 (r'\tan 60^\circ\cos 30^\circ=\sqrt3\times\tfrac{\sqrt3}{2}=\dfrac{\blk}{2}', r'$\sqrt3\times\sqrt3=3$'),
 (r'\tfrac12+\tfrac32=\blk', r'Add.')], ['2','3','2'])
P(r'Without tables, find $\sin 30^\circ+\tan 45^\circ$.', r'$\frac32$', Sn(30)+Tn(45)==Rational(3,2))
P(r'Without tables, find $\sin^2 60^\circ-\cos^2 60^\circ$.', r'$\frac12$', Sn(60)**2-Cs(60)**2==Rational(1,2))
P(r'(JAMB style) Simplify $\dfrac{\tan 60^\circ\cos 60^\circ}{\sin 60^\circ}$.\wbopts{$\frac12$}{$1$}{$\sqrt3$}{$2$}', r'B (1)', simplify(Tn(60)*Cs(60)/Sn(60))==1)
P(r'$\theta$ is acute and $\tan\theta=\dfrac{20}{21}$. Find $\sin\theta$ and $\cos\theta$.', r'$\frac{20}{29}$ and $\frac{21}{29}$', 20**2+21**2==29**2)
P(r'A ladder 10 m long makes $60^\circ$ with the ground. How high up the wall does it reach? Give the exact height.', r'$5\sqrt3$ m', simplify(10*Sn(60)-5*sp.sqrt(3))==0)
h=1.7; F_=0; A_=-h*sqrt(3); B_=-h/sqrt(3)
P(r'$AB=24$ m. Find the height $h$ of the mast to 1 decimal place.'+fig(TK(r'\draw[semithick] (%.3f,0)--(0,0)--(0,%s)--cycle;\draw (%.3f,0)--(0,%s);\draw (0,.16)--(-.16,.16)--(-.16,0);\draw (%.3f,0)++(0:.4) arc (0:30:.4);\draw (%.3f,0)++(0:.28) arc (0:60:.28);\node at (%.3f,.17){\tiny$30^\circ$};\node at (%.3f,.24){\tiny$60^\circ$};\node[below] at (%.3f,0){$A$};\node[below] at (%.3f,0){$B$};\node[right] at (0,.85){$h$};\node[below] at (%.3f,0){\scriptsize 24 m};'%(A_,h,B_,h,A_,B_,A_+.63,B_+.45,A_,B_,(A_+B_)/2))), r'20.8 m ($12\sqrt3$)', near(12*sqrt(3)/tn(30)-12*sqrt(3)/tn(60),24) and round(12*sqrt(3),1)==20.8)
P(r'From the top of a tower 40 m high, the angles of depression of two boats, in line with its foot, are $45^\circ$ and $30^\circ$. How far apart are the boats, to 1 decimal place?', r'29.3 m', round(40/tn(30)-40/tn(45),1)==29.3)
P(r'A cuboid is 6 cm long, 2 cm wide and 3 cm high. Find its space diagonal, and the angle the diagonal makes with the base, to 1 decimal place.', r'7 cm; $25.4^\circ$', sqrt(36+4+9)==7 and round(dg(atan(3/sqrt(40))),1)==25.4)
P(r'A pyramid has a square base of side 10 cm and vertical height 12 cm. Find the angle between a sloping face and the base, to 1 decimal place.', r'$67.4^\circ$', round(dg(atan(12/5)),1)==67.4)
P(r'(WAEC style) A flagstaff stands on top of a building. From a point 30 m from the foot of the building, the angles of elevation of the bottom and top of the flagstaff are $40^\circ$ and $48^\circ$. Find the length of the flagstaff to 1 decimal place.', r'8.1 m', round(30*(tn(48)-tn(40)),1)==8.1)
M(r'Zara found $\sin^2 30^\circ$ like this: $\sin^2 30^\circ=2\times\frac12=1$. What went wrong? Write the correct answer.', r'$\sin^2 30^\circ$ means $(\sin 30^\circ)^2$, not 2 times. $\frac12\times\frac12=\frac14$', Sn(30)**2==Rational(1,4))
W(r'A ramp for wheelchairs rises 0.5 m. It makes an angle of $4.8^\circ$ with the ground. How long is the ramp, to 1 decimal place?', r'6.0 m', round(.5/sn(4.8),1)==6.0)
W(r'A drone is 45 m above level ground. The angle of depression of its landing pad is $32^\circ$. How far must it fly horizontally to be above the pad, to the nearest metre?', r'72 m', round(45/tn(32))==72)
X(r'Without tables, find $2\cos 60^\circ+\tan 45^\circ$.', r'2', 2*Cs(60)+Tn(45)==2)
X(r'$\theta$ is acute and $\cos\theta=\frac{7}{25}$. Find $\sin\theta$.', r'$\frac{24}{25}$', 25**2-7**2==24**2)
X(r'Find the space diagonal of a cuboid 1 cm by 4 cm by 8 cm.', r'9 cm', sqrt(1+16+64)==9)

T('11-02',split=3)
R(r'Find the quadrant. Find the reference angle (the acute angle to the $x$-axis). Attach the sign: \textbf{A}ll positive in the 1st, \textbf{S}ine in the 2nd, \textbf{T}angent in the 3rd, \textbf{C}osine in the 4th.')
F(r'Find $\cos 225^\circ$.', [
 (r'\text{Quadrant: }\blk', r'$225^\circ$ is between $180^\circ$ and $270^\circ$.'),
 (r'225^\circ-\blk^\circ=\blk^\circ', r'Reference angle'),
 (r'\cos 225^\circ=\blk\cos 45^\circ=-\dfrac{1}{\sqrt2}', r'Write the sign, $+$ or $-$.')], ['3rd','180','45','$-$'])
P(r'Find $\sin 150^\circ$.', r'$\frac12$', Sn(150)==Rational(1,2))
P(r'Find $\cos 210^\circ$.', r'$-\frac{\sqrt3}{2}$', Cs(210)==-sp.sqrt(3)/2)
P(r'Find $\tan 150^\circ$.', r'$-\frac{1}{\sqrt3}$', simplify(Tn(150)+1/sp.sqrt(3))==0)
P(r'Find $\sin 300^\circ$.', r'$-\frac{\sqrt3}{2}$', Sn(300)==-sp.sqrt(3)/2)
P(r'Given $\cos 35^\circ=0.8192$, find $\cos 145^\circ$ and $\cos 325^\circ$.', r'$-0.8192$ and $0.8192$', near(cs(145),-.8192,1e-4) and near(cs(325),.8192,1e-4))
P(r'(JAMB style) $\theta$ is obtuse and $\sin\theta=\frac{24}{25}$. Find $\tan\theta$.\wbopts{$-\frac{24}{7}$}{$-\frac{7}{24}$}{$\frac{7}{24}$}{$\frac{24}{7}$}', r'A ($-\frac{24}{7}$)', near(tan(pi-asin(24/25)),-24/7))
P(r'Solve $\cos\theta=\dfrac{\sqrt3}{2}$ for $0^\circ\le\theta\le 360^\circ$.', r'$30^\circ$, $330^\circ$', roots(lambda d: cs(d)-sqrt(3)/2)==[30,330])
P(r'Solve $\tan\theta=-\sqrt3$ for $0^\circ\le\theta\le 360^\circ$.', r'$120^\circ$, $300^\circ$', roots(lambda d: sn(d)+sqrt(3)*cs(d))==[120,300])
P(r'Solve $4\cos^2\theta-3=0$ for $0^\circ\le\theta\le 360^\circ$.', r'$30^\circ$, $150^\circ$, $210^\circ$, $330^\circ$', roots(lambda d: 4*cs(d)**2-3)==[30,150,210,330])
P(r'(WAEC style) Solve $5\cos\theta+2=0$ for $0^\circ\le\theta\le 360^\circ$, correct to 1 decimal place.', r'$113.6^\circ$, $246.4^\circ$', round(dg(acos(-.4)),1)==113.6 and round(360-dg(acos(-.4)),1)==246.4)
M(r'Solve $\sin\theta=-\frac12$ for $0^\circ\le\theta\le 360^\circ$. Peter wrote: $\theta=30^\circ$ or $150^\circ$. What went wrong? Write the correct answers.', r'Peter forgot the minus sign. Sine is negative in the 3rd and 4th quadrants: $210^\circ$, $330^\circ$', roots(lambda d: sn(d)+.5)==[210,330])
W(r'The height of a seat on a big wheel, in metres, is $h=12-10\cos\theta$. The wheel has turned $\theta$ from the bottom. Find $h$ when $\theta=120^\circ$. For which two angles in one turn is $h=7$?', r'17 m; $60^\circ$ and $300^\circ$', near(12-10*cs(120),17) and roots(lambda d: 12-10*cs(d)-7)==[60,300])
W(r'The voltage of the electricity in a house is $v=325\sin\theta$. Find $v$ when $\theta=90^\circ$ and when $\theta=210^\circ$.', r'325 volts; $-162.5$ volts', near(325*sn(90),325) and near(325*sn(210),-162.5))
X(r'Find $\cos 135^\circ$.', r'$-\frac{1}{\sqrt2}$', simplify(Cs(135)+1/sp.sqrt(2))==0)
X(r'Solve $\sin\theta=1$ for $0^\circ\le\theta\le 360^\circ$.', r'$90^\circ$', roots(lambda d: sn(d)-1)==[90])
X(r'Which quadrant has $\cos\theta$ and $\tan\theta$ both negative?', r'the 2nd', cs(120)<0 and tn(120)<0)

T('11-03',split=3)
R(r'Add $360^\circ$ to make a negative angle positive. \; $\sin(-\theta)=-\sin\theta$, \; $\cos(-\theta)=\cos\theta$, \; $\tan(-\theta)=-\tan\theta$. \; Complementary angles: $\sin(90^\circ-\theta)=\cos\theta$.')
F(r'Find $\cos(-150^\circ)$.', [
 (r'\cos(-150^\circ)=\cos\blk^\circ', r'$\cos(-\theta)=\cos\theta$'),
 (r'180^\circ-150^\circ=\blk^\circ', r'2nd quadrant: reference angle'),
 (r'\cos 150^\circ=\blk\cos 30^\circ=-\dfrac{\sqrt3}{2}', r'Write the sign for the 2nd quadrant.')], ['150','30','$-$'])
P(r'Write $-75^\circ$ as a positive angle less than $360^\circ$.', r'$285^\circ$', -75%360==285)
P(r'Write $-480^\circ$ as a positive angle less than $360^\circ$.', r'$240^\circ$', -480%360==240)
P(r'Find $\sin(-45^\circ)$.', r'$-\frac{1}{\sqrt2}$', simplify(Sn(-45)+1/sp.sqrt(2))==0)
P(r'Find $\cos(-30^\circ)$.', r'$\frac{\sqrt3}{2}$', Cs(-30)==sp.sqrt(3)/2)
P(r'Find $\tan(-135^\circ)$.', r'1', Tn(-135)==1)
P(r'Find $\sin(-330^\circ)$.', r'$\frac12$', Sn(-330)==Rational(1,2))
P(r'Given $\sin 32^\circ=0.5299$, find $\cos 58^\circ$ and $\sin(-32^\circ)$.', r'0.5299 and $-0.5299$', near(cs(58),.5299,1e-4) and near(sn(-32),-.5299,1e-4))
P(r'Solve $\sin x=\cos 48^\circ$, where $x$ is acute.', r'$x=42^\circ$', near(sn(42),cs(48)))
P(r'(JAMB style) $\cos(2x+15^\circ)=\sin 3x$ and both angles are acute. Find $x$.\wbopts{$15^\circ$}{$18^\circ$}{$21^\circ$}{$25^\circ$}', r'A ($15^\circ$)', solve(2*x+15+3*x-90)==[15] and near(cs(45),sn(45)))
P(r'(WAEC style) Without using tables, find $\dfrac{\cos 41^\circ}{\sin 49^\circ}-3\sin(-30^\circ)$.', r'$\frac52$', near(cs(41)/sn(49)-3*sn(-30),2.5))
M(r'Blessing wrote: $\cos(-60^\circ)=-\cos 60^\circ=-\frac12$. What went wrong? Write the correct answer.', r'For cosine the minus sign disappears: $\cos(-60^\circ)=\cos 60^\circ=\frac12$. ($-60^\circ$ is in the 4th quadrant.)', Cs(-60)==Rational(1,2))
W(r'A valve on a water pipe is turned $250^\circ$ clockwise. What anticlockwise turn from the start would leave it in the same position?', r'$110^\circ$', -250%360==110)
W(r'The arm of a robot starts at $0^\circ$. It turns $-135^\circ$ and then $-90^\circ$. Write its final position as a positive angle less than $360^\circ$.', r'$135^\circ$', (-135-90)%360==135)
X(r'Write $-15^\circ$ as a positive angle less than $360^\circ$.', r'$345^\circ$', -15%360==345)
X(r'Find $\cos(-90^\circ)$.', r'0', Cs(-90)==0)
X(r'Write $\sin 81^\circ$ as the cosine of an acute angle.', r'$\cos 9^\circ$', near(sn(81),cs(9)))

T('11-04',split=2)
R(r'For $y=a\sin bx$ and $y=a\cos bx$ ($a$, $b$ positive): amplitude $=a$, period $=\dfrac{360^\circ}{b}$. \; $\sin x$ and $\cos x$ are never more than 1 or less than $-1$. \; To solve with a graph, draw a horizontal line and read down.')
F(r'State the amplitude and period of $y=6\sin 3x$.', [
 (r'\text{amplitude}=\blk', r'$a=6$: the height of the wave'),
 (r'\text{period}=360^\circ\div\blk=\blk^\circ', r'$b=3$: three waves fit into $360^\circ$.')], ['6','3','120'])
P(r'Complete the table for $y=2\cos x$. Draw the graph.\par\vspace{4pt}'+table([0,60,90,120,180,240,270,300,360],['2','','0','','','','','',''])+fig(axes(2,u=.8)), r'$2,\ 1,\ 0,\ -1,\ -2,\ -1,\ 0,\ 1,\ 2$; a smooth wave through these points', all(near(2*cs(d),v) for d,v in zip([0,60,90,120,180,240,270,300,360],[2,1,0,-1,-2,-1,0,1,2])))
P(r'Use the graph of $y=\sin x$ to solve $\sin x=0.8$ for $0^\circ\le x\le 360^\circ$. Give answers to the nearest $5^\circ$.'+fig(axes(1,u=1.5,body=curve('sin(\\x)',u=1.5))), r'About $55^\circ$ and $125^\circ$', round(dg(asin(.8))/5)*5==55 and round((180-dg(asin(.8)))/5)*5==125)
P(r'State the amplitude and period of $y=7\cos 2x$.', r'7 and $180^\circ$', max(round(7*cs(2*d),9) for d in range(361))==7 and 360/2==180)
P(r'State the period of $y=\sin\dfrac{x}{4}$.', r'$1{,}440^\circ$', 360/Q(1,4)==1440)
P(r'Find the greatest and least values of $y=5\sin x-2$.', r'3 and $-7$', max(5*sn(d)-2 for d in range(361))==3 and min(5*sn(d)-2 for d in range(361))==-7)
P(r'(JAMB style) Find the least value of $6-2\sin x$.\wbopts{$-2$}{$4$}{$6$}{$8$}', r'B (4)', min(6-2*sn(d) for d in range(361))==4)
P(r'The graph shows $y=a\cos bx$. Find $a$ and $b$.'+fig(axes(2,u=.5,w=.45,body=curve('2*cos(3*\\x)',u=.5,w=.45))), r'$a=2$, $b=3$', near(2*cs(3*0),2) and 360/3==120)
P(r'(WAEC style) Complete the table for $y=\sin x+2\cos x$ to 2 decimal places. Draw the graph. Solve $\sin x+2\cos x=0$, to the nearest degree.\par\vspace{4pt}'+table([0,30,60,90,120,150,180],['2','','1.87','','','',''])+fig(axes(2,u=.55,w=.8,X=6)), r'2, 2.23, 1.87, 1, $-0.13$, $-1.23$, $-2$; $x\approx 117^\circ$', [round(sn(d)+2*cs(d),2) for d in range(0,181,30)]==[2,2.23,1.87,1,-.13,-1.23,-2] and round(180-dg(atan(2)))==117)
P(r'How many full waves of $y=\cos 5x$ are there from $0^\circ$ to $360^\circ$?', r'5', 360/(360/5)==5)
P(r'For which values of $x$ from $0^\circ$ to $360^\circ$ is $\cos x$ equal to $-1$?', r'$180^\circ$', roots(lambda d: cs(d)+1)==[180])
M(r'Rita wrote: the period of $y=\sin 4x$ is $360^\circ\times 4=1{,}440^\circ$. What went wrong? Write the correct period.', r'Divide by $b$, because 4 waves fit into $360^\circ$: $360^\circ\div 4=90^\circ$', 360/4==90)
W(r'The depth of water in a harbour, in metres, is $d=5+2\sin(30t)^\circ$, where $t$ is the time in hours after midnight. Find the greatest depth, the first time it happens, and the depth at $t=9$.', r'7 m; at 3 a.m.; 3 m', near(5+2*sn(90),7) and 90/30==3 and near(5+2*sn(270),3))
X(r'State the amplitude and period of $y=8\sin 6x$.', r'8 and $60^\circ$', 360/6==60)
X(r'Find the greatest and least values of $y=3\cos x+1$.', r'4 and $-2$', (3*1+1,3*-1+1)==(4,-2))
X(r'State the period of $y=\cos 9x$.', r'$40^\circ$', 360/9==40)

T('11-05',split=3)
R(r'Sine rule: $\dfrac{a}{\sin A}=\dfrac{b}{\sin B}=\dfrac{c}{\sin C}$ (a side and its opposite angle). Cosine rule: $a^2=b^2+c^2-2bc\cos A$ and $\cos A=\dfrac{b^2+c^2-a^2}{2bc}$. \; Area $=\frac12ab\sin C$.')
F(r'In triangle $ABC$, $b=8$ cm, $c=15$ cm and $A=60^\circ$. Find $a$.', [
 (r'a^2=8^2+15^2-2(8)(15)\cos 60^\circ', r'Two sides and the included angle: cosine rule'),
 (r'a^2=64+225-\blk', r'$240\times 0.5$'),
 (r'a^2=\blk,\quad a=\blk\text{ cm}', r'Take the square root.')], ['120','169','13'])
b1=9*sn(80)/sn(35); c1=9*sn(65)/sn(35)
P(r'$A=35^\circ$, $B=80^\circ$ and $a=9$ cm. Find $b$ to 1 decimal place.'+fig(TK(trg(b1,c1,35,.17,la='9 cm',lb='$b$',ang=35)+r'\node at (%.3f,.28){\scriptsize$80^\circ$};'%(c1*.17-.33))), r'15.5 cm', round(b1,1)==15.5)
P(r'$A=48^\circ$, $B=62^\circ$ and $c=14$ cm. Find $C$. Then find $a$ to 1 decimal place.', r'$70^\circ$; 11.1 cm', 180-48-62==70 and round(14*sn(48)/sn(70),1)==11.1)
P(r'$a=12$ cm, $b=9$ cm and $A=70^\circ$. Find $B$ to 1 decimal place.', r'$44.8^\circ$', round(dg(asin(9*sn(70)/12)),1)==44.8)
P(r'Find $a$.'+fig(TK(trg(9,15,120,.17,la='$a$',lb='9 cm',lc='15 cm')+r'\draw (0:.25) arc (0:120:.25);\node at (55:.5){\scriptsize$120^\circ$};')), r'21 cm', near(cr(9,15,120),21))
P(r'$b=8$ cm, $c=11$ cm and $A=42^\circ$. Find $a$ to 1 decimal place.', r'7.4 cm', round(cr(8,11,42),1)==7.4)
P(r'A triangle has sides 5 cm, 8 cm and 11 cm. Find its largest angle to 1 decimal place.', r'$113.6^\circ$', round(ca(11,5,8),1)==113.6)
P(r'Two sides of a triangle are 14 cm and 9 cm. The angle between them is $30^\circ$. Find the area.', r'31.5 cm$^2$', near(.5*14*9*sn(30),31.5))
P(r'(JAMB style) Two sides of a triangle are 12 cm and 8 cm. Its area is 24 cm$^2$. Find the acute angle between them.\wbopts{$30^\circ$}{$45^\circ$}{$60^\circ$}{$75^\circ$}', r'A ($30^\circ$)', near(.5*12*8*sn(30),24))
P(r'A triangle has sides 8 cm, 9 cm and 12 cm. Find its smallest angle to 1 decimal place.', r'$41.8^\circ$', round(ca(8,9,12),1)==41.8)
P(r'(WAEC style) In triangle $PQR$, $PQ=10$ cm, $PR=8$ cm and $\angle QPR=55^\circ$. Find, to 1 decimal place, $QR$ and $\angle PQR$.', r'8.5 cm; $50.5^\circ$', round(cr(8,10,55),1)==8.5 and round(ca(8,10,cr(8,10,55)),1)==50.5)
M(r'$b=4$, $c=6$ and $A=60^\circ$. Ugo wrote: $a^2=16+36-48\cos 60^\circ=4\cos 60^\circ=2$. What went wrong? Write the correct value of $a^2$.', r'Ugo subtracted 48 before multiplying by $\cos 60^\circ$. $48\times 0.5=24$ first, then $a^2=52-24=28$.', near(cr(4,6,60)**2,28))
W(r'Two sides of a triangular plot of land are 40 m and 60 m. The angle between them is $70^\circ$. Find the area to the nearest square metre.', r'1,128 m$^2$', round(.5*40*60*sn(70))==1128)
W(r'A surveyor stands at $P$. A tree is 120 m away and a well is 90 m away. The angle between the two lines is $75^\circ$. How far is the tree from the well, to the nearest metre?', r'130 m', round(cr(120,90,75))==130)
X(r'$A=30^\circ$, $B=45^\circ$, $a=8$. Find $b$ to 1 decimal place.', r'11.3', round(8*sn(45)/sn(30),1)==11.3)
X(r'$b=5$, $c=21$, $A=60^\circ$. Find $a$ to 1 decimal place.', r'19.0', round(cr(5,21,60),1)==19.0)
X(r'Sides 10 cm and 6 cm, included angle $150^\circ$. Find the area.', r'15 cm$^2$', near(.5*60*sn(150),15))

T('11-06',split=3)
R(r'Draw a sketch with a north line at every point. Bearings are clockwise from north, with three figures. Back bearing: add or subtract $180^\circ$. At a turning point: angle inside the triangle $=180^\circ-$ turn. Then use the sine or cosine rule.')
F(r'A ship sails 15 km on a bearing of $050^\circ$, then 8 km on a bearing of $140^\circ$. How far is it from its start, and on what bearing?', [
 (r'180^\circ-(140^\circ-50^\circ)=\blk^\circ', r'Angle inside the triangle at the turn'),
 (r'\sqrt{15^2+8^2}=\blk\text{ km}', r'A right angle, so use Pythagoras.'),
 (r'\tan A=\dfrac{8}{15},\quad A\approx 28.1^\circ', r'Angle at the start'),
 (r'50^\circ+28.1^\circ\approx 078^\circ', r'It turned clockwise, so add.')], ['90','17'])
P(r'Find the back bearing of $095^\circ$.', r'$275^\circ$', (95+180)%360==275)
P(r'The bearing of $Q$ from $P$ is $285^\circ$. Find the bearing of $P$ from $Q$.', r'$105^\circ$', (285+180)%360==105)
P(r'A car drives on a bearing of $045^\circ$, then on a bearing of $130^\circ$. Find the angle inside the triangle at the turning point.', r'$95^\circ$', 180-(130-45)==95)
q,r_=leg(30,9),leg(90,15); k=.16
P(r'Two ships leave port $P$, as shown. How far apart are they, to 1 decimal place?'+fig(TK(north((0,0),1.6)+r'\draw[semithick] (%.3f,%.3f)--(0,0)--(%.3f,%.3f);\draw[dashed] (%.3f,%.3f)--(%.3f,%.3f);\node[left] at (0,0){$P$};\node[right] at (%.3f,%.3f){$Q$};\node[right] at (%.3f,%.3f){$R$};\node[right] at (.33,.5){\scriptsize 9 km};\node[below] at (1.2,0){\scriptsize 15 km};\draw (0,.6) arc (90:60:.6);\node at (75:.8){\tiny$30^\circ$};\draw (0,0) rectangle (0,0);'%(q[0]*k,q[1]*k,r_[0]*k,r_[1]*k,q[0]*k,q[1]*k,r_[0]*k,r_[1]*k,q[0]*k,q[1]*k,r_[0]*k,r_[1]*k))+r'\par{\scriptsize $R$ is due east of $P$.}'), r'13.1 km', round(dist(q,r_),1)==13.1)
P(r'Town $Q$ is 6 km from $P$ on a bearing of $320^\circ$. Town $R$ is 9 km from $P$ on a bearing of $050^\circ$. Find $QR$ to 1 decimal place.', r'10.8 km', round(dist(leg(320,6),leg(50,9)),1)==10.8)
P(r'(JAMB style) A girl walks 9 km due east and then 12 km due north. How far is she from her start?\wbopts{3 km}{15 km}{21 km}{108 km}', r'B (15 km)', hypot(9,12)==15)
b=leg(20,8); c=leg(80,7,b)
P(r'A boat sails 8 km from $A$ to $B$ on a bearing of $020^\circ$, then 7 km to $C$ on a bearing of $080^\circ$. Find $AC$.', r'13 km', near(dist((0,0),c),13))
P(r'In Problem 7, find the bearing of $C$ from $A$ to the nearest degree.', r'$048^\circ$', round(bear((0,0),c))==48)
P(r'$B$ is 12 km due east of $A$. A mast is on a bearing of $050^\circ$ from $A$ and $320^\circ$ from $B$. How far is the mast from $A$, to 1 decimal place?', r'9.2 km', round(12*sn(50)/sn(90),1)==9.2 and round(bear((12,0),leg(50,12*sn(50))))==320)
q=leg(75,25); r_=leg(145,40,q)
P(r'(WAEC style) Town $Q$ is 25 km from $P$ on a bearing of $075^\circ$. Town $R$ is 40 km from $Q$ on a bearing of $145^\circ$. Find $PR$ to 1 decimal place, and the bearing of $R$ from $P$ to the nearest degree.', r'53.9 km; $119^\circ$', round(dist((0,0),r_),1)==53.9 and round(bear((0,0),r_))==119)
M(r'The bearing of $B$ from $A$ is $230^\circ$. Ali wrote: the bearing of $A$ from $B$ is $230^\circ+180^\circ=410^\circ$. What went wrong? Write the correct bearing.', r'A bearing is less than $360^\circ$. $230^\circ$ is more than $180^\circ$, so subtract: $050^\circ$', 230-180==50)
c=leg(130,400,leg(40,300))
W(r'A rescue plane leaves its base. It flies 300 km on a bearing of $040^\circ$ and then 400 km on a bearing of $130^\circ$. How far is it from its base? On what bearing must it fly to go straight back, to the nearest degree?', r'500 km; $273^\circ$', near(dist((0,0),c),500) and round(bear(c,(0,0)))==273)
X(r'Find the back bearing of $145^\circ$.', r'$325^\circ$', 145+180==325)
X(r'Ships leave a port on bearings $015^\circ$ and $075^\circ$. Find the angle between them.', r'$60^\circ$', 75-15==60)
X(r'Kofi walks 6 km south, then 8 km east. How far from the start is he?', r'10 km', hypot(6,8)==10)
