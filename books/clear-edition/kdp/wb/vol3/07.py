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
def cs(e,g):
    "same conic: general form e = constant times the standard form g"
    r=sp.simplify(sp.expand(e)/sp.expand(g)); return r.is_number and r!=0
def on(g,*L): return all(sp.simplify(sp.sympify(g).subs({x:u,y:v}))==0 for u,v in L)

T('07-039',split=3)
R(r'$(x-h)^2+(y-k)^2=r^2$: center $(h,k)$, radius $r$. Change the signs to read the center. Take the square root to read the radius. General form: complete the square for $x$ and for $y$. Add to \textbf{both} sides.')
F(r'Find the center and radius of $x^2+y^2-14x+6y+42=0$.', [
 (r'(x^2-14x)+(y^2+6y)=\blk', r'Group. Subtract 42.'),
 (r'(x^2-14x+\blk)+(y^2+6y+\blk)=-42+49+9', r'$(-7)^2$ and $3^2$'),
 (r'(x-7)^2+(y+3)^2=\blk', r'Factor.'),
 (r'\text{Center }(7,\blk),\quad r=\blk', r'Change the signs. Square root of 16.')], ['$-42$','49','9','16','$-3$','4'])
assert cs(x**2+y**2-14*x+6*y+42,(x-7)**2+(y+3)**2-16)
P(r'Write the equation: center $(0,0)$, radius 8', r'$x^2+y^2=64$', on(x**2+y**2-64,(8,0),(0,-8)))
P(r'Write the equation: center $(-5,2)$, radius 3', r'$(x+5)^2+(y-2)^2=9$', on((x+5)**2+(y-2)**2-9,(-2,2),(-5,5)))
P(r'Write the equation: center $(6,0)$, radius $\sqrt{11}$', r'$(x-6)^2+y^2=11$', on((x-6)**2+y**2-11,(6+R2(11),0)))
P(r'Write the equation: center $(1,-2)$, passes through $(9,13)$', r'$(x-1)^2+(y+2)^2=289$', on((x-1)**2+(y+2)**2-289,(9,13)))
P(r'Graph $(x-1)^2+(y+2)^2=9$. Mark the center.'+G(5,.36), r'center $(1,-2)$, radius 3; passes through $(4,-2)$, $(-2,-2)$, $(1,1)$, $(1,-5)$', on((x-1)**2+(y+2)**2-9,(4,-2),(-2,-2),(1,1),(1,-5)))
P(r'Write the equation of this circle.'+cen(gg(-5,5,-3,5,r'\draw[thick] (-2,1) circle[radius=3];\fill (-2,1) circle[radius=1.6pt];',.36)), r'$(x+2)^2+(y-1)^2=9$', on((x+2)**2+(y-1)**2-9,(1,1),(-5,1),(-2,4)))
P(r'The ends of a diameter are $(-3,-4)$ and $(5,2)$. Write the equation of the circle.', r'$(x-1)^2+(y+1)^2=25$', on((x-1)**2+(y+1)**2-25,(-3,-4),(5,2)) and (Q(-3+5,2),Q(-4+2,2))==(1,-1))
P(r'Find the center and radius: \; $(x+6)^2+(y-5)^2=18$', r'$(-6,5)$, $3\sqrt2$', R2(18)==3*R2(2))
P(r'Find the center and radius: \mbox{$x^2+y^2-4x-12y+15=0$}', r'$(2,6)$, 5', cs(x**2+y**2-4*x-12*y+15,(x-2)**2+(y-6)**2-25))
P(r'Find the center and radius: \mbox{$2x^2+2y^2+16x-4y+2=0$}', r'$(-4,1)$, 4', cs(2*x**2+2*y**2+16*x-4*y+2,(x+4)**2+(y-1)**2-16))
M(r'Leo wrote $x^2+y^2+6x+2=0$ as $(x+3)^2+y^2=-2$ and said there is no graph. What went wrong? Find the center and radius.', r'Leo added 9 to the left side only. $(x+3)^2+y^2=7$: center $(-3,0)$, radius $\sqrt7$', cs(x**2+y**2+6*x+2,(x+3)**2+y**2-7))
W(r'A sprinkler is at $(2,5)$. It reaches 6 m. Write the equation of the edge of the wet area. Does it reach a plant at $(6,9)$?', r'$(x-2)^2+(y-5)^2=36$; yes, $16+16=32<36$', 4**2+4**2==32 and 32<36)
W(r'A tunnel is a half circle with radius 10 ft. A truck is 12 ft wide and 7.5 ft high. It drives in the middle. Does it fit? Find the height of the tunnel 6 ft from the middle.', r'8 ft; yes, $8>7.5$', 6**2+8**2==100)
X(r'Find the center and radius: $(x-3)^2+(y+8)^2=100$', r'$(3,-8)$, 10', 10**2==100)
X(r'Write the equation of the circle: center $(-4,-1)$, radius 2', r'$(x+4)^2+(y+1)^2=4$', on((x+4)**2+(y+1)**2-4,(-2,-1)))
X(r'Is $(5,-12)$ on the circle $x^2+y^2=169$?', r'yes', 25+144==169)

T('07-040',split=3)
R(r'$a^2$ is the \textbf{larger} denominator. The major axis goes in its direction. \; Vertices: $a$ from the center. Co-vertices: $b$ from the center. \; Foci: $c^2=a^2-b^2$. \; Major axis $2a$, minor axis $2b$.')
F(r'Find the vertices, co-vertices and foci of $\dfrac{x^2}{169}+\dfrac{y^2}{144}=1$.', [
 (r'a=\blk,\quad b=\blk', r'$169>144$, under $x$: wide.'),
 (r'\text{Vertices }(\pm\blk,0),\quad\text{co-vertices }(0,\pm12)', r'Count from the center $(0,0)$.'),
 (r'c^2=169-\blk=\blk', r'\textbf{Subtract} for an ellipse.'),
 (r'\text{Foci }(\pm\blk,0)', r'On the major axis.')], ['13','12','13','144','25','5'])
P(r'Find the vertices and co-vertices: \; $\dfrac{x^2}{49}+\dfrac{y^2}4=1$', r'$(\pm7,0)$; $(0,\pm2)$', on(x**2/49+y**2/4-1,(7,0),(0,2)))
P(r'Find the foci: \; $\dfrac{x^2}{289}+\dfrac{y^2}{64}=1$', r'$(\pm15,0)$', 289-64==15**2)
P(r'Find the vertices and foci: \; $\dfrac{x^2}9+\dfrac{y^2}{34}=1$', r'$(0,\pm\sqrt{34})$; $(0,\pm5)$', 34-9==25)
P(r'Find the center and foci. Is it wide or tall? \; $\dfrac{(x+4)^2}{16}+\dfrac{(y-1)^2}7=1$', r'$(-4,1)$; wide; $(-1,1)$ and $(-7,1)$', 16-7==9 and (-4+3,-4-3)==(-1,-7))
P(r'Graph $\frac{x^2}9+\frac{y^2}{16}=1$. Mark the vertices and co-vertices.'+G(5,.36), r'vertices $(0,\pm4)$; co-vertices $(\pm3,0)$', on(x**2/9+y**2/16-1,(0,4),(3,0)))
P(r'Write the equation of this ellipse.'+cen(gg(-5,5,-3,3,r'\draw[thick] (0,0) ellipse[x radius=5,y radius=2];',.4)), r'$\frac{x^2}{25}+\frac{y^2}4=1$', on(x**2/25+y**2/4-1,(5,0),(0,-2)))
P(r'Write the equation: vertices $(\pm9,0)$, co-vertices $(0,\pm5)$', r'$\frac{x^2}{81}+\frac{y^2}{25}=1$', on(x**2/81+y**2/25-1,(9,0),(0,5)))
P(r'Write the equation: vertices $(0,\pm5)$, foci $(0,\pm3)$', r'$\frac{x^2}{16}+\frac{y^2}{25}=1$', 25-9==16)
P(r'Write in standard form: \; $9x^2+y^2=81$', r'$\frac{x^2}9+\frac{y^2}{81}=1$', cs(9*x**2+y**2-81,x**2/9+y**2/81-1))
P(r'Write in standard form and find the center: \mbox{$x^2+9y^2-6x+18y+9=0$}', r'$\frac{(x-3)^2}9+(y+1)^2=1$; $(3,-1)$', cs(x**2+9*y**2-6*x+18*y+9,(x-3)**2/9+(y+1)**2-1))
M(r'For $\dfrac{x^2}{36}+\dfrac{y^2}{81}=1$ Ravi wrote: $a=6$, vertices $(\pm6,0)$. What went wrong? Write the correct vertices.', r'$a^2$ is the larger number: 81, under $y$. The ellipse is tall. $a=9$: $(0,\pm9)$', on(x**2/36+y**2/81-1,(0,9)) and 81>36)
W(r'A room is an ellipse 100 ft long and 60 ft wide. A whisper at one focus is heard at the other focus. How far is each focus from the center?', r'40 ft', 50**2-30**2==40**2)
W(r'The arch of a bridge is the top half of an ellipse. It is 20 m wide and 6 m high in the middle. How high is it 8 m from the middle?', r'3.6 m', Q(64,100)+Q(36,10)**2/36==1)
X(r'How long is the major axis of $\frac{x^2}{121}+\frac{y^2}9=1$?', r'22', 2*11==22)
X(r'Find the foci: $\frac{x^2}{25}+\frac{y^2}{24}=1$', r'$(\pm1,0)$', 25-24==1)
X(r'Find the center: $\frac{(x-7)^2}4+\frac{(y+2)^2}9=1$', r'$(7,-2)$', on((x-7)**2/4+(y+2)**2/9-1,(9,-2),(5,-2)))

T('07-041',split=3)
R(r'The \textbf{positive} term gives $a^2$ and the direction. \; $c^2=a^2+b^2$. \; $x^2$ positive: left and right, asymptote slopes $\pm\frac ba$. \; $y^2$ positive: up and down, slopes $\pm\frac ab$. The asymptotes pass through the center.')
F(r'Find the vertices, foci and asymptotes of $\dfrac{x^2}{64}-\dfrac{y^2}{225}=1$.', [
 (r'a=\blk,\quad b=\blk', r'$x^2$ is positive: left and right.'),
 (r'\text{Vertices }(\pm\blk,0)', r'$a$ from the center.'),
 (r'c^2=64+225=\blk,\quad\text{foci }(\pm\blk,0)', r'\textbf{Add} for a hyperbola.'),
 (r'y=\pm\blk\,x', r'Slopes $\pm\frac ba$.')], ['8','15','8','289','17',r'$\frac{15}8$'])
assert 17**2==289
P(r'Find the vertices and asymptotes: \; $\dfrac{x^2}9-\dfrac{y^2}{25}=1$', r'$(\pm3,0)$; $y=\pm\frac53x$', on(x**2/9-y**2/25-1,(3,0)) and on(x**2/9-y**2/25,(3,5)))
P(r'Find the foci: \; $\dfrac{x^2}7-\dfrac{y^2}9=1$', r'$(\pm4,0)$', 7+9==16)
P(r'Which way does it open? Find the vertices. \; $\dfrac{y^2}{49}-\dfrac{x^2}4=1$', r'up and down; $(0,\pm7)$', on(y**2/49-x**2/4-1,(0,7)))
P(r'Find the vertices, foci and asymptotes: \; $\dfrac{y^2}{64}-\dfrac{x^2}{36}=1$', r'$(0,\pm8)$; $(0,\pm10)$; $y=\pm\frac43x$', 64+36==100 and on(y**2/64-x**2/36,(6,8)))
P(r'Graph $\frac{x^2}4-\frac{y^2}4=1$. Draw the asymptotes first.'+G(5,.36), r'asymptotes $y=\pm x$; vertices $(\pm2,0)$; opens left and right', on(x**2/4-y**2/4-1,(2,0),(-2,0)) and on(x**2/4-y**2/4,(1,1)))
P(r'Find the center and vertices: \; $\dfrac{(x-3)^2}{25}-\dfrac{(y+1)^2}9=1$', r'$(3,-1)$; $(8,-1)$ and $(-2,-1)$', on((x-3)**2/25-(y+1)**2/9-1,(8,-1),(-2,-1)))
P(r'Write the equation: vertices $(\pm7,0)$, foci $(\pm25,0)$', r'$\frac{x^2}{49}-\frac{y^2}{576}=1$', 625-49==576)
P(r'Write the equation: vertices $(0,\pm2)$, asymptotes $y=\pm\dfrac12x$', r'$\frac{y^2}4-\frac{x^2}{16}=1$', on(y**2/4-x**2/16-1,(0,2)) and on(y**2/4-x**2/16,(2,1)))
P(r'Write in standard form: \; $16x^2-y^2=64$', r'$\frac{x^2}4-\frac{y^2}{64}=1$', cs(16*x**2-y**2-64,x**2/4-y**2/64-1))
P(r'Write in standard form and find the center: \mbox{$x^2-9y^2+2x+36y-44=0$}', r'$\frac{(x+1)^2}9-(y-2)^2=1$; $(-1,2)$', cs(x**2-9*y**2+2*x+36*y-44,(x+1)**2/9-(y-2)**2-1))
M(r'Elena says $\dfrac{y^2}9-\dfrac{x^2}{25}=1$ opens left and right, because $25>9$. What went wrong? Write the correct direction and vertices.', r'The positive term gives the direction, not the larger number. Up and down; $(0,\pm3)$', on(y**2/9-x**2/25-1,(0,3)))
W(r'Two radio towers are at $(-50,0)$ and $(50,0)$. Units are km. A ship is 60 km closer to one tower than to the other. The ship is on a hyperbola. Write its equation.', r'$2a=60$, $c=50$, $b=40$: $\frac{x^2}{900}-\frac{y^2}{1600}=1$', 50**2-30**2==40**2)
W(r'The side of a cooling tower is the curve $\frac{x^2}{400}-\frac{y^2}{900}=1$, in meters. How wide is the tower at $y=0$? How wide is it at $y=40$, to one decimal place?', r'40 m; 66.7 m', near(2*sqrt(400*(1+1600/900)),66.7,.05) and 2*20==40)
X(r'Find the foci: $\frac{x^2}{144}-\frac{y^2}{25}=1$', r'$(\pm13,0)$', 144+25==169)
X(r'Find the asymptotes: $\frac{x^2}{16}-\frac{y^2}{49}=1$', r'$y=\pm\frac74x$', on(x**2/16-y**2/49,(4,7)))
X(r'Which way does $\frac{x^2}5-\frac{y^2}{20}=1$ open?', r'left and right', on(x**2/5-y**2/20-1,(R2(5),0)))

T('07-042',split=3)
R(r'$(x-h)^2=4p(y-k)$: up if $p>0$, down if $p<0$. \; $(y-k)^2=4p(x-h)$: right if $p>0$, left if $p<0$. Find $p$ first: divide by 4. The focus is $p$ from the vertex $(h,k)$. The directrix is $p$ on the other side.')
F(r'Write $x^2+6x-12y-15=0$ in standard form. Find the focus and directrix.', [
 (r'x^2+6x+\blk=12y+15+\blk', r'Move the rest. Add to both sides.'),
 (r'(x+3)^2=\blk(y+2)', r'Factor. Vertex $(-3,-2)$.'),
 (r'4p=12,\quad p=\blk', r'$x$ is squared, $p>0$: opens up.'),
 (r'\text{Focus }(-3,\blk),\quad\text{directrix }y=\blk', r'$-2+3$ and $-2-3$')], ['9','9','12','3','1','$-5$'])
assert cs(x**2+6*x-12*y-15,(x+3)**2-12*(y+2))
def pf(g,f,d,ver=False):
    "every tested point of g=0 is as far from focus f as from the directrix d (d=(k,c): y=c or x=c)"
    P_=sp.symbols('u v'); ok=True
    for m in (-3,0,2,5):
        L=sp.solve(sp.sympify(g).subs(x if d[0]=='y' else y,m),y if d[0]=='y' else x)
        for q in L:
            u,v=(m,q) if d[0]=='y' else (q,m); ok=ok and sp.simplify((u-f[0])**2+(v-f[1])**2-((v if d[0]=='y' else u)-d[1])**2)==0
        ok=ok and len(L)==1
    return ok
P(r'Find $p$. Which way does it open? \; $x^2=-20y$', r'$p=-5$; down', pf(x**2+20*y,(0,-5),('y',5)))
P(r'Find the focus and directrix: \; $y^2=24x$', r'$(6,0)$; $x=-6$', pf(y**2-24*x,(6,0),('x',-6)))
P(r'Find the focus and directrix: \; $x^2=-2y$', r'$\left(0,-\frac12\right)$; $y=\frac12$', pf(x**2+2*y,(0,-Qx(1,2)),('y',Qx(1,2))))
P(r'Find the vertex and focus: \; $(x+4)^2=8(y-1)$', r'$(-4,1)$; $(-4,3)$', pf((x+4)**2-8*(y-1),(-4,3),('y',-1)))
P(r'Graph $y^2=-4x$. Mark the focus. Draw the directrix.'+G(5,.36), r'vertex $(0,0)$, opens left; focus $(-1,0)$; directrix $x=1$; passes through $(-1,\pm2)$ and $(-4,\pm4)$', pf(y**2+4*x,(-1,0),('x',1)) and on(y**2+4*x,(-1,2),(-4,-4)))
P(r'Write the equation: vertex $(0,0)$, focus $(0,6)$', r'$x^2=24y$', pf(x**2-24*y,(0,6),('y',-6)))
P(r'Write the equation: focus $(4,0)$, directrix $x=-4$', r'$y^2=16x$', pf(y**2-16*x,(4,0),('x',-4)))
P(r'Write the equation: vertex $(-2,3)$, focus $(-5,3)$', r'$(y-3)^2=-12(x+2)$', pf((y-3)**2+12*(x+2),(-5,3),('x',1)))
P(r'Write in standard form and find the focus: \mbox{$y^2-8y-4x+4=0$}', r'$(y-4)^2=4(x+3)$; $(-2,4)$', cs(y**2-8*y-4*x+4,(y-4)**2-4*(x+3)) and pf((y-4)**2-4*(x+3),(-2,4),('x',-4)))
P(r'Find the vertex and focus: \; $y=x^2-2x+5$', r'$(1,4)$; $\left(1,\frac{17}4\right)$', pf(x**2-2*x+5-y,(1,Qx(17,4)),('y',Qx(15,4))))
M(r'Yara says the focus of $x^2=8y$ is $(2,0)$. What went wrong? Write the correct focus.', r'$p=2$ is right. But $x$ is squared, so it opens up: $(0,2)$', pf(x**2-8*y,(0,2),('y',-2)))
W(r'A satellite dish is 4 ft wide and 0.5 ft deep. Its cross section is a parabola. How far above the lowest point is the focus?', r'$2^2=4p(0.5)$; 2 ft', 2**2==4*2*.5)
W(r'A bridge cable has the shape of a parabola. The towers are 200 m apart. The cable is 40 m above the road at the towers. It touches the road in the middle. How high is it 50 m from the middle?', r'$x^2=250y$; 10 m', 100**2==250*40 and 50**2==250*10)
X(r'Find the focus: $y^2=-28x$', r'$(-7,0)$', pf(y**2+28*x,(-7,0),('x',7)))
X(r'Which way does $(y-2)^2=-5(x+1)$ open?', r'left', on((y-2)**2+5*(x+1),(-6,7),(-6,-3)))
X(r'Find the directrix: $x^2=12y$', r'$y=-3$', pf(x**2-12*y,(0,3),('y',-3)))

T('07-043',split=3)
R(r'\textbf{No $xy$ term:} $A=C$ circle; same sign, not equal: ellipse; only one squared term: parabola; opposite signs: hyperbola. \; \textbf{With $xy$:} $B^2-4AC<0$ ellipse, $=0$ parabola, $>0$ hyperbola. Move everything to one side first.')
F(r'Identify $4x^2-9y^2-8x-36y-68=0$. Write it in standard form.', [
 (r'A=4,\quad C=\blk', r'Opposite signs: hyperbola.'),
 (r'4(x^2-2x+1)-9(y^2+4y+4)=68+4-\blk', r'Added $4\cdot1$. Subtracted $9\cdot4$.'),
 (r'4(x-1)^2-9(y+2)^2=\blk', r'Factor.'),
 (r'\dfrac{(x-1)^2}{\blk}-\dfrac{(y+2)^2}{\blk}=1', r'Divide by 36.')], ['$-9$','36','36','9','4'])
assert cs(4*x**2-9*y**2-8*x-36*y-68,(x-1)**2/9-(y+2)**2/4-1)
def con(e):
    q=sp.Poly(sp.expand(e),x,y); A,B,C=(q.coeff_monomial(m) for m in (x**2,x*y,y**2)); d=B*B-4*A*C
    D=sp.Matrix([[2*A,B,q.coeff_monomial(x)],[B,2*C,q.coeff_monomial(y)],[q.coeff_monomial(x),q.coeff_monomial(y),2*q.coeff_monomial(1)]]).det()
    assert D!=0
    return ('circle' if B==0 and A==C else 'ellipse' if d<0 else 'parabola' if d==0 else 'hyperbola'),d
P(r'Identify: \; $7x^2+7y^2-14=0$', r'circle', con(7*x**2+7*y**2-14)[0]=='circle')
P(r'Identify: \; $6x^2+y^2-12x=0$', r'ellipse', con(6*x**2+y**2-12*x)[0]=='ellipse')
P(r'Identify: \; $y=3x^2-x+2$', r'parabola', con(3*x**2-x+2-y)[0]=='parabola')
P(r'Identify: \; $2y^2-5x^2+10=0$', r'hyperbola', con(2*y**2-5*x**2+10)[0]=='hyperbola')
P(r'Identify: \; $x^2=9-4y^2$', r'ellipse', con(x**2+4*y**2-9)[0]=='ellipse')
P(r'Find $B^2-4AC$ and identify: \; $x^2-4xy+4y^2-y=0$', r'0; parabola', con(x**2-4*x*y+4*y**2-y)==('parabola',0))
P(r'Find $B^2-4AC$ and identify: \; $3x^2+2xy-y^2-8=0$', r'16; hyperbola', con(3*x**2+2*x*y-y**2-8)==('hyperbola',16))
P(r'Find $B^2-4AC$ and identify: \; $4x^2+xy+2y^2=7$', r'$-31$; ellipse', con(4*x**2+x*y+2*y**2-7)==('ellipse',-31))
P(r'Identify and write in standard form: \mbox{$x^2+y^2+10x-6y+30=0$}', r'circle; $(x+5)^2+(y-3)^2=4$', cs(x**2+y**2+10*x-6*y+30,(x+5)**2+(y-3)**2-4))
P(r'Identify and write in standard form: \mbox{$4x^2+y^2-8x+6y+9=0$}', r'ellipse; $(x-1)^2+\frac{(y+3)^2}4=1$', cs(4*x**2+y**2-8*x+6*y+9,(x-1)**2+(y+3)**2/4-1))
M(r'Lucas says $3x^2+3xy+3y^2=8$ is a circle, because $A=C$. What went wrong? Write the correct name.', r'There is an $xy$ term. $B^2-4AC=9-36=-27<0$: ellipse', con(3*x**2+3*x*y+3*y**2-8)==('ellipse',-27))
W(r'Water from a hose follows $y=2x-0.1x^2$, in feet. Name the curve. Where does the water land? How high does it go?', r'parabola; 20 ft away; 10 ft', near(2*20-.1*400,0) and near(2*10-.1*100,10))
W(r'A running track follows $9x^2+25y^2=22{,}500$, in meters. Name the curve. Find the longest and the shortest distance across it.', r'ellipse; 100 m and 60 m', Q(22500,9)==50**2 and Q(22500,25)==30**2)
X(r'Identify the conic: $5x^2-5y^2=20$', r'hyperbola', con(5*x**2-5*y**2-20)[0]=='hyperbola')
X(r'Find $B^2-4AC$ and identify: $x^2+6xy+9y^2-x=0$', r'0; parabola', con(x**2+6*x*y+9*y**2-x)==('parabola',0))
X(r'Identify the conic: $x^2+y^2-2x=8$', r'circle', con(x**2+y**2-2*x-8)[0]=='circle')
