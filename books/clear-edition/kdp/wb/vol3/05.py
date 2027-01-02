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

T('05-026',split=3)
R(r'Write everything with sine and cosine. Combine fractions. Use $\sin^2x+\cos^2x=1$, $1+\tan^2x=\sec^2x$, $1+\cot^2x=\csc^2x$. In an equation, use an identity to leave only \textbf{one} function.')
F(r'Solve $2\cos^2x-5\sin x+1=0$ on $[0,2\pi)$.', [
 (r'2(1-\blk)-5\sin x+1=0', r'Replace $\cos^2x$.'),
 (r'2\sin^2x+5\sin x-\blk=0', r'Combine. Multiply by $-1$.'),
 (r'(2\sin x-1)(\sin x+\blk)=0', r'Factor. $\sin x=-3$ is not possible.'),
 (r'\sin x=\tfrac12:\quad x=\tfrac\pi6,\ \blk', r'Quadrants I and II.')], [r'$\sin^2x$','3','3',r'$\frac{5\pi}6$'])
sec=lambda v:1/cos(v); csc=lambda v:1/sin(v); cot=lambda v:cos(v)/sin(v)
P(r'Simplify $\csc x\tan x$.', r'$\sec x$', idn(lambda v:csc(v)*tan(v),sec))
P(r'Simplify $\dfrac{\sec^2x-1}{\tan x}$.', r'$\tan x$', idn(lambda v:(sec(v)**2-1)/tan(v),tan))
P(r'Simplify $\sin(-x)\cot(-x)$.', r'$\cos x$', idn(lambda v:sin(-v)*cot(-v),cos))
P(r'Simplify $\sin x+\sin x\cot^2x$.', r'$\csc x$', idn(lambda v:sin(v)+sin(v)*cot(v)**2,csc))
P(r'Simplify $\cos x+\sin x\tan x$.', r'$\sec x$', idn(lambda v:cos(v)+sin(v)*tan(v),sec))
P(r'Verify $(1-\sin x)(1+\sin x)=\cos^2x$.', r'$1-\sin^2x=\cos^2x$', idn(lambda v:(1-sin(v))*(1+sin(v)),lambda v:cos(v)**2))
P(r'Verify $\csc x-\cot x\cos x=\sin x$.', r'$\frac1{\sin x}-\frac{\cos^2x}{\sin x}=\frac{1-\cos^2x}{\sin x}=\frac{\sin^2x}{\sin x}=\sin x$', idn(lambda v:csc(v)-cot(v)*cos(v),sin))
P(r'Solve $2\sin^2x-\cos x=1$ on $[0,2\pi)$.', r'$\frac\pi3,\ \pi,\ \frac{5\pi}3$', rts(lambda v:2*sin(v)**2-cos(v)-1,[Q(1,3),1,Q(5,3)]))
P(r'Solve $\cos^2x=1-\sin x$ on $[0,2\pi)$.', r'$0,\ \frac\pi2,\ \pi$', rts(lambda v:cos(v)**2-1+sin(v),[0,Q(1,2),1]))
P(r'Solve $\sec^2x+\tan x=1$ on $[0,2\pi)$.', r'$0,\ \frac{3\pi}4,\ \pi,\ \frac{7\pi}4$', rts(lambda v:tan(v)**2+tan(v),[0,Q(3,4),1,Q(7,4)]) and idn(lambda v:sec(v)**2+tan(v)-1,lambda v:tan(v)**2+tan(v)))
M(r'Kofi solved $\sin^2x=\sin x$ on $[0,2\pi)$. Kofi divided by $\sin x$, got $\sin x=1$ and wrote $x=\frac\pi2$. What went wrong? Write all the solutions.', r'$\sin x$ can be 0, so do not divide. $\sin x(\sin x-1)=0$ gives $0,\ \frac\pi2,\ \pi$.', rts(lambda v:sin(v)**2-sin(v),[0,Q(1,2),1]))
W(r'Light of strength $I$ passes a filter turned by angle $\theta$. The part that passes is $I\cos^2\theta$. The part that is stopped is $I-I\cos^2\theta$. Simplify it. What fraction is stopped at $\theta=30\degree$?', r'$I\sin^2\theta$; $\frac14$', idn(lambda v:1-cos(v)**2,lambda v:sin(v)**2) and near(1-dg(cos,30)**2,.25))
W(r'A box on a ramp begins to slide when $mg\sin\theta=\mu mg\cos\theta$. Solve for $\mu$. Then find $\mu$ to two decimal places when $\theta=25\degree$.', r'$\mu=\tan\theta$; $\mu\approx0.47$', near(dg(sin,25)/dg(cos,25),.47,.005))
X(r'Simplify $\frac{\cos^2x-1}{\sin x}$.', r'$-\sin x$', idn(lambda v:(cos(v)**2-1)/sin(v),lambda v:-sin(v)))
X(r'Simplify $(\csc^2x-1)\tan x$.', r'$\cot x$', idn(lambda v:(csc(v)**2-1)*tan(v),cot))
X(r'Solve $\sin^2x=1+\cos x$ on $[0,2\pi)$.', r'$\frac\pi2,\ \pi,\ \frac{3\pi}2$', rts(lambda v:sin(v)**2-1-cos(v),[Q(1,2),1,Q(3,2)]))

T('05-027',split=3)
R(r'$\sin(A\pm B)=\sin A\cos B\pm\cos A\sin B$. \; $\cos(A\pm B)=\cos A\cos B\mp\sin A\sin B$. \; $\tan(A\pm B)=\frac{\tan A\pm\tan B}{1\mp\tan A\tan B}$. Sine keeps the sign. Cosine changes it.')
F(r'Find the exact value of $\sin195\degree$.', [
 (r'195\degree=150\degree+\blk\degree', r'Split into two special angles.'),
 (r'\sin150\degree\cos45\degree+\blk\,\sin45\degree', r'$\sin(A+B)$'),
 (r'=\tfrac12\cdot\tfrac{\sqrt2}2+\left(\blk\right)\tfrac{\sqrt2}2', r'$150\degree$ is in Quadrant II.'),
 (r'=\dfrac{\sqrt2-\blk}4', r'Multiply, then combine.')], ['45',r'$\cos150\degree$',r'$-\frac{\sqrt3}2$',r'$\sqrt6$'])
assert near(dg(sin,195),(sqrt(2)-sqrt(6))/4)
P(r'Exact value: $\sin105\degree$', r'$\frac{\sqrt6+\sqrt2}4$', near(dg(sin,105),(sqrt(6)+sqrt(2))/4))
P(r'Exact value: $\cos165\degree$', r'$-\frac{\sqrt6+\sqrt2}4$', near(dg(cos,165),-(sqrt(6)+sqrt(2))/4))
P(r'Exact value: $\tan165\degree$', r'$\sqrt3-2$', near(dg(tan,165),sqrt(3)-2))
P(r'Exact value: $\sin65\degree\cos20\degree-\cos65\degree\sin20\degree$', r'$\sin45\degree=\frac{\sqrt2}2$', near(dg(sin,65)*dg(cos,20)-dg(cos,65)*dg(sin,20),sqrt(2)/2))
P(r'Exact value: $\cos25\degree\cos35\degree-\sin25\degree\sin35\degree$', r'$\cos60\degree=\frac12$', near(dg(cos,25)*dg(cos,35)-dg(sin,25)*dg(sin,35),.5))
P(r'Exact value: $\dfrac{\tan80\degree-\tan20\degree}{1+\tan80\degree\tan20\degree}$', r'$\tan60\degree=\sqrt3$', near((dg(tan,80)-dg(tan,20))/(1+dg(tan,80)*dg(tan,20)),sqrt(3)))
P(r'Simplify $\cos(x+\pi)$.', r'$-\cos x$', idn(lambda v:cos(v+pi),lambda v:-cos(v)))
P(r'$\sin A=\frac8{17}$ and $\sin B=\frac45$, both in Quadrant I. Find $\cos(A+B)$.', r'$\frac{13}{85}$', near(cos(asin(8/17)+asin(.8)),13/85))
P(r'$\tan A=4$ and $\tan B=\frac35$. Find $\tan(A-B)$.', r'1', (4-Q(3,5))/(1+4*Q(3,5))==1)
P(r'Prove $\sin(x+y)-\sin(x-y)=2\cos x\sin y$.', r'expand both; the $\sin x\cos y$ terms cancel, and $2\cos x\sin y$ is left', all(near(sin(p+q)-sin(p-q),2*cos(p)*sin(q)) for p,q in ((.3,1.1),(2,.7),(4,5))))
M(r'Nadia wrote: \; $\sin75\degree=\sin45\degree+\sin30\degree=\dfrac{\sqrt2+1}2\approx1.21$. How can you see that this is wrong? Write the correct answer.', r'A sine is never more than 1. $\sin45\degree\cos30\degree+\cos45\degree\sin30\degree=\frac{\sqrt6+\sqrt2}4$', near((sqrt(2)+1)/2,1.21,.005) and near(dg(sin,75),(sqrt(6)+sqrt(2))/4))
W(r'Ptolemy built a table of chords in the second century. A difference formula gave new angles. Find $\sin12\degree$ from $72\degree-60\degree$, to three decimal places. Use $\sin72\degree\approx0.9511$ and $\cos72\degree\approx0.3090$.', r'$0.9511(0.5)-0.3090(0.8660)\approx0.208$', near(.9511*.5-.3090*.8660,.208,.0005) and near(dg(sin,12),.208,.0005))
W(r'Two straight roads have slopes $\tan A=3$ and $\tan B=\frac12$ on a map. Find the angle $A-B$ between them.', r'$\tan(A-B)=1$; $45\degree$', (3-Q(1,2))/(1+Q(3,2))==1)
X(r'Exact value: $\cos195\degree$', r'$-\frac{\sqrt6+\sqrt2}4$', near(dg(cos,195),-(sqrt(6)+sqrt(2))/4))
X(r'Exact value: $\sin20\degree\cos40\degree+\cos20\degree\sin40\degree$', r'$\frac{\sqrt3}2$', near(dg(sin,60),sqrt(3)/2) and 20+40==60)
X(r'Simplify $\sin\left(x-\frac\pi2\right)$.', r'$-\cos x$', idn(lambda v:sin(v-pi/2),lambda v:-cos(v)))

T('05-028',split=3)
R(r'$\sin2\theta=2\sin\theta\cos\theta$. \; $\cos2\theta=\cos^2\theta-\sin^2\theta=2\cos^2\theta-1=1-2\sin^2\theta$. \; $\sin^2\theta=\frac{1-\cos2\theta}2$. \; $\cos^2\theta=\frac{1+\cos2\theta}2$. \; Half angle: take the root, then use the quadrant of $\frac\theta2$ for the sign.')
F(r'$\cos\theta=-\frac19$ and $\pi<\theta<\frac{3\pi}2$. Find $\sin\frac\theta2$.', [
 (r'\dfrac\pi2<\dfrac\theta2<\blk', r'Divide by 2. Quadrant II: sine is $+$.'),
 (r'\sin\dfrac\theta2=+\sqrt{\dfrac{1-\cos\theta}{2}}=\sqrt{\dfrac{1+\frac19}{\blk}}', r'Half-angle formula.'),
 (r'=\sqrt{\dfrac{10}{\blk}}=\dfrac{\sqrt5}{\blk}', r'$1+\frac19=\frac{10}9$')], [r'$\frac{3\pi}4$','2','18','3'])
P(r'$\sin\theta=\frac5{13}$ with $\theta$ in Quadrant I. Find $\sin2\theta$.', r'$\frac{120}{169}$', near(sin(2*asin(5/13)),120/169))
P(r'$\cos\theta=-\frac45$ with $\theta$ in Quadrant II. Find $\sin2\theta$ and $\cos2\theta$.', r'$-\frac{24}{25}$; $\frac7{25}$', near(sin(2*acos(-.8)),-24/25) and near(cos(2*acos(-.8)),7/25))
P(r'$\tan\theta=\frac12$. Find $\tan2\theta$.', r'$\frac43$', near(tan(2*atan(.5)),4/3))
P(r'Exact value: $2\sin75\degree\cos75\degree$', r'$\sin150\degree=\frac12$', near(2*dg(sin,75)*dg(cos,75),.5))
P(r'Exact value: $\cos^215\degree-\sin^215\degree$', r'$\cos30\degree=\frac{\sqrt3}2$', near(dg(cos,15)**2-dg(sin,15)**2,sqrt(3)/2))
P(r'Write $\cos^25x$ without a square.', r'$\frac{1+\cos10x}2$', idn(lambda v:cos(5*v)**2,lambda v:(1+cos(10*v))/2))
P(r'Write $8\sin^23x$ without a square.', r'$4-4\cos6x$', idn(lambda v:8*sin(3*v)**2,lambda v:4-4*cos(6*v)))
P(r'Exact value with a half-angle formula: $\cos75\degree$', r'$\frac{\sqrt{2-\sqrt3}}2$', near(dg(cos,75),sqrt(2-sqrt(3))/2))
P(r'Exact value: $\tan67.5\degree$', r'$\sqrt2+1$', near(dg(tan,67.5),sqrt(2)+1))
P(r'$\cos\theta=-\frac7{25}$ and $\frac\pi2<\theta<\pi$. Find $\sin\frac\theta2$ and $\cos\frac\theta2$.', r'$\frac45$; $\frac35$', near(sin(acos(-7/25)/2),.8) and near(cos(acos(-7/25)/2),.6))
M(r'Emre found $\cos150\degree$ from $\theta=300\degree$: \; $\sqrt{\dfrac{1+\cos300\degree}2}=\sqrt{\dfrac34}=\dfrac{\sqrt3}2$. What went wrong? Write the correct answer.', r'$\frac\theta2=150\degree$ is in Quadrant II, so cosine is negative. $-\frac{\sqrt3}2$', near((1+dg(cos,300))/2,.75) and near(dg(cos,150),-sqrt(3)/2))
W(r'A ball is kicked at 64 ft per second. It lands $R=\dfrac{64^2\sin2\theta}{32}$ feet away. Find $R$ for $\theta=45\degree$ and for $\theta=15\degree$.', r'128 ft; 64 ft', near(64**2*dg(sin,90)/32,128) and near(64**2*dg(sin,30)/32,64))
W(r'The power in a lamp is $P=100\sin^2(120\pi t)$ watts. Write $P$ without a square. What is the greatest power? What is the midline?', r'$P=50-50\cos(240\pi t)$; 100 watts; 50 watts', idn(lambda v:100*sin(v)**2,lambda v:50-50*cos(2*v)))
X(r'$\cos\theta=\frac14$. Find $\cos2\theta$.', r'$-\frac78$', 2*Q(1,16)-1==Q(-7,8))
X(r'Exact value: $1-2\sin^222.5\degree$', r'$\frac{\sqrt2}2$', near(1-2*dg(sin,22.5)**2,sqrt(2)/2))
X(r'Write $\sin^26x$ without a square.', r'$\frac{1-\cos12x}2$', idn(lambda v:sin(6*v)**2,lambda v:(1-cos(12*v))/2))

T('05-029',split=3)
R(r'\textbf{Product to sum:} add and subtract the two angles, then take half of the result. \textbf{Sum to product:} use half the sum and half the difference of the angles. Look up the pattern in the table of the lesson.')
F(r'Find the exact value of $\cos105\degree-\cos15\degree$.', [
 (r'-2\sin\dfrac{A+B}2\,\sin\dfrac{A-B}2', r'Pattern: $\cos A-\cos B$'),
 (r'=-2\sin\blk\degree\,\sin\blk\degree', r'$120\div2$ and $90\div2$'),
 (r'=-2\cdot\dfrac{\sqrt3}2\cdot\dfrac{\sqrt2}2=-\dfrac{\sqrt{\blk}}{\blk}', r'Exact values.')], ['60','45','6','2'])
assert near(dg(cos,105)-dg(cos,15),-sqrt(6)/2)
P(r'Write as a sum: $2\sin6x\cos x$', r'$\sin7x+\sin5x$', idn(lambda v:2*sin(6*v)*cos(v),lambda v:sin(7*v)+sin(5*v)))
P(r'Write as a sum: $\cos5x\cos2x$', r'$\frac12(\cos3x+\cos7x)$', idn(lambda v:cos(5*v)*cos(2*v),lambda v:(cos(3*v)+cos(7*v))/2))
P(r'Write as a difference: $\sin6x\sin4x$', r'$\frac12(\cos2x-\cos10x)$', idn(lambda v:sin(6*v)*sin(4*v),lambda v:(cos(2*v)-cos(10*v))/2))
P(r'Write as a product: $\sin8x+\sin2x$', r'$2\sin5x\cos3x$', idn(lambda v:sin(8*v)+sin(2*v),lambda v:2*sin(5*v)*cos(3*v)))
P(r'Write as a product: $\cos6x+\cos4x$', r'$2\cos5x\cos x$', idn(lambda v:cos(6*v)+cos(4*v),lambda v:2*cos(5*v)*cos(v)))
P(r'Write as a product: $\sin9x-\sin5x$', r'$2\cos7x\sin2x$', idn(lambda v:sin(9*v)-sin(5*v),lambda v:2*cos(7*v)*sin(2*v)))
P(r'Write as a product: $\cos7x-\cos x$', r'$-2\sin4x\sin3x$', idn(lambda v:cos(7*v)-cos(v),lambda v:-2*sin(4*v)*sin(3*v)))
P(r'Exact value: $\sin105\degree+\sin15\degree$', r'$2\sin60\degree\cos45\degree=\frac{\sqrt6}2$', near(dg(sin,105)+dg(sin,15),sqrt(6)/2))
P(r'Exact value: $\sin75\degree\cos15\degree$', r'$\frac12(\sin90\degree+\sin60\degree)=\frac{2+\sqrt3}4$', near(dg(sin,75)*dg(cos,15),(2+sqrt(3))/4))
P(r'Solve $\cos3x-\cos x=0$ on $[0,2\pi)$.', r'$0,\ \frac\pi2,\ \pi,\ \frac{3\pi}2$', rts(lambda v:cos(3*v)-cos(v),[0,Q(1,2),1,Q(3,2)]))
M(r'Mina wrote: \; $\cos6x-\cos2x=2\sin4x\sin2x$. What went wrong? Write the correct product.', r'The minus sign of the pattern $\cos A-\cos B$ is lost: $-2\sin4x\sin2x$', idn(lambda v:cos(6*v)-cos(2*v),lambda v:-2*sin(4*v)*sin(2*v)))
W(r'Before logarithms, astronomers changed products into sums. Use $\cos A\cos B=\frac12[\cos(A-B)+\cos(A+B)]$ to find $\cos40\degree\cos20\degree$ to three decimal places. Use $\cos20\degree\approx0.9397$.', r'$\frac12(0.9397+0.5)\approx0.720$', near((.9397+.5)/2,.720,.0005) and near(dg(cos,40)*dg(cos,20),.720,.0005))
W(r'A phone makes two sounds together when you press 1: \; $\sin(2418\pi t)+\sin(1394\pi t)$. Write this as a product.', r'$2\sin(1906\pi t)\cos(512\pi t)$', ((2418+1394)//2,(2418-1394)//2)==(1906,512))
X(r'Write as a product: $\sin10x+\sin4x$', r'$2\sin7x\cos3x$', idn(lambda v:sin(10*v)+sin(4*v),lambda v:2*sin(7*v)*cos(3*v)))
X(r'Write as a sum: $2\cos7x\cos3x$', r'$\cos4x+\cos10x$', idn(lambda v:2*cos(7*v)*cos(3*v),lambda v:cos(4*v)+cos(10*v)))
X(r'Exact value: $\sin105\degree-\sin15\degree$', r'$\frac{\sqrt2}2$', near(dg(sin,105)-dg(sin,15),sqrt(2)/2))

T('05-030',split=3)
R(r'Get the sine, cosine or tangent alone. Find the reference angle $r$. The sign gives the quadrants: I $r$, II $\pi-r$, III $\pi+r$, IV $2\pi-r$. For $2x$, list 2 turns, then divide by 2. Do not divide by a function that can be 0.')
F(r'Solve $\cos2x=-\frac12$ on $[0,2\pi)$.', [
 (r'r=\blk', r'$\cos\frac\pi3=\frac12$. Cosine is $-$ in Quadrants II, III.'),
 (r'2x=\dfrac{2\pi}3,\ \dfrac{4\pi}3,\ \dfrac{8\pi}3,\ \blk', r'Two turns: add $2\pi$ to each.'),
 (r'x=\dfrac\pi3,\ \blk,\ \dfrac{4\pi}3,\ \blk', r'Divide each one by 2.')], [r'$\frac\pi3$',r'$\frac{10\pi}3$',r'$\frac{2\pi}3$',r'$\frac{5\pi}3$'])
assert rts(lambda v:cos(2*v)+.5,[Q(1,3),Q(2,3),Q(4,3),Q(5,3)])
P(r'Solve on $[0,2\pi)$: \; $2\cos x+1=0$', r'$\frac{2\pi}3,\ \frac{4\pi}3$', rts(lambda v:2*cos(v)+1,[Q(2,3),Q(4,3)]))
P(r'Solve on $[0,2\pi)$: \; $\sqrt3\tan x-1=0$', r'$\frac\pi6,\ \frac{7\pi}6$', rts(lambda v:sqrt(3)*sin(v)-cos(v),[Q(1,6),Q(7,6)]))
P(r'Solve on $[0,2\pi)$: \; $\sin x=-0.6$. Round to the nearest hundredth.', r'3.79, 5.64', near(pi+asin(.6),3.79,.005) and near(2*pi-asin(.6),5.64,.005))
P(r'Find the general solution: \; $\sin x=-\dfrac{\sqrt3}2$', r'$\frac{4\pi}3+2k\pi$ or $\frac{5\pi}3+2k\pi$', rts(lambda v:sin(v)+sqrt(3)/2,[Q(4,3),Q(5,3)]))
P(r'Solve on $[0,2\pi)$: \; $2\cos^2x+\cos x-1=0$', r'$\frac\pi3,\ \pi,\ \frac{5\pi}3$', rts(lambda v:2*cos(v)**2+cos(v)-1,[Q(1,3),1,Q(5,3)]))
P(r'Solve on $[0,2\pi)$: \; $4\cos^2x=3$', r'$\frac\pi6,\ \frac{5\pi}6,\ \frac{7\pi}6,\ \frac{11\pi}6$', rts(lambda v:4*cos(v)**2-3,[Q(k,6) for k in (1,5,7,11)]))
P(r'Solve on $[0,2\pi)$: \; $2\sin x\cos x=\sqrt2\cos x$', r'$\frac\pi4,\ \frac\pi2,\ \frac{3\pi}4,\ \frac{3\pi}2$', rts(lambda v:cos(v)*(2*sin(v)-sqrt(2)),[Q(1,4),Q(1,2),Q(3,4),Q(3,2)]))
P(r'Solve on $[0,2\pi)$: \; $\cos2x=\sin x$', r'$\frac\pi6,\ \frac{5\pi}6,\ \frac{3\pi}2$', rts(lambda v:cos(2*v)-sin(v),[Q(1,6),Q(5,6),Q(3,2)]))
P(r'Solve on $[0,2\pi)$: \; $\sin2x=\dfrac{\sqrt3}2$', r'$\frac\pi6,\ \frac\pi3,\ \frac{7\pi}6,\ \frac{4\pi}3$', rts(lambda v:sin(2*v)-sqrt(3)/2,[Q(1,6),Q(1,3),Q(7,6),Q(4,3)]))
P(r'Solve on $[0,2\pi)$: \; $\cos3x=-1$', r'$\frac\pi3,\ \pi,\ \frac{5\pi}3$', rts(lambda v:cos(3*v)+1,[Q(1,3),1,Q(5,3)]))
M(r'Vera solved $\cos2x=1$ on $[0,2\pi)$: \; $2x=0$, so $x=0$. What is missing? Write all the solutions.', r'$2x$ makes two turns: $2x=0$ or $2\pi$. $x=0,\ \pi$', rts(lambda v:cos(2*v)-1,[0,1]))
W(r'A ball lands $R=128\sin2\theta$ feet away. It must land 64 feet away. Find both angles $\theta$ between $0\degree$ and $90\degree$.', r'$15\degree$ and $75\degree$', near(128*dg(sin,30),64) and near(128*dg(sin,150),64))
W(r'The height of a seat on a Ferris wheel is $h=65-60\cos\frac{\pi t}3$ feet after $t$ minutes. When is the seat first 35 feet high? When is it at the top for the first time?', r'after 1 minute; after 3 minutes', near(65-60*cos(pi/3),35) and near(65-60*cos(pi),125))
X(r'Solve on $[0,2\pi)$: $2\sin x+1=0$', r'$\frac{7\pi}6,\ \frac{11\pi}6$', rts(lambda v:2*sin(v)+1,[Q(7,6),Q(11,6)]))
X(r'Find the general solution: $\tan x=\frac{\sqrt3}3$', r'$\frac\pi6+k\pi$', near(tan(pi/6),sqrt(3)/3))
X(r'Solve on $[0,2\pi)$: $\sin2x=-1$', r'$\frac{3\pi}4,\ \frac{7\pi}4$', rts(lambda v:sin(2*v)+1,[Q(3,4),Q(7,4)]))
