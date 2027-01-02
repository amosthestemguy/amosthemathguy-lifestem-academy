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
sd=lambda d: sin(radians(d))
cd=lambda d: cos(radians(d))
def tri(a,b,C,la='',lb='',lc='',aA='',aB='',aC='',w=3.4,hm=2.5):
    "triangle to scale from two sides and the angle between; C at the left, B at the right; side labels and angle labels"
    B_=(a,0.0); A_=(b*cd(C),b*sd(C)); x0=min(0,A_[0]); s=min(w/(max(a,A_[0])-x0),hm/A_[1])
    P3=[((p[0]-x0)*s,p[1]*s) for p in (A_,B_,(0,0))]; g=(sum(p[0] for p in P3)/3,sum(p[1] for p in P3)/3)
    o=r'\begin{tikzpicture}[font=\small]\draw[thick] '+'--'.join('(%.3f,%.3f)'%p for p in P3)+'--cycle;'
    for (i,j,t) in ((1,2,la),(0,2,lb),(0,1,lc)):
        m=((P3[i][0]+P3[j][0])/2,(P3[i][1]+P3[j][1])/2); n=(P3[j][1]-P3[i][1],P3[i][0]-P3[j][0]); L=hypot(*n); n=(n[0]/L,n[1]/L)
        if n[0]*(m[0]-g[0])+n[1]*(m[1]-g[1])<0: n=(-n[0],-n[1])
        if t: o+=r'\node at (%.3f,%.3f) {%s};'%(m[0]+n[0]*(.2+.05*len(t)*abs(n[0])),m[1]+n[1]*.24,t)
    for p,nm,t in zip(P3,'ABC',(aA,aB,aC)):
        d=(p[0]-g[0],p[1]-g[1]); L=hypot(*d); o+=r'\node at (%.3f,%.3f) {$%s$};'%(p[0]+d[0]/L*.26,p[1]+d[1]/L*.24,nm)
        if t: o+=r'\node[font=\scriptsize] at (%.3f,%.3f) {%s};'%(p[0]-d[0]/L*.62,p[1]-d[1]/L*(.72 if nm=='A' else .5),t)
    return o+r'\end{tikzpicture}'
def pg(R_,body='',cm=1.65):
    "polar grid with rings 1..R_ and rays every 30 degrees"
    u=cm/R_; o=r'\begin{tikzpicture}[x=%.4fcm,y=%.4fcm,font=\scriptsize]'%(u,u)
    o+=''.join(r'\draw[gray!70,line width=.3pt] (0,0) circle[radius=%d];'%k for k in range(1,R_+1))+r'\foreach \t in {0,30,...,330} \draw[gray!70,line width=.3pt] (0,0)--(\t:%d);'%R_
    o+=r'\draw[->] (0,0)--(%.3f,0);'%(R_+.35/u)+''.join(r'\node[below,inner sep=1pt,fill=white] at (%d,-.04cm) {%d};'%(k,k) for k in range(1,R_+1) if R_<6 or k%2==0)
    return o+body+r'\end{tikzpicture}'
from math import hypot
pol=lambda r,t:(r*cos(float(t)*pi),r*sin(float(t)*pi))
def eqp(u,v): return near(u[0],v[0],1e-9) and near(u[1],v[1],1e-9)
cis=lambda r,d: complex(r*cd(d),r*sd(d))
def ceq(u,v): return abs(u-v)<1e-8
def curve(fx,fy,rel,ts=(-2.3,-1.1,-.4,.3,.9,1.7,2.6)): return all(near(rel(fx(v),fy(v)),0,1e-8) for v in ts)
def gg(x0,x1,y0,y1,body,c=.4):
    "unit grid with axes, every 2 units numbered, with a drawing on it"
    o=r'\begin{tikzpicture}[x=%scm,y=%scm,font=\tiny]\draw[gray!60,line width=.3pt] (%d,%d) grid[step=1] (%d,%d);'%(c,c,x0,y0,x1,y1)
    o+=r'\draw[<->,>=Stealth] (%.1f,0)--(%.1f,0) node[right,font=\small] {$x$};\draw[<->,>=Stealth] (0,%.1f)--(0,%.1f) node[above,font=\small] {$y$};'%(x0-.4,x1+.5,y0-.4,y1+.5)
    o+=''.join(r'\node[below,inner sep=1.5pt,fill=white] at (%d,-.12) {$%d$};'%(k,k) for k in range(x0+x0%2,x1+1,2) if k)+''.join(r'\node[left,inner sep=1.5pt,fill=white] at (-.12,%d) {$%d$};'%(k,k) for k in range(y0+y0%2,y1+1,2) if k)
    return o+body+r'\end{tikzpicture}'

T('06-031',split=3)
R(r'\textbf{Law of Sines:} $\frac a{\sin A}=\frac b{\sin B}=\frac c{\sin C}$ and $A+B+C=180\degree$. Find one full pair first. In SSA, test both $B_1$ and $180\degree-B_1$. \; $\text{Area}=\frac12ab\sin C$. Round lengths to hundredths and angles to tenths.')
F(r'In $\triangle ABC$, $A=38\degree$, $B=77\degree$, $a=9$. Solve the triangle.', [
 (r'C=180\degree-38\degree-77\degree=\blk\degree', r'The angles add to $180\degree$.'),
 (r'b=\dfrac{9\sin\blk\degree}{\sin38\degree}\approx\blk', r'The full pair is 9 and $38\degree$.'),
 (r'c=\dfrac{9\sin65\degree}{\sin\blk\degree}\approx\blk', r'Same pair, now with $C$.')], ['65','77','14.24','38','13.25'])
assert near(9*sd(77)/sd(38),14.24,.005) and near(9*sd(65)/sd(38),13.25,.005)
P(r'$A=35\degree$, $B=85\degree$. Find $C$.', r'$60\degree$', 180-35-85==60)
P(r'$a=6$, $A=45\degree$, $B=60\degree$. Find $b$ exactly.', r'$3\sqrt6$', near(6*sd(60)/sd(45),3*sqrt(6)))
P(r'$a=15$, $A=42\degree$, $B=66\degree$. Find $b$.', r'20.48', near(15*sd(66)/sd(42),20.48,.005))
P(fig(r'Solve the triangle.',tri(20,20*sd(65)/sd(55),60,la='20',lb='$b$',lc='$c$',aA=r'$55\degree$',aB=r'$65\degree$'),.34), r'$C=60\degree$, $b\approx22.13$, $c\approx21.14$', near(20*sd(65)/sd(55),22.13,.005) and near(20*sd(60)/sd(55),21.14,.005))
P(r'$A=35\degree$, $B=80\degree$, $c=16$. Solve the triangle.', r'$C=65\degree$, $a\approx10.13$, $b\approx17.39$', near(16*sd(35)/sd(65),10.13,.005) and near(16*sd(80)/sd(65),17.39,.005))
P(r'$B=105\degree$, $C=40\degree$, $b=25$. Solve the triangle.', r'$A=35\degree$, $a\approx14.85$, $c\approx16.64$', near(25*sd(35)/sd(105),14.85,.005) and near(25*sd(40)/sd(105),16.64,.005))
P(r'$a=10$, $b=13$, $A=45\degree$. How many triangles? Find $B$ in each.', r'two; $B\approx66.8\degree$ or $113.2\degree$', near(asin(13*sd(45)/10)*180/pi,66.8,.05) and 45+113.2<180)
P(r'$a=5$, $b=11$, $A=50\degree$. How many triangles?', r'none; $\sin B\approx1.685$ is more than 1', near(11*sd(50)/5,1.685,.0005))
P(r'$a=14$, $b=9$, $A=55\degree$. How many triangles? Find $B$.', r'one; $B\approx31.8\degree$', near(asin(9*sd(55)/14)*180/pi,31.8,.05) and 55+148.2>180)
P(r'$a=12$, $b=15$, $C=65\degree$. Find the area.', r'81.57 square units', near(90*sd(65),81.57,.005))
M(r'$A=50\degree$, $B=60\degree$, $a=9$. Igor wrote $b=\dfrac{9\sin50\degree}{\sin60\degree}\approx7.96$. What went wrong? Write the correct answer.', r'Side $a$ goes with angle $A$. $b=\frac{9\sin60\degree}{\sin50\degree}\approx10.17$. The longer side is across from the larger angle.', near(9*sd(50)/sd(60),7.96,.005) and near(9*sd(60)/sd(50),10.17,.005))
W(r'Two fire towers $A$ and $B$ are 80 km apart. Both see smoke at $C$. $A=62\degree$ and $B=71\degree$. How far is the smoke from tower $A$, to one decimal place?', r'$C=47\degree$; $b\approx103.4$ km', near(80*sd(71)/sd(47),103.4,.05) and 180-62-71==47)
W(r'A garden is a triangle. Two sides are 22 ft and 30 ft. They meet at $75\degree$. Find the area to the nearest square foot.', r'319 ft$^2$', near(330*sd(75),319,.5))
X(r'$A=25\degree$ and $B=95\degree$ in a triangle. Find $C$.', r'$60\degree$', 180-120==60)
X(r'$a=10$, $b=14$, $C=30\degree$. Find the area of the triangle.', r'35 square units', near(70*sd(30),35))
X(r'$a=7$, $A=30\degree$, $B=90\degree$. Find $b$.', r'14', near(7*sd(90)/sd(30),14))

T('06-032',split=3)
R(r'\textbf{SAS:} $c^2=a^2+b^2-2ab\cos C$. \; \textbf{SSS:} $\cos C=\frac{a^2+b^2-c^2}{2ab}$. \; The largest angle is across from the longest side. \; \textbf{Heron:} $s=\frac{a+b+c}2$, $\text{Area}=\sqrt{s(s-a)(s-b)(s-c)}$.')
F(r'A triangle has sides 5, 6 and 9. Find its largest angle to the nearest tenth of a degree.', [
 (r'\cos C=\dfrac{5^2+6^2-\blk^2}{2(5)(6)}', r'The largest angle is across from the longest side.'),
 (r'\cos C=\dfrac{\blk}{60}=\blk', r'Negative: the angle is obtuse.'),
 (r'C\approx\blk\degree', r'Use $\cos^{-1}$.')], ['9','$-20$',r'$-\frac13$','109.5'])
assert near(acos(-1/3)*180/pi,109.5,.05) and 25+36-81==-20
lc=lambda a,b,C: sqrt(a*a+b*b-2*a*b*cd(C))
an=lambda a,b,c: acos((a*a+b*b-c*c)/(2*a*b))*180/pi
P(r'$a=3$, $b=8$, $C=60\degree$. Find $c$.', r'7', near(lc(3,8,60),7))
P(r'$a=9$, $b=14$, $C=65\degree$. Find $c$ to two decimal places.', r'13.06', near(lc(9,14,65),13.06,.005))
P(r'$b=5$, $c=10$, $A=130\degree$. Find $a$ to two decimal places.', r'13.76', near(lc(5,10,130),13.76,.005))
P(fig(r'Solve the triangle. Round to tenths.',tri(8,13,70,la='8',lb='13',lc='$c$',aC=r'$70\degree$'),.42), r'$c\approx12.7$, $A\approx36.2\degree$, $B\approx73.8\degree$', near(lc(8,13,70),12.7,.05) and near(an(13,lc(8,13,70),8),36.2,.05) and near(an(8,lc(8,13,70),13),73.8,.05))
P(r'Sides 5, 7, 8. Find the angle across from 7.', r'$60\degree$', near(an(5,8,7),60))
P(r'Sides 6, 10, 14. Find the largest angle.', r'$120\degree$', near(an(6,10,14),120))
P(r'Sides 8, 9, 11. Find the smallest angle to the nearest tenth of a degree.', r'$45.8\degree$', near(an(9,11,8),45.8,.05))
P(r'Can a triangle have sides 4, 5 and 10? Say why.', r'no; $4+5<10$', 4+5<10)
hr=lambda a,b,c: Q(a+b+c,2)*(Q(a+b+c,2)-a)*(Q(a+b+c,2)-b)*(Q(a+b+c,2)-c)
P(r'Find the area: sides 7, 15, 20.', r'42 square units', hr(7,15,20)==42**2)
P(r'Find the exact area: sides 4, 7, 9.', r'$6\sqrt5$ square units', hr(4,7,9)==180)
M(r'$a=7$, $b=9$, $C=120\degree$. Priya wrote $c^2=49+81-63=67$. What went wrong? Write the correct answer.', r'$\cos120\degree=-\frac12$, so the last part adds: $c^2=49+81+63=193$, $c\approx13.89$', near(lc(7,9,120)**2,193) and near(sqrt(193),13.89,.005))
W(r'Two boats leave a dock. The angle between their paths is $75\degree$. One goes 18 km. The other goes 25 km. How far apart are they, to one decimal place?', r'26.8 km', near(lc(18,25,75),26.8,.05))
W(r'A piece of land has sides 30 m, 50 m and 60 m. Find its area to the nearest square meter. Grass seed covers 25 m$^2$ per bag. How many bags are needed?', r'748 m$^2$; 30 bags', near(sqrt(hr(30,50,60)),748,.5) and near(748.33/25,29.93,.01))
X(r'$a=4$, $b=5$, $C=60\degree$. Find $c$ exactly.', r'$\sqrt{21}$', near(lc(4,5,60)**2,21))
X(r'Find the area of a triangle with sides 5, 5 and 8.', r'12 square units', hr(5,5,8)==144)
X(r'A triangle has sides 3, 7 and 8. Find the angle across from 7.', r'$60\degree$', near(an(3,8,7),60))

T('06-033',split=3)
R(r'\textbf{To rectangular:} $x=r\cos\theta$, $y=r\sin\theta$. \; \textbf{To polar:} $r=\sqrt{x^2+y^2}$, $\tan\theta=\frac yx$. Choose $\theta$ in the quadrant of the point. \; $(r,\theta)=(r,\theta+2\pi)=(-r,\theta+\pi)$.')
F(r'Convert $(-4,-4)$ to polar with $r>0$ and $0\le\theta<2\pi$.', [
 (r'r=\sqrt{16+16}=\blk', r'$\sqrt{32}=\sqrt{16\cdot2}$'),
 (r'\tan\theta=\dfrac{-4}{-4}=\blk', r'Reference angle $\frac\pi4$.'),
 (r'\theta=\pi+\dfrac\pi4=\blk', r'The point is in Quadrant III.'),
 (r'\left(\blk,\ \blk\right)', r'Write $(r,\theta)$.')], [r'$4\sqrt2$','1',r'$\frac{5\pi}4$',r'$4\sqrt2$',r'$\frac{5\pi}4$'])
assert eqp(pol(4*sqrt(2),Q(5,4)),(-4,-4))
P(r'Plot $A\left(4,\frac\pi6\right)$ and $B\left(-3,\frac\pi3\right)$.'+cen(pg(4)), r'$A$: turn $30\degree$, go out 4. $B$: face $60\degree$, go backward 3. It is at $\left(3,\frac{4\pi}3\right)$.', eqp(pol(-3,Q(1,3)),pol(3,Q(4,3))))
P(r'Give the name with $r>0$ and $0\le\theta<2\pi$: \; $\left(-4,\dfrac{\pi}{3}\right)$', r'$\left(4,\frac{4\pi}3\right)$', eqp(pol(-4,Q(1,3)),pol(4,Q(4,3))))
P(r'Give two other names for $\left(5,\dfrac\pi2\right)$: one with $r>0$ and one with $r<0$.', r'$\left(5,\frac{5\pi}2\right)$, $\left(-5,\frac{3\pi}2\right)$ (others are possible)', eqp(pol(5,Q(1,2)),pol(5,Q(5,2))) and eqp(pol(5,Q(1,2)),pol(-5,Q(3,2))))
P(r'Convert to rectangular: \; $\left(8,\dfrac\pi6\right)$', r'$(4\sqrt3,4)$', eqp(pol(8,Q(1,6)),(4*sqrt(3),4)))
P(r'Convert to rectangular: \; $\left(-6,\dfrac\pi4\right)$', r'$(-3\sqrt2,-3\sqrt2)$', eqp(pol(-6,Q(1,4)),(-3*sqrt(2),-3*sqrt(2))))
P(r'Convert to polar, $r>0$, $0\le\theta<2\pi$: \; $(2,2\sqrt3)$', r'$\left(4,\frac\pi3\right)$', eqp(pol(4,Q(1,3)),(2,2*sqrt(3))))
P(r'Convert to polar, $r>0$, $0\le\theta<2\pi$: \; $(-5,0)$', r'$(5,\pi)$', eqp(pol(5,1),(-5,0)))
P(r'Convert to polar, $r>0$, $0\le\theta<2\pi$: \; $(3\sqrt3,-3)$', r'$\left(6,\frac{11\pi}6\right)$', eqp(pol(6,Q(11,6)),(3*sqrt(3),-3)))
P(r'Write in polar form: \; $x^2+y^2=10x$', r'$r=10\cos\theta$', all(near((10*cos(v))**2,10*(10*cos(v)*cos(v))) for v in (.2,1,2.5)))
P(r'Write in polar form: \; $x+2y=6$', r'$r=\frac6{\cos\theta+2\sin\theta}$', all(near((q:=6/(cos(v)+2*sin(v)))*cos(v)+2*q*sin(v),6) for v in (.2,1,2)))
M(r'For $(-1,\sqrt3)$ Anya wrote $\tan\theta=-\sqrt3$, so $\theta=\frac{5\pi}3$. What went wrong? Write the correct polar point.', r'The point is in Quadrant II, not IV. $\theta=\pi-\frac\pi3=\frac{2\pi}3$: $\left(2,\frac{2\pi}3\right)$', eqp(pol(2,Q(2,3)),(-1,sqrt(3))))
W(r'A radar at $(0,0)$ sees an airplane at distance 20 km and angle $120\degree$. Find how far west and how far north of the radar it is. East is $0\degree$.', r'10 km west; $10\sqrt3\approx17.3$ km north', near(20*cd(120),-10) and near(20*sd(120),17.3,.05))
W(r'A robot at $(0,0)$ faces the point $(1,0)$. It must go to $(6,8)$. Units are meters. Through what angle does it turn, to one decimal place? How far does it go?', r'$53.1\degree$; 10 m', near(atan(8/6)*180/pi,53.1,.05) and hypot(6,8)==10)
X(r'Convert $\left(10,\frac{3\pi}2\right)$ to rectangular coordinates.', r'$(0,-10)$', eqp(pol(10,Q(3,2)),(0,-10)))
X(r'Convert $(0,7)$ to polar with $r>0$ and $0\le\theta<2\pi$.', r'$\left(7,\frac\pi2\right)$', eqp(pol(7,Q(1,2)),(0,7)))
X(r'Write $x^2+y^2=49$ in polar form.', r'$r=7$', 7**2==49)

T('06-034',split=3)
R(r'$r=a\cos\theta$, $r=a\sin\theta$: circle. \; $r=a\pm b\cos\theta$, $r=a\pm b\sin\theta$: lima\c con ($a<b$ inner loop, $a=b$ cardioid, $a>b$ no loop). \; $r=a\cos n\theta$, $r=a\sin n\theta$: rose, $n$ petals if $n$ is odd, $2n$ if $n$ is even.')
F(r'Convert $r=-8\sin\theta$ to rectangular form. Identify the graph.', [
 (r'r^2=-8\,\blk\sin\theta', r'Multiply by $r$.'),
 (r'x^2+y^2=-8\,\blk', r'Substitute.'),
 (r'x^2+(y+\blk)^2=\blk', r'Complete the square.'),
 (r'\text{Circle, center }(0,\blk),\text{ radius }\blk', r'Read the center and the radius.')], ['$r$','$y$','4','16','$-4$','4'])
P(r'Identify the graph: \; $r=7$', r'circle, center at the pole, radius 7', hypot(*pol(7,Q(1,5)))-7<1e-9)
P(r'Identify the graph: \; $\theta=\dfrac{3\pi}4$', r'line through the pole, $y=-x$', near(tan(3*pi/4),-1))
P(r'Write in rectangular form: \; $r=10\sin\theta$', r'$x^2+(y-5)^2=25$', curve(lambda v:10*sin(v)*cos(v),lambda v:10*sin(v)**2,lambda p,q:p*p+(q-5)**2-25))
P(r'Write in rectangular form: \; $r=-3\csc\theta$', r'$y=-3$', near(-3/sin(1.1)*sin(1.1),-3))
P(r'Name the shape of $r=2+5\sin\theta$. Name the shape of $r=6+3\cos\theta$. Find the largest and the smallest $r$ of the second one.', r'inner loop; no loop; 9 at $\theta=0$ and 3 at $\theta=\pi$', 2<5 and 6>3 and (6+3,6-3)==(9,3))
P(r'How many petals does each rose have? How long are they? \; $r=7\sin5\theta$, \; $r=2\cos8\theta$', r'5 petals, length 7; 16 petals, length 2', 5%2==1 and 2*8==16)
P(r'Graph $r=2+2\cos\theta$. Fill in the table first.\par\vspace{5pt}{\small\renewcommand{\arraystretch}{1.35}\begin{tabular}{|c|c|c|c|c|c|}\hline $\theta$&$0$&$\frac\pi3$&$\frac\pi2$&$\frac{2\pi}3$&$\pi$\\\hline $r$&\hspace{1.6em}&\hspace{1.6em}&\hspace{1.6em}&\hspace{1.6em}&\hspace{1.6em}\\\hline\end{tabular}}'+cen(pg(4,cm=1.5)), r'$r=4,\ 3,\ 2,\ 1,\ 0$; a cardioid, the same above and below the axis', [round(2+2*cos(v),9) for v in (0,pi/3,pi/2,2*pi/3,pi)]==[4,3,2,1,0])
ros=r'\draw[thick] plot[domain=0:180,samples=181,smooth] ({3*sin(3*\x)*cos(\x)},{3*sin(3*\x)*sin(\x)});'
P(r'Write an equation of the form $r=a\sin n\theta$ for this graph.'+cen(pg(3,ros,cm=1.6)), r'$r=3\sin3\theta$', near(3*sin(3*pi/6),3) and near(3*sin(3*5*pi/6),3) and near(3*sin(3*pi/2),-3))
P(r'$r=1-2\sin\theta$. Find every $\theta$ in $[0,2\pi)$ where $r=0$.', r'$\frac\pi6,\ \frac{5\pi}6$', rts(lambda v:1-2*sin(v),[Q(1,6),Q(5,6)]))
P(r'$r=3\theta$. Find $r$ at $\theta=\dfrac\pi2$ and at $\theta=2\pi$. What is the gap between turns?', r'$\frac{3\pi}2$; $6\pi$; gap $6\pi$', Q(3)*Q(1,2)==Q(3,2) and 3*2==6)
M(r'Tomas says $r=5\cos4\theta$ has 4 petals. What went wrong? Write the correct answer.', r'4 is even, so there are $2\cdot4=8$ petals. Each is 5 long.', 2*4==8)
W(r'A microphone picks up sound at strength $r=5+5\cos\theta$. The front is $\theta=0$. Find $r$ at the front, at the side ($\theta=\frac\pi2$) and at the back. Name the shape.', r'10, 5, 0; cardioid', [round(5+5*cos(v),9) for v in (0,pi/2,pi)]==[10,5,0])
W(r'A spring in a watch has the shape $r=0.5\theta$, with $r$ in millimeters. Find $r$ after 3 full turns, and the gap between turns, to one decimal place.', r'9.4 mm; 3.1 mm', near(.5*6*pi,9.4,.05) and near(.5*2*pi,3.1,.05))
X(r'How many petals does $r=4\cos6\theta$ have?', r'12', 2*6==12)
X(r'Write $r=12\cos\theta$ in rectangular form.', r'$(x-6)^2+y^2=36$', curve(lambda v:12*cos(v)**2,lambda v:12*sin(v)*cos(v),lambda p,q:(p-6)**2+q*q-36))
X(r'Name the shape of $r=3-3\sin\theta$. Find the largest $r$.', r'cardioid; 6', 3-3*sin(3*pi/2)==6)

T('06-035',split=3)
R(r'$z=a+bi=r(\cos\theta+i\sin\theta)=r\operatorname{cis}\theta$, with $r=\sqrt{a^2+b^2}$. \; Multiply: multiply the moduli, add the angles. Divide: divide, subtract. \; Power: $(r\operatorname{cis}\theta)^n=r^n\operatorname{cis}n\theta$. \; $n$th roots: first angle $\frac\theta n$, then add $\frac{360\degree}n$.')
F(r'Find $(-1+i)^6$.', [
 (r'-1+i=\blk\operatorname{cis}\blk\degree', r'Quadrant II.'),
 (r'(\sqrt2)^6\operatorname{cis}(6\cdot135\degree)=\blk\operatorname{cis}810\degree', r"De Moivre’s Theorem, $n=6$."),
 (r'810\degree-720\degree=\blk\degree', r'Take away two full turns.'),
 (r'8(0+i)=\blk', r'$\cos90\degree=0$, $\sin90\degree=1$')], [r'$\sqrt2$','135','8','90','$8i$'])
assert (-1+1j)**6==8j
P(r'Find $|5-12i|$.', r'13', abs(5-12j)==13)
P(r'Write in polar form: \; $2+2\sqrt3\,i$', r'$4\operatorname{cis}60\degree$', ceq(cis(4,60),2+2j*sqrt(3)))
P(r'Write in polar form: \; $-7i$', r'$7\operatorname{cis}270\degree$', ceq(cis(7,270),-7j))
P(r'Write in polar form: \; $-\sqrt3+i$', r'$2\operatorname{cis}150\degree$', ceq(cis(2,150),-sqrt(3)+1j))
P(r'Write as $a+bi$: \; $8\operatorname{cis}120\degree$', r'$-4+4\sqrt3\,i$', ceq(cis(8,120),-4+4j*sqrt(3)))
P(r'Find $(2\operatorname{cis}35\degree)(6\operatorname{cis}55\degree)$ as $a+bi$.', r'$12\operatorname{cis}90\degree=12i$', ceq(cis(2,35)*cis(6,55),12j))
P(r'Find $\dfrac{10\operatorname{cis}200\degree}{5\operatorname{cis}65\degree}$ as $a+bi$.', r'$2\operatorname{cis}135\degree=-\sqrt2+\sqrt2\,i$', ceq(cis(10,200)/cis(5,65),-sqrt(2)+1j*sqrt(2)))
P(r'Find $(1-i)^4$.', r'$-4$', (1-1j)**4==-4)
P(r'Find the two square roots of $8i$.', r'$2+2i$, $-2-2i$', (2+2j)**2==8j and (-2-2j)**2==8j)
P(r'Find the three cube roots of $-27$.', r'$-3$, $\frac32\pm\frac{3\sqrt3}2i$', all(ceq(v**3,-27) for v in (-3+0j,1.5+1.5j*sqrt(3),1.5-1.5j*sqrt(3))))
M(r'Diego wrote: \; $(2\operatorname{cis}50\degree)(3\operatorname{cis}20\degree)=6\operatorname{cis}1000\degree$. What went wrong? Write the correct answer.', r'Add the angles. Do not multiply them. $6\operatorname{cis}70\degree$', ceq(cis(2,50)*cis(3,20),cis(6,70)))
W(r'In a circuit, voltage equals current times impedance. The current is $3\operatorname{cis}20\degree$ amps. The impedance is $40\operatorname{cis}30\degree$ ohms. Find the voltage and its modulus.', r'$120\operatorname{cis}50\degree$ volts; 120 volts', ceq(cis(3,20)*cis(40,30),cis(120,50)))
W(r'A drawing program turns a point $90\degree$ when it multiplies by $\operatorname{cis}90\degree=i$. The point $(3,2)$ is $3+2i$. Where does it go?', r'$(-2,3)$', (3+2j)*1j==-2+3j)
X(r'Find $|8+6i|$.', r'10', abs(8+6j)==10)
X(r'Write $3-3i$ in polar form.', r'$3\sqrt2\operatorname{cis}315\degree$', ceq(cis(3*sqrt(2),315),3-3j))
X(r'Find $(2\operatorname{cis}20\degree)^3$ as $a+bi$.', r'$4+4\sqrt3\,i$', ceq(cis(2,20)**3,4+4j*sqrt(3)))

T('06-036',split=3)
R(r'The same $t$ goes into both equations. To eliminate $t$: solve one equation for $t$ and put it into the other. With sine and cosine, use $\cos^2t+\sin^2t=1$. Then check which values of $x$ are possible.')
F(r'Eliminate the parameter: \; $x=t-3$, $y=t^2+1$', [
 (r't=\blk', r'Solve the $x$ equation for $t$.'),
 (r'y=(\blk)^2+1', r'Put it into the $y$ equation.'),
 (r'\text{Parabola, vertex }(\blk,\ \blk)', r'Read the vertex.')], ['$x+3$','$x+3$','$-3$','1'])
P(r'$x=2t-5$, $y=4-t$. Find the point at $t=3$.', r'$(1,1)$', (2*3-5,4-3)==(1,1))
P(r'$x=3\cos t$, $y=5\sin t$. Find the point at $t=\dfrac{3\pi}2$.', r'$(0,-5)$', eqp((3*cos(1.5*pi),5*sin(1.5*pi)),(0,-5)))
P(r'$x=3t+1$, $y=5-3t$. Which $t$ gives the point $(10,-4)$?', r'$t=3$', (3*3+1,5-9)==(10,-4))
EL=r'Eliminate the parameter: \; '
P(EL+r'$x=t+2$, $y=4t$', r'$y=4x-8$', curve(lambda v:v+2,lambda v:4*v,lambda p,q:4*p-8-q))
P(EL+r'$x=5t$, $y=t^2$', r'$y=\frac{x^2}{25}$', curve(lambda v:5*v,lambda v:v*v,lambda p,q:p*p/25-q))
P(EL+r'$x=\sqrt t$, $y=3t-2$. Give the possible $x$.', r'$y=3x^2-2$, $x\ge0$', curve(lambda v:sqrt(v),lambda v:3*v-2,lambda p,q:3*p*p-2-q,(0,1,2,5)))
P(EL+r'$x=t^2$, $y=4-t^2$. Give the possible $x$.', r'$y=4-x$, $x\ge0$', curve(lambda v:v*v,lambda v:4-v*v,lambda p,q:4-p-q))
P(EL+r'$x=7\cos t$, $y=7\sin t$', r'$x^2+y^2=49$', curve(lambda v:7*cos(v),lambda v:7*sin(v),lambda p,q:p*p+q*q-49))
P(EL+r'$x=2\cos t$, $y=6\sin t$', r'$\frac{x^2}4+\frac{y^2}{36}=1$', curve(lambda v:2*cos(v),lambda v:6*sin(v),lambda p,q:p*p/4+q*q/36-1))
P(EL+r'$x=-3+4\cos t$, $y=1+4\sin t$', r'$(x+3)^2+(y-1)^2=16$', curve(lambda v:-3+4*cos(v),lambda v:1+4*sin(v),lambda p,q:(p+3)**2+(q-1)**2-16))
M(r'$x=t^2$, $y=2t^2$. Hana wrote: ``The path is the whole line $y=2x$.’’ What went wrong? Write the correct answer.', r'$t^2$ is never negative. $y=2x$ with $x\ge0$: a ray from $(0,0)$', curve(lambda v:v*v,lambda v:2*v*v,lambda p,q:2*p-q))
W(r'A ball is at $x=15t$, $y=30t-5t^2$ (meters) after $t$ seconds. When and where does it land? How high is it at $t=3$?', r'at $t=6$ s, 90 m away; 45 m high', 30*6-5*36==0 and 15*6==90 and 30*3-45==45)
W(r'An airplane is at $x=200t$, $y=3000-10t$ (meters) after $t$ seconds. Write $y$ from $x$. How many kilometers along the ground does it go before it lands?', r'$y=3000-\frac x{20}$; 60 km', 3000-Q(60000,20)==0 and Q(200,10)==20)
X(r'$x=t-1$, $y=6t$. Find the point at $t=-2$.', r'$(-3,-12)$', (-2-1,-12)==(-3,-12))
X(r'Eliminate the parameter: $x=4t$, $y=t^2$', r'$y=\frac{x^2}{16}$', curve(lambda v:4*v,lambda v:v*v,lambda p,q:p*p/16-q))
X(r'Eliminate the parameter: $x=8\cos t$, $y=8\sin t$', r'$x^2+y^2=64$', curve(lambda v:8*cos(v),lambda v:8*sin(v),lambda p,q:p*p+q*q-64))

T('06-037',split=2)
R(r'Make a table of $t$, $x$, $y$. Plot in order of $t$. Draw arrows. \; Segment: $x=x_1+(x_2-x_1)t$, $y=y_1+(y_2-y_1)t$, $0\le t\le1$. \; Circle: $x=h+r\cos t$, $y=k+r\sin t$ (counterclockwise).')
F(r'Write parametric equations for the segment from $(-2,5)$ to $(4,1)$. Find its middle.', [
 (r'4-(-2)=\blk,\quad 1-5=\blk', r'Change in $x$. Change in $y$.'),
 (r'x=-2+\blk\,t,\quad y=5-\blk\,t,\quad 0\le t\le1', r'Start at $(-2,5)$.'),
 (r't=\tfrac12:\ (\blk,\ \blk)', r'Halfway in $t$ is the midpoint.')], ['6','$-4$','6','4','1','3'])
P(r'$x=t-1$, $y=2t-1$. Find the points at $t=0,1,2$.', r'$(-1,-1)$, $(0,1)$, $(1,3)$', [(v-1,2*v-1) for v in (0,1,2)]==[(-1,-1),(0,1),(1,3)])
P(r'$x=4-t$, $y=2t+1$, \; $0\le t\le3$. Find the starting point and the ending point.', r'$(4,1)$ and $(1,7)$', (4-3,2*3+1)==(1,7))
P(r'Graph $x=t$, $y=4-t^2$ for $-2\le t\le2$. Draw arrows.'+G(), r'$(-2,0)$, $(-1,3)$, $(0,4)$, $(1,3)$, $(2,0)$; left to right', [4-v*v for v in range(-2,3)]==[0,3,4,3,0])
P(r'Graph $x=t^2-4$, $y=t$ for $-2\le t\le2$. Draw arrows.'+G(), r'$(0,-2)$, $(-3,-1)$, $(-4,0)$, $(-3,1)$, $(0,2)$; moves up', [v*v-4 for v in range(-2,3)]==[0,-3,-4,-3,0])
P(r'Describe the path: \; $x=4\cos t$, $y=4\sin t$, \; $0\le t\le\dfrac\pi2$', r'a quarter of $x^2+y^2=16$, counterclockwise from $(4,0)$ to $(0,4)$', eqp((4*cos(pi/2),4*sin(pi/2)),(0,4)))
P(r'Describe the path: \; $x=5\sin t$, $y=5\cos t$, \; $0\le t\le2\pi$', r'circle $x^2+y^2=25$, clockwise, starts at $(0,5)$', eqp((5*sin(pi/2),5*cos(pi/2)),(5,0)))
P(r'Write parametric equations for the line through $(2,-1)$ and $(5,3)$.', r'$x=2+3t$, $y=-1+4t$', (2+3,-1+4)==(5,3))
P(r'Write parametric equations for the segment from $(0,6)$ to $(8,2)$.', r'$x=8t$, $y=6-4t$, $0\le t\le1$', (8,6-4)==(8,2))
P(r'Write parametric equations for the circle with center $(1,-4)$ and radius 3.', r'$x=1+3\cos t$, $y=-4+3\sin t$, $0\le t\le2\pi$', curve(lambda v:1+3*cos(v),lambda v:-4+3*sin(v),lambda p,q:(p-1)**2+(q+4)**2-9))
P(r'Write parametric equations for this path.'+cen(gg(-4,4,-2,3,r'\draw[thick,-{Stealth[length=6pt]}] (-3,-1)--(3,2);\fill (-3,-1) circle[radius=2pt];')), r'$x=-3+6t$, $y=-1+3t$, $0\le t\le1$', (-3+6,-1+3)==(3,2))
M(r'$x=4\cos t$, $y=4\sin t$. Omar says the point moves clockwise. What went wrong? Write the correct direction.', r'$t=0$ gives $(4,0)$ and $t=\frac\pi2$ gives $(0,4)$. It goes from the right to the top: counterclockwise', eqp((4*cos(pi/2),4*sin(pi/2)),(0,4)))
W(r'A robot goes in a straight line from $(1,2)$ to $(9,8)$. Units are meters. Write parametric equations for $0\le t\le1$. Where is it at $t=\frac14$?', r'$x=1+8t$, $y=2+6t$; $(3,3.5)$', (1+8*.25,2+6*.25)==(3,3.5) and (1+8,2+6)==(9,8))
W(r'A Ferris wheel has radius 25 ft. Its center is at $(0,30)$. Write parametric equations for a seat. How low does the seat go?', r'$x=25\cos t$, $y=30+25\sin t$; 5 ft above the ground', 30-25==5)
X(r'$x=2t$, $y=t-3$, $0\le t\le4$. Find the starting and ending points.', r'$(0,-3)$ and $(8,1)$', (8,4-3)==(8,1))
X(r'Describe the path: $x=5$, $y=t$', r'the vertical line $x=5$, moving up', 5==5 and 2>1)
X(r'Write parametric equations for the segment from $(1,1)$ to $(4,7)$.', r'$x=1+3t$, $y=1+6t$, $0\le t\le1$', (1+3,1+6)==(4,7))

T('06-038',split=3)
R(r'Vector from $P$ to $Q$: end minus start. \; $\|\langle a,b\rangle\|=\sqrt{a^2+b^2}$. \; $\langle a,b\rangle\cdot\langle c,d\rangle=ac+bd$. \; $\cos\theta=\frac{\mathbf u\cdot\mathbf v}{\|\mathbf u\|\,\|\mathbf v\|}$. \; Perpendicular: dot product 0. \; Magnitude $r$, angle $\theta$: $\langle r\cos\theta,r\sin\theta\rangle$.')
F(r'Find the angle between $\langle1,3\rangle$ and $\langle2,1\rangle$.', [
 (r'1(2)+3(1)=\blk', r'Dot product.'),
 (r'\|\mathbf u\|=\sqrt{\blk},\quad\|\mathbf v\|=\sqrt{\blk}', r'Magnitudes.'),
 (r'\cos\theta=\dfrac5{\sqrt{50}}=\dfrac5{5\sqrt2}=\dfrac1{\blk}', r'$\sqrt{10}\cdot\sqrt5=\sqrt{50}=5\sqrt2$'),
 (r'\theta=\blk\degree', r'A special angle.')], ['5','10','5',r'$\sqrt2$','45'])
P(r'Find the vector from $(-1,4)$ to $(4,-8)$ and its magnitude.', r'$\langle5,-12\rangle$, 13', (4+1,-8-4)==(5,-12) and hypot(5,12)==13)
P(r'Find the magnitude of $\langle4,-6\rangle$.', r'$2\sqrt{13}$', 16+36==4*13)
P(r'Find $\langle3,-7\rangle+\langle-5,2\rangle$.', r'$\langle-2,-5\rangle$', (3-5,-7+2)==(-2,-5))
P(r'$\mathbf u=\langle2,-1\rangle$, $\mathbf v=\langle-3,4\rangle$. Find $4\mathbf u-\mathbf v$.', r'$\langle11,-8\rangle$', (8+3,-4-4)==(11,-8))
P(r'Draw $\mathbf u=\langle3,1\rangle$ from $(0,0)$. Draw $\mathbf v=\langle-1,3\rangle$ from the tip of $\mathbf u$. Draw $\mathbf u+\mathbf v$. Write it.'+G(4,.36), r'$\langle2,4\rangle$, from $(0,0)$ to $(2,4)$', (3-1,1+3)==(2,4))
P(r'Find the unit vector in the direction of $\langle7,-24\rangle$.', r'$\left\langle\frac7{25},-\frac{24}{25}\right\rangle$', hypot(7,24)==25)
P(r'Magnitude 8, direction angle $120\degree$. Write the component form.', r'$\langle-4,4\sqrt3\rangle$', eqp((8*cd(120),8*sd(120)),(-4,4*sqrt(3))))
P(r'Find the magnitude and the direction angle of $\langle-5,-5\sqrt3\rangle$.', r'10; $240\degree$', eqp((10*cd(240),10*sd(240)),(-5,-5*sqrt(3))))
P(r'Find the angle between $\langle4,3\rangle$ and $\langle1,-1\rangle$ to the nearest tenth of a degree.', r'$81.9\degree$', near(acos((4-3)/(5*sqrt(2)))*180/pi,81.9,.05))
P(r'Find $k$ so that $\langle3,k\rangle$ and $\langle8,-4\rangle$ are perpendicular.', r'6', 3*8-4*6==0)
M(r'Farah wrote: \; $\langle2,5\rangle\cdot\langle3,-1\rangle=\langle6,-5\rangle$. What went wrong? Write the correct answer.', r'A dot product is a number. Add the products: $6+(-5)=1$', 2*3+5*-1==1)
W(r'An airplane points east at 240 mph. The wind pushes it south at 70 mph. Write the sum of the two vectors. Find the speed of the airplane over the ground.', r'$\langle240,-70\rangle$; 250 mph', hypot(240,70)==250)
W(r'You pull a wagon with a force of 50 N. The handle makes a $35\degree$ angle with the ground. Find the forward part and the upward part of the force, to one decimal place.', r'forward 41.0 N; upward 28.7 N', near(50*cd(35),41.0,.05) and near(50*sd(35),28.7,.05))
X(r'Find the magnitude of $\langle-9,12\rangle$.', r'15', hypot(9,12)==15)
X(r'Find $\langle1,6\rangle-\langle4,-3\rangle$.', r'$\langle-3,9\rangle$', (1-4,6+3)==(-3,9))
X(r'Are $\langle6,9\rangle$ and $\langle3,-2\rangle$ perpendicular?', r'yes; the dot product is 0', 6*3-9*2==0)
