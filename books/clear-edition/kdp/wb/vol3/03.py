from api import *
F0,P0,M0,W0=F,P,M,W
_st=lambda q: re.sub(r'(?<!\})\\dfrac',lambda m: r'\rule[-.95em]{0pt}{2.7em}\dfrac',q)
import re
def F(q,st,b): F0(q,[((r'\rule[-1.25em]{0pt}{3.2em}' if r'\dfrac' in m else '')+m,n) for m,n in st],b)
def P(q,a,c): P0(_st(q),a,c)
def M(q,a,c): M0(_st(q),a,c)
def W(q,a,c): W0(_st(q),a,c)
I=sp.I; oo=sp.oo; Iv=sp.Interval; Io=sp.Interval.open; Lo=sp.Interval.Lopen; Ro=sp.Interval.Ropen; R2=sp.sqrt; Qx=sp.Rational
def same(u,v): return sp.simplify(sp.sympify(u)-sp.sympify(v))==0
def zer(e): return set(sp.solve(e,x))
def ine(r): return sp.solve_univariate_inequality(r,x,relational=False)
def ax(xm,xM,ym,yM,body,w=5.8,h=4.9): return r'\begin{tikzpicture}\begin{axis}[ctc,width=%scm,height=%scm,xmin=%s,xmax=%s,ymin=%s,ymax=%s,every axis plot/.append style={black,thick}]%s\end{axis}\end{tikzpicture}'%(w,h,xm,xM,ym,yM,body)
def G(n=5,c=.38): return r'\par\vspace{3pt}\centerline{\tikzset{step=1}\grid[%s]{%s}}'%(c,n)
from math import radians
D_=lambda d: sp.pi*d/180
def dg(f,d): return f(radians(d))
def fig(q,f,w=.42): return r'\begin{minipage}[t]{%s\linewidth}\raggedright %s\end{minipage}\hfill\raisebox{\dimexpr-\height+1.8ex}{%s}'%(w,q,f)
def rt(ang,la,lo,lh,lt,h=2.0,wmax=3.1):
    "right triangle to scale: angle in degrees at the left, right angle at the right"
    a=wmax; o=a*tan(radians(ang))
    if o>h: a,o=h/tan(radians(ang)),h
    return r'\begin{tikzpicture}[font=\small]\draw[thick] (0,0)--(%.3f,0)--(%.3f,%.3f)--cycle;\draw (%.3f,0) rectangle +(-.2,.2);\draw (.55,0) arc(0:%s:.55);\node at (%s:%s) {%s};\node[below] at (%.3f,0) {%s};\node[right] at (%.3f,%.3f) {%s};\node[above left=-1pt] at (%.3f,%.3f) {%s};\end{tikzpicture}'%(a,a,o,a,ang,ang/2,1.2 if ang<25 else .95,lt,a/2,la,a,o/2,lo,a/2,o/2,lh)
def pl(q):
    "a Fraction of pi as a tick label"
    q=Q(q); n,d=q.numerator,q.denominator; s='-' if n<0 else ''; n=abs(n)
    return '$0$' if n==0 else r'$%s%s$'%(s,(r'\frac{%s\pi}{%d}'%('' if n==1 else n,d) if d>1 else ('' if n==1 else str(n))+r'\pi'))
def tax(st,k0,k1,ym,yM,body=r'\addplot[draw=none] coordinates {(0,0)};',w=6.9,h=4.4,sk=1,yd=1):
    "axes for a trig graph: ticks at every st*pi from k0 to k1"
    T_=[Q(st)*k for k in range(k0,k1+1)]; s=float(st)*pi
    return r'\begin{tikzpicture}\begin{axis}[ctc,width=%scm,height=%scm,xmin=%.4f,xmax=%.4f,ymin=%s,ymax=%s,ytick distance=%s,xtick={%s},xticklabels={%s},x tick label style={font=\scriptsize,fill=white,inner sep=.8pt},every axis plot/.append style={black,thick}]%s\end{axis}\end{tikzpicture}'%(w,h,float(T_[0])*pi-.12*s,float(T_[-1])*pi+.3*s,ym-.3,yM+.3,yd,','.join('%.5f'%(float(t)*pi) for t in T_),','.join('{%s}'%(pl(t) if (k%sk==0 and t!=0) else '') for k,t in enumerate(T_)),body)
def pts(f,L): return all(near(f(float(a)*pi),b) for a,b in L)
def cen(f): return r'\par\vspace{4pt}\centerline{%s}'%f
def zc(g,L): return all(near(g(v),0,1e-9) for v in L)
def rts(f,L,hi=2*pi,N=40000):
    "L (multiples of pi, or numbers with a decimal point) is every zero of f on [0,hi)"
    L=[float(v)*pi if not isinstance(v,float) else v for v in L]
    ok=all(abs(f(v))<(1e-9 if abs(f(v))<1e-9 else .02) for v in L); a=[abs(f(i*hi/N)) for i in range(N)]
    found=[i*hi/N for i in range(1,N-1) if a[i]<=a[i-1] and a[i]<=a[i+1] and a[i]<2e-3]+([0.0] if a[0]<1e-9 else [])
    return ok and all(min(abs(u-v) for v in L)<.01 for u in found) and all(min(abs(u-v) for u in found)<.01 for v in L)
def idn(f,g): return all(near(f(v),g(v),1e-8) for v in (.31,.87,1.23,2.05,2.9,3.7,4.4,5.3))
def dist(p,q): return R2((p[0]-q[0])**2+(p[1]-q[1])**2)
def mid(p,q): return (Q(p[0]+q[0],2),Q(p[1]+q[1],2))
T('03-018')
R(r'Distance: $d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}$. Midpoint: $\left(\frac{x_1+x_2}2,\frac{y_1+y_2}2\right)$. Subtract for distance. Add for midpoint. Circle: $(x-h)^2+(y-k)^2=r^2$.')
F(r'Find the center and radius: \; $x^2+y^2+8x-6y+9=0$', [
 (r'(x^2+8x)+(y^2-6y)=\blk', r'Group. Move the 9.'),
 (r'(x^2+8x+\blk)+(y^2-6y+\blk)=-9+16+9', r'Complete each square.'),
 (r'(x+4)^2+(y-3)^2=\blk', r'Factor.'),
 (r'\text{center } (-4,3),\quad r=\blk', r'The radius is the square root.')], ['$-9$','16','9','16','4'])
P(r'Find the distance between $(3,1)$ and $(8,13)$.', r'13', dist((3,1),(8,13))==13)
P(r'Find the distance between $(-2,-6)$ and $(4,-3)$.', r'$3\sqrt5$', dist((-2,-6),(4,-3))==3*R2(5))
P(r'Find the midpoint of $(-7,2)$ and $(3,10)$.', r'$(-2,6)$', mid((-7,2),(3,10))==(-2,6))
P(r'$M(4,-1)$ is the midpoint of $\overline{AB}$, and $A$ is $(1,5)$. Find $B$.', r'$(7,-7)$', mid((1,5),(7,-7))==(4,-1))
P(r'Find all $y$ so that $(2,y)$ is 10 units from $(-4,1)$.', r'$y=9$ or $y=-7$', zer((2+4)**2+(x-1)**2-100)=={9,-7})
P(r'Name the triangle with vertices $(0,0)$, $(6,2)$, $(4,8)$. Find its sides.', r'right and isosceles; $2\sqrt{10}$, $2\sqrt{10}$, $4\sqrt5$', (dist((0,0),(6,2)),dist((6,2),(4,8)),dist((0,0),(4,8)))==(2*R2(10),2*R2(10),4*R2(5)) and 40+40==80)
P(r'Write the equation of the circle with center $(3,-7)$ and radius 4.', r'$(x-3)^2+(y+7)^2=16$', 4**2==16 and ((x-3)**2+(y+7)**2).subs({x:7,y:-7})==16)
P(r'A circle has center $(-1,2)$ and passes through $(4,14)$. Write its equation.', r'$(x+1)^2+(y-2)^2=169$', dist((-1,2),(4,14))**2==169)
P(r'Find the center and radius: \mbox{$x^2+y^2-10x+2y+17=0$}', r'$(5,-1)$; $r=3$', same(expand((x-5)**2+(y+1)**2-9),x**2+y**2-10*x+2*y+17))
P(r'Graph the circle $(x+1)^2+(y-2)^2=9$. Mark the center.'+G(5,.34), r'center $(-1,2)$, radius 3; passes through $(2,2)$, $(-4,2)$, $(-1,5)$, $(-1,-1)$', all((a+1)**2+(b-2)**2==9 for a,b in ((2,2),(-4,2),(-1,5),(-1,-1))))
M(r'Ines found the midpoint of $(2,3)$ and $(8,11)$ like this: \; $\left(\frac{8-2}2,\frac{11-3}2\right)=(3,4)$. What went wrong? Write the correct answer.', r'Add the coordinates for a midpoint. Do not subtract. $(5,7)$', mid((2,3),(8,11))==(5,7))
W(r'A cell tower stands at $(0,0)$. Its signal reaches 16 miles. A town is at $(9,13)$. Units are miles. Does the signal reach the town?', r'yes; $\sqrt{250}\approx15.8<16$', dist((0,0),(9,13))==R2(250) and 250<256 and near(sqrt(250),15.8,.05))
W(r'A drone flies straight from $(-3,2)$ to $(5,17)$. Units are kilometers. It flies 34 km per hour. How many minutes does the flight take?', r'17 km; 30 minutes', dist((-3,2),(5,17))==17 and Q(17,34)*60==30)
X(r'Find the distance between $(-5,4)$ and $(3,-2)$.', r'10', dist((-5,4),(3,-2))==10)
X(r'Find the midpoint of $(6,-9)$ and $(-2,1)$.', r'$(2,-4)$', mid((6,-9),(-2,1))==(2,-4))
X(r'Find the center and radius: $(x+7)^2+(y-1)^2=36$', r'$(-7,1)$; $r=6$', 6**2==36)

T('03-019',split=3)
R(r'$180\degree=\pi$ radians. Degrees to radians: $\times\frac{\pi}{180\degree}$. Radians to degrees: $\times\frac{180\degree}{\pi}$. With $\theta$ in \textbf{radians}: $s=r\theta$, $A=\frac12r^2\theta$, $v=r\omega$.')
F(r'A sector has radius 6 cm and central angle $150\degree$. Find the arc length and the area.', [
 (r'150\degree\cdot\dfrac{\pi}{180\degree}=\dfrac{5\pi}{\blk}', r'Change to radians first.'),
 (r's=6\cdot\dfrac{5\pi}6=\blk\,\pi\text{ cm}', r'$s=r\theta$'),
 (r'A=\tfrac12\cdot\blk\cdot\dfrac{5\pi}6=\blk\,\pi\text{ cm}^2', r'$A=\frac12r^2\theta$')], ['6','5','36','15'])
P(r'Change $75\degree$ to radians.', r'$\frac{5\pi}{12}$', D_(75)==5*sp.pi/12)
P(r'Change $-210\degree$ to radians.', r'$-\frac{7\pi}6$', D_(-210)==-7*sp.pi/6)
P(r'Change $\dfrac{11\pi}{12}$ to degrees.', r'$165\degree$', D_(165)==11*sp.pi/12)
P(r'Change 1.5 radians to degrees, to one decimal place.', r'$85.9\degree$', near(1.5*180/pi,85.9,.05))
P(r'Find one positive and one negative angle coterminal with $200\degree$.', r'$560\degree$ and $-160\degree$ (others are possible)', (560-200,200+160)==(360,360))
P(r'Find the angle between 0 and $2\pi$ coterminal with $\dfrac{23\pi}6$.', r'$\frac{11\pi}6$', Q(23,6)-2==Q(11,6))
P(r'Find the reference angle of $310\degree$.', r'$50\degree$', 360-310==50)
P(r'Find the quadrant and the reference angle of $\dfrac{8\pi}9$.', r'Quadrant II; $\frac\pi9$', 1-Q(8,9)==Q(1,9) and Q(1,2)<Q(8,9)<1)
P(r'A sector has radius 10 cm and central angle $72\degree$. Find the arc length and the area.', r'$4\pi\approx12.57$ cm; $20\pi\approx62.83$ cm$^2$', 10*D_(72)==4*sp.pi and 50*D_(72)==20*sp.pi)
P(r'An arc is 18 in.\ long on a circle of radius 4 in. Find the angle in radians.', r'4.5 radians', Q(18,4)==Q(9,2))
M(r'A circle has radius 6 cm. The central angle is $30\degree$. Yuki wrote $s=6\cdot30=180$ cm. What went wrong? Write the correct answer.', r'The angle must be in radians: $30\degree=\frac\pi6$. $s=6\cdot\frac\pi6=\pi\approx3.14$ cm', 6*D_(30)==sp.pi)
W(r'Eratosthenes measured Earth more than 2,200 years ago. Two cities are 5,000 stadia apart. The angle between them at the center of Earth is $7.2\degree$. Find the distance around Earth in stadia.', r'$360\div7.2=50$; $50\cdot5{,}000=250{,}000$ stadia', Q(3600,72)*5000==250000)
W(r'A blade of a wind turbine is 40 m long. It turns 15 times per minute. Find the speed of its tip in meters per second.', r'$\omega=\frac\pi2$ radians per second; $20\pi\approx62.8$ m/s', near(40*15*2*pi/60,20*pi) and near(20*pi,62.8,.05))
X(r'Change $\frac{4\pi}5$ to degrees.', r'$144\degree$', D_(144)==4*sp.pi/5)
X(r'Find the reference angle of $165\degree$.', r'$15\degree$', 180-165==15)
X(r'Find the arc length: $r=9$ cm, $\theta=80\degree$.', r'$4\pi\approx12.57$ cm', 9*D_(80)==4*sp.pi)

T('03-020')
R(r'On the unit circle, the point is $(\cos\theta,\sin\theta)$. Find the quadrant. Find the reference angle. Use the table for the value. Use the quadrant for the sign. $\sin^2\theta+\cos^2\theta=1$.')
F(r'Find $\sin\dfrac{11\pi}6$ and $\cos\dfrac{11\pi}6$.', [
 (r'\text{Quadrant } \blk', r'$\frac{11\pi}6=330\degree$'),
 (r'2\pi-\dfrac{11\pi}6=\dfrac{\pi}{\blk}', r'Reference angle.'),
 (r'\sin\dfrac{11\pi}6=\blk', r'Sine is $-$ in this quadrant.'),
 (r'\cos\dfrac{11\pi}6=\blk', r'Cosine is $+$ in this quadrant.')], ['IV','6',r'$-\frac12$',r'$\frac{\sqrt3}2$'])
uc=r'\begin{tikzpicture}[scale=1.35,font=\small]\draw[->,>=Stealth] (-1.3,0)--(1.4,0) node[right]{$x$};\draw[->,>=Stealth] (0,-1.3)--(0,1.4) node[above]{$y$};\draw[thick] (0,0) circle(1);\draw[thick] (0,0)--(240:1);\fill (240:1) circle(1.4pt) node[below left]{$P$};\draw[->,>=Stealth] (.3,0) arc(0:240:.3);\node at (50:.62) {$240\degree$};\node[below right=-1pt,font=\scriptsize] at (1,0) {1};\end{tikzpicture}'
P(r'Find $\sin2\pi$ and $\cos2\pi$.', r'0; 1', (sp.sin(2*sp.pi),sp.cos(2*sp.pi))==(0,1))
P(r'Find $\sin\dfrac\pi3$ and $\cos\dfrac\pi3$.', r'$\frac{\sqrt3}2$; $\frac12$', (sp.sin(sp.pi/3),sp.cos(sp.pi/3))==(R2(3)/2,Qx(1,2)))
P(fig(r'Find the coordinates of $P$ on the unit circle.',uc), r'$\left(-\frac12,-\frac{\sqrt3}2\right)$', (sp.cos(D_(240)),sp.sin(D_(240)))==(-Qx(1,2),-R2(3)/2))
P(r'Find $\sin330\degree$ and $\cos150\degree$.', r'$-\frac12$; $-\frac{\sqrt3}2$', (sp.sin(D_(330)),sp.cos(D_(150)))==(-Qx(1,2),-R2(3)/2))
P(r'Find $\cos\dfrac{5\pi}3$.', r'$\frac12$', sp.cos(5*sp.pi/3)==Qx(1,2))
P(r'Find $\sin\left(-\dfrac{3\pi}4\right)$.', r'$-\frac{\sqrt2}2$', sp.sin(-3*sp.pi/4)==-R2(2)/2)
P(r'Find $\cos\dfrac{11\pi}4$.', r'$-\frac{\sqrt2}2$', sp.cos(11*sp.pi/4)==-R2(2)/2)
P(r'$\sin\theta=-\frac{12}{13}$ and $\theta$ is in Quadrant IV. Find $\cos\theta$.', r'$\frac5{13}$', Q(12,13)**2+Q(5,13)**2==1)
P(r'$\cos\theta=-\frac23$ and $\theta$ is in Quadrant II. Find $\sin\theta$.', r'$\frac{\sqrt5}3$', Q(4,9)+Q(5,9)==1)
P(r'Solve $\sin\theta=\frac{\sqrt2}2$ for $0\leq\theta<2\pi$.', r'$\frac\pi4,\ \frac{3\pi}4$', set(sp.solveset(sp.sin(x)-R2(2)/2,x,Ro(0,2*sp.pi)))=={sp.pi/4,3*sp.pi/4})
M(r'$\sin\theta=\frac5{13}$ and $\theta$ is in Quadrant II. Tunde wrote $\cos\theta=\frac{12}{13}$. What went wrong? Write the correct answer.', r'Cosine is negative in Quadrant II. $\cos\theta=-\frac{12}{13}$', Q(5,13)**2+Q(12,13)**2==1)
W(r'A Ferris wheel has radius 60 ft. Its center is 65 ft above the ground. The height of a seat is $h=65+60\sin\theta$. Find $h$ at $\theta=30\degree$ and at $\theta=270\degree$.', r'95 ft; 5 ft', (65+60*sp.sin(D_(30)),65+60*sp.sin(D_(270)))==(95,5))
W(r'A robot arm is 10 cm long. Its joint is at $(0,0)$. The arm turns to $120\degree$. Find the exact coordinates of its end: $(10\cos\theta,10\sin\theta)$.', r'$(-5,\ 5\sqrt3)$', (10*sp.cos(D_(120)),10*sp.sin(D_(120)))==(-5,5*R2(3)))
X(r'Find $\cos\frac{7\pi}6$.', r'$-\frac{\sqrt3}2$', sp.cos(7*sp.pi/6)==-R2(3)/2)
X(r'Find $\sin300\degree$.', r'$-\frac{\sqrt3}2$', sp.sin(D_(300))==-R2(3)/2)
X(r'$\sin\theta=\frac{15}{17}$, Quadrant II. Find $\cos\theta$.', r'$-\frac8{17}$', 15**2+8**2==17**2)

T('03-021',split=3)
R(r'$\tan\theta=\frac{\sin\theta}{\cos\theta}$, \; $\cot\theta=\frac{\cos\theta}{\sin\theta}$, \; $\sec\theta=\frac1{\cos\theta}$, \; $\csc\theta=\frac1{\sin\theta}$. Find sine and cosine first. Then divide. If the bottom is 0, the value is undefined.')
F(r'$\cos\theta=-\frac{24}{25}$ and $\theta$ is in Quadrant II. Find $\sin\theta$, $\tan\theta$ and $\sec\theta$.', [
 (r'\sin^2\theta=1-\dfrac{576}{625}=\dfrac{\blk}{625}', r'$\sin^2\theta+\cos^2\theta=1$'),
 (r'\sin\theta=\dfrac{\blk}{25}', r'Sine is $+$ in Quadrant II.'),
 (r'\tan\theta=\dfrac7{25}\div\left(-\dfrac{24}{25}\right)=\blk', r'Sine divided by cosine.'),
 (r'\sec\theta=\blk', r'Flip the cosine.')], ['49','7',r'$-\frac7{24}$',r'$-\frac{25}{24}$'])
P(r'Find $\csc\dfrac\pi3$.', r'$\frac{2\sqrt3}3$', same(sp.csc(sp.pi/3),2*R2(3)/3))
P(r'Find $\sec\pi$.', r'$-1$', sp.sec(sp.pi)==-1)
P(r'Find $\tan\dfrac{3\pi}2$.', r'undefined', sp.cos(3*sp.pi/2)==0)
P(r'Find $\tan\dfrac{5\pi}4$.', r'1', sp.tan(5*sp.pi/4)==1)
P(r'Find $\sec\dfrac{2\pi}3$.', r'$-2$', sp.sec(2*sp.pi/3)==-2)
P(r'Find $\cot\left(-\dfrac\pi6\right)$.', r'$-\sqrt3$', sp.cot(-sp.pi/6)==-R2(3))
P(r'$\sin\theta=-\frac5{13}$ and $\theta$ is in Quadrant III. Find the other five functions.', r'$\cos\theta=-\frac{12}{13}$, $\tan\theta=\frac5{12}$, $\cot\theta=\frac{12}5$, $\sec\theta=-\frac{13}{12}$, $\csc\theta=-\frac{13}5$', Q(5,13)**2+Q(12,13)**2==1 and Q(-5,13)/Q(-12,13)==Q(5,12))
P(r'$\tan\theta=-\frac43$ and $\theta$ is in Quadrant II. Find $\sin\theta$ and $\cos\theta$.', r'$\frac45$, $-\frac35$', Q(4,5)/Q(-3,5)==Q(-4,3) and Q(16,25)+Q(9,25)==1)
P(r'Simplify $\tan\theta\cos\theta\csc\theta$.', r'1', same(sp.tan(x)*sp.cos(x)*sp.csc(x),1))
P(r'Verify $(1-\cos^2\theta)(1+\cot^2\theta)=1$.', r'$\sin^2\theta\cdot\csc^2\theta=\sin^2\theta\cdot\frac1{\sin^2\theta}=1$', same((1-sp.cos(x)**2)*(1+sp.cot(x)**2),1))
M(r'Pablo wrote: \; $\sec\dfrac\pi6=\dfrac1{\sin\frac\pi6}=2$. What went wrong? Write the correct answer.', r'Secant flips cosine, not sine. $1\div\frac{\sqrt3}2=\frac{2\sqrt3}3$', same(sp.sec(sp.pi/6),2*R2(3)/3) and sp.csc(sp.pi/6)==2)
W(r'The sun is at angle $\theta$ above the ground. The shadow of a 6-ft post is $6\cot\theta$ feet long. Find the shadow at $45\degree$ and at $30\degree$.', r'6 ft; $6\sqrt3\approx10.4$ ft', (6*sp.cot(D_(45)),6*sp.cot(D_(30)))==(6,6*R2(3)) and near(6*sqrt(3),10.4,.05))
W(r'A wire goes from the ground to a point 12 ft up a pole. The wire makes an angle $\theta$ with the ground. Its length is $12\csc\theta$ feet. Find the exact length when $\theta=60\degree$.', r'$8\sqrt3\approx13.9$ ft', same(12*sp.csc(D_(60)),8*R2(3)) and near(8*sqrt(3),13.9,.05))
X(r'Find $\tan330\degree$.', r'$-\frac{\sqrt3}3$', sp.tan(D_(330))==-R2(3)/3)
X(r'Find $\csc\frac{5\pi}6$.', r'2', sp.csc(5*sp.pi/6)==2)
X(r'Simplify $\sec\theta\sin\theta$.', r'$\tan\theta$', same(sp.sec(x)*sp.sin(x),sp.tan(x)))

T('03-022')
R(r'\textbf{SOH-CAH-TOA:} $\sin\theta=\frac{\text{opposite}}{\text{hypotenuse}}$, \; $\cos\theta=\frac{\text{adjacent}}{\text{hypotenuse}}$, \; $\tan\theta=\frac{\text{opposite}}{\text{adjacent}}$. Pick the ratio with the side you know and the side you want.')
F(r'You stand 30 m from a tower. The angle of elevation to the top is $52\degree$. How tall is the tower?', [
 (r'\blk\ 52\degree=\dfrac{h}{\blk}', r'Want opposite. Know adjacent. Which ratio?'),
 (r'h=\blk\tan52\degree', r'Multiply by 30.'),
 (r'h\approx\blk\text{ m}', r'Use a calculator. Round to one decimal place.')], [r'$\tan$','30','30','38.4'])
assert near(30*dg(tan,52),38.4,.05)
P(fig(r'Find $\sin\theta$, $\cos\theta$ and $\tan\theta$.',rt(18.925,'35','12','37',r'$\theta$')), r'$\frac{12}{37}$, $\frac{35}{37}$, $\frac{12}{35}$', 12**2+35**2==37**2 and near(dg(tan,18.925),12/35,1e-4))
P(r'Opposite 7, hypotenuse 25. Find $\cos\theta$ and $\tan\theta$.', r'$\frac{24}{25}$, $\frac7{24}$', 7**2+24**2==25**2)
P(r'$\sin\theta=\frac23$ and $\theta$ is acute. Find $\cos\theta$ and $\tan\theta$.', r'$\frac{\sqrt5}3$, $\frac{2\sqrt5}5$', near(cos(asin(2/3)),sqrt(5)/3) and near(tan(asin(2/3)),2*sqrt(5)/5))
P(fig(r'Find $x$ and $y$ exactly.',rt(30,'$y$','$x$','20',r'$30\degree$')), r'$x=10$, $y=10\sqrt3$', (20*sp.sin(D_(30)),20*sp.cos(D_(30)))==(10,10*R2(3)))
P(fig(r'Find $x$ exactly.',rt(60,'7','$x$','',r'$60\degree$')), r'$7\sqrt3$', 7*sp.tan(D_(60))==7*R2(3))
P(fig(r'Find $x$ to two decimal places.',rt(35,'','$x$','15',r'$35\degree$')), r'8.60', near(15*dg(sin,35),8.60,.005))
P(fig(r'Find $x$ to two decimal places.',rt(50,'$x$','9','',r'$50\degree$')), r'7.55', near(9/dg(tan,50),7.55,.005))
P(r'An 18-ft ladder makes a $68\degree$ angle with the ground. How high does it reach?', r'about 16.69 ft', near(18*dg(sin,68),16.69,.005))
P(r'From a cliff 60 m high, the angle of depression to a boat is $15\degree$. How far is the boat from the base?', r'about 224 m', near(60/dg(tan,15),224,.5))
P(r'The angle of elevation to a tower top is $30\degree$. After you walk 50 m closer, it is $60\degree$. How tall is the tower?', r'$25\sqrt3\approx43.3$ m', same(50/(1/sp.tan(D_(30))-1/sp.tan(D_(60))),25*R2(3)) and near(25*sqrt(3),43.3,.05))
M(r'One angle is $40\degree$. The adjacent side is 10. Zara wrote: hypotenuse $=10\cos40\degree\approx7.66$. What went wrong? Write the correct answer.', r'$\cos40\degree=\frac{10}c$, so divide: $c=\frac{10}{\cos40\degree}\approx13.05$. The hypotenuse must be the longest side.', near(10/dg(cos,40),13.05,.005) and near(10*dg(cos,40),7.66,.005))
W(r'A wheelchair ramp makes a $4.8\degree$ angle with the ground. It rises 2.5 ft. How long is the ramp? Round to one decimal place.', r'about 29.9 ft', near(2.5/dg(sin,4.8),29.9,.05))
W(r'An airplane is 10,000 ft high. It goes down at an angle of $3\degree$. How far from the runway, along the ground, must it start? Write the answer in miles (1 mile = 5,280 ft).', r'about 190,800 ft, or 36.1 miles', near(10000/dg(tan,3)/5280,36.1,.05) and near(10000/dg(tan,3),190800,50))
X(r'Opposite 9, adjacent 40. Find the hypotenuse and $\sin\theta$.', r'41; $\frac9{41}$', 81+1600==41**2)
X(r'Hypotenuse 18, angle $60\degree$. Find the opposite side exactly.', r'$9\sqrt3$', 18*sp.sin(D_(60))==9*R2(3))
X(r'Adjacent 25 m, angle $33\degree$. Find the opposite side to one decimal place.', r'16.2 m', near(25*dg(tan,33),16.2,.05))
