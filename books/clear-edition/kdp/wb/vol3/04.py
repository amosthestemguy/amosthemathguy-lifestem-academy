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

T('04-023',split=3)
R(r'$y=a\sin(bx-c)+d$ or $y=a\cos(bx-c)+d$: amplitude $|a|$, period $\frac{2\pi}b$, phase shift $\frac cb$, midline $y=d$. To graph, cut one period into 4 equal steps and plot 5 points.')
F(r'Give the amplitude, period, phase shift, midline and range of $y=6\cos(4x-\pi)+2$.', [
 (r'\text{amplitude}=\blk,\quad \text{midline } y=\blk', r'$|a|$ and $d$'),
 (r'\text{period}=\dfrac{2\pi}{\blk}=\dfrac\pi2', r'Divide $2\pi$ by $b$.'),
 (r'\text{phase shift}=\pi\div4=\blk\text{ right}', r'Divide $c$ by $b$.'),
 (r'\text{range}=[-4,\ \blk\,]', r'$2-6$ and $2+6$')], ['6','2','4',r'$\frac\pi4$','8'])
P(r'Amplitude and period: $y=7\cos5x$', r'amplitude 7; period $\frac{2\pi}5$', pts(lambda v:7*cos(5*v),[(0,7),(Q(2,5),7),(Q(1,5),-7)]))
P(r'Amplitude and period: $y=-3\sin\dfrac x4$', r'amplitude 3; period $8\pi$', pts(lambda v:-3*sin(v/4),[(2,-3),(6,3),(8,0)]))
P(r'Midline and range: $y=2\cos x-5$', r'$y=-5$; $[-7,-3]$', (2-5,-2-5)==(-3,-7))
P(r'Phase shift: $y=\sin(5x-\pi)$', r'$\frac\pi5$ right', near(sin(5*pi/5-pi),0) and cos(0)>0)
P(r'Graph one period of $y=2\cos x$. List the 5 points.'+cen(tax(Q(1,2),0,4,-3,3)), r'$(0,2)$, $(\frac\pi2,0)$, $(\pi,-2)$, $(\frac{3\pi}2,0)$, $(2\pi,2)$', pts(lambda v:2*cos(v),[(0,2),(Q(1,2),0),(1,-2),(Q(3,2),0),(2,2)]))
P(r'Graph one period of $y=-3\sin2x$. List the 5 points.'+cen(tax(Q(1,4),0,4,-3,3)), r'$(0,0)$, $(\frac\pi4,-3)$, $(\frac\pi2,0)$, $(\frac{3\pi}4,3)$, $(\pi,0)$', pts(lambda v:-3*sin(2*v),[(0,0),(Q(1,4),-3),(Q(1,2),0),(Q(3,4),3),(1,0)]))
P(r'Amplitude, period, phase shift, midline and range: $y=4\cos(3x+\pi)-1$', r'4; $\frac{2\pi}3$; $\frac\pi3$ left; $y=-1$; $[-5,3]$', pts(lambda v:4*cos(3*v+pi)-1,[(Q(-1,3),3),(0,-5),(Q(1,3),3)]))
P(r'Write a sine function with amplitude 2, period $6\pi$ and midline $y=3$.', r'$y=2\sin\frac x3+3$', pts(lambda v:2*sin(v/3)+3,[(0,3),(Q(3,2),5),(Q(9,2),1),(6,3)]))
P(r'Write a sine function for the graph.'+cen(r'\begin{tikzpicture}\begin{axis}[ctc,width=6.4cm,height=3.9cm,xmin=-.4,xmax=8.8,ymin=-1.5,ymax=3.8,xtick={1,...,8},xticklabels={,2,,4,,6,,8},ytick={-1,1,2,3},every axis plot/.append style={black,thick}]\addplot[domain=0:8]{2*sin(90*x)+1};\end{axis}\end{tikzpicture}'), r'$y=2\sin\frac{\pi x}2+1$', [round(2*sin(pi*k/2)+1,6) for k in range(5)]==[1,3,1,-1,1])
P(r'A cosine wave has a maximum of 8 at $x=1$. The next minimum is 2 at $x=5$. Write its equation.', r'$y=3\cos\left(\frac\pi4(x-1)\right)+5$', near(3*cos(0)+5,8) and near(3*cos(pi/4*4)+5,2))
M(r'Lena says the phase shift of $y=\sin\left(2x-\frac\pi3\right)$ is $\frac\pi3$ right. What went wrong? Write the correct answer.', r'Divide $c$ by $b$: $\frac\pi3\div2=\frac\pi6$ right', near(sin(2*pi/6-pi/3),0))
W(r'Blood pressure for one person is $P=100+20\cos\frac{12\pi t}5$, with $t$ in seconds. Find the maximum and the minimum. Find the time for one heartbeat. How many beats is that per minute?', r'120 and 80; $\frac56$ second; 72 beats', Q(2)/Q(12,5)==Q(5,6) and 60/Q(5,6)==72)
W(r'In one city the hours of daylight are $D=12+3\sin\frac{2\pi(t-80)}{365}$ on day $t$ of the year. Find the longest day and the shortest day in hours. About which day of the year is longest?', r'15 hours; 9 hours; about day 171', near(80+365/4,171,.5) and (12+3,12-3)==(15,9))
X(r'Amplitude and period: $y=-8\sin6x$', r'8; $\frac\pi3$', Q(2,6)==Q(1,3))
X(r'Find the maximum and minimum of $y=6\cos2x-1$.', r'5 and $-7$', (6-1,-6-1)==(5,-7))
X(r'Phase shift: $y=\cos(3x+\pi)$', r'$\frac\pi3$ left', near(3*(-pi/3)+pi,0))

T('04-024',split=3)
R(r'Period: $\frac\pi b$ for tan and cot, $\frac{2\pi}b$ for sec and csc. Asymptotes: set the inside equal to $\frac\pi2+k\pi$ (tan, sec) or $k\pi$ (cot, csc). Solve for $x$. Here $k$ is any integer.')
F(r'Find the period and the asymptotes of $y=\tan\left(3x-\frac\pi4\right)$.', [
 (r'\text{period}=\dfrac{\pi}{\blk}', r'Tangent uses $\pi$, not $2\pi$.'),
 (r'3x-\dfrac\pi4=\blk+k\pi', r'Set the inside for tangent.'),
 (r'3x=\dfrac{3\pi}4+k\pi', r'Add $\frac\pi4$.'),
 (r'x=\blk+\dfrac{k\pi}3', r'Divide every term by 3.')], ['3',r'$\frac\pi2$',r'$\frac\pi4$'])
KK=range(-3,4)
P(r'Period: $y=\tan6x$', r'$\frac\pi6$', near(tan(6*(.1+pi/6)),tan(.6)))
P(r'Period: $y=\sec\dfrac x2$', r'$4\pi$', near(cos((.3+4*pi)/2),cos(.15)) and not near(cos((.3+2*pi)/2),cos(.15)))
P(r'Period and asymptotes: $y=\cot3x$', r'$\frac\pi3$; $x=\frac{k\pi}3$', zc(lambda k:sin(3*k*pi/3),KK))
P(r'Period and asymptotes: $y=\tan4x$', r'$\frac\pi4$; $x=\frac\pi8+\frac{k\pi}4$', zc(lambda k:cos(4*(pi/8+k*pi/4)),KK))
P(r'Period and asymptotes: $y=\tan\left(x+\dfrac\pi4\right)$', r'$\pi$; $x=\frac\pi4+k\pi$', zc(lambda k:cos(pi/4+k*pi+pi/4),KK))
P(r'Period and asymptotes: $y=\csc\dfrac x3$', r'$6\pi$; $x=3k\pi$', zc(lambda k:sin(3*k*pi/3),KK) and near(sin((1+6*pi)/3),sin(1/3)))
P(r'Range: $y=5\csc x+2$', r'$(-\infty,-3]\cup[7,\infty)$', (2-5,2+5)==(-3,7))
P(r'Period, asymptotes and range: $y=3\sec2x-1$', r'$\pi$; $x=\frac\pi4+\frac{k\pi}2$; $(-\infty,-4]\cup[2,\infty)$', zc(lambda k:cos(2*(pi/4+k*pi/2)),KK) and (-1-3,-1+3)==(-4,2))
P(r'Graph one period of $y=2\tan x$. Mark 3 points and 2 asymptotes.'+cen(tax(Q(1,4),-2,2,-3,3)), r'$(-\frac\pi4,-2)$, $(0,0)$, $(\frac\pi4,2)$; asymptotes $x=\pm\frac\pi2$', pts(lambda v:2*tan(v),[(Q(-1,4),-2),(0,0),(Q(1,4),2)]))
P(r'Write $y=a\tan bx$ with period $\dfrac\pi3$ that passes through $\left(\dfrac\pi{12},7\right)$.', r'$y=7\tan3x$', near(7*tan(3*pi/12),7))
M(r'Samir says the range of $y=3\sec x$ is $[-3,3]$. What went wrong? Write the correct answer.', r'That is the range of $3\cos x$. Secant is never between $-1$ and 1. $(-\infty,-3]\cup[3,\infty)$', all(abs(3/cos(v/10))>=3 for v in range(1,60)))
W(r'A lamp is 50 m from a long straight wall. It turns through angle $x$. The spot of light is $y=50\tan x$ meters along the wall. Find $y$ at $x=\frac\pi4$ and at $x=\frac\pi3$. What happens near $x=\frac\pi2$?', r'50 m; $50\sqrt3\approx86.6$ m; $y$ grows without end (an asymptote)', 50*sp.tan(sp.pi/3)==50*R2(3) and near(50*sqrt(3),86.6,.05))
W(r'An airplane is 3 km high. The angle of elevation from you to the airplane is $x$. Its distance from you along the ground is $d=3\cot x$. Find $d$ when $x=30\degree$. Which value does $d$ have when $x=90\degree$?', r'$3\sqrt3\approx5.2$ km; 0 km', 3*sp.cot(D_(30))==3*R2(3) and near(3*sqrt(3),5.2,.05) and sp.cot(sp.pi/2)==0)
X(r'Period: $y=\cot5x$', r'$\frac\pi5$', near(tan(5*(.1+pi/5)),tan(.5)))
X(r'Find the asymptotes: $y=\sec x$', r'$x=\frac\pi2+k\pi$', zc(lambda k:cos(pi/2+k*pi),KK))
X(r'Range: $y=6\sec x+4$', r'$(-\infty,-2]\cup[10,\infty)$', (4-6,4+6)==(-2,10))

T('04-025',split=3)
R(r'$\sin^{-1}x$ and $\tan^{-1}x$ give an angle from $-\frac\pi2$ to $\frac\pi2$. $\cos^{-1}x$ gives an angle from 0 to $\pi$. Negative input: Quadrant IV (a negative angle) for $\sin^{-1}$ and $\tan^{-1}$, Quadrant II for $\cos^{-1}$.')
F(r'Find $\tan\left(\sin^{-1}\dfrac8{17}\right)$.', [
 (r'\sin\theta=\dfrac8{17}', r'Opposite 8, hypotenuse 17.'),
 (r'\sqrt{17^2-\blk^2}=\sqrt{\blk}=\blk', r'Find the adjacent side.'),
 (r'\tan\theta=\dfrac8{\blk}', r'Opposite over adjacent.')], ['8','225','15','15'])
P(r'Find $\sin^{-1}1$.', r'$\frac\pi2$', sp.asin(1)==sp.pi/2)
P(r'Find $\cos^{-1}\dfrac{\sqrt2}2$.', r'$\frac\pi4$', sp.acos(R2(2)/2)==sp.pi/4)
P(r'Find $\tan^{-1}\sqrt3$.', r'$\frac\pi3$', sp.atan(R2(3))==sp.pi/3)
P(r'Find $\sin^{-1}\left(-\dfrac{\sqrt2}2\right)$.', r'$-\frac\pi4$', sp.asin(-R2(2)/2)==-sp.pi/4)
P(r'Find $\tan^{-1}\left(-\dfrac{\sqrt3}3\right)$.', r'$-\frac\pi6$', sp.atan(-R2(3)/3)==-sp.pi/6)
P(r'Find $\cos^{-1}\left(\cos\dfrac{4\pi}3\right)$.', r'$\frac{2\pi}3$', sp.acos(sp.cos(4*sp.pi/3))==2*sp.pi/3)
P(r'Find $\sin^{-1}\left(\sin\dfrac{7\pi}6\right)$.', r'$-\frac\pi6$', sp.asin(sp.sin(7*sp.pi/6))==-sp.pi/6)
P(r'Draw a triangle. Find $\sin\left(\cos^{-1}\dfrac8{17}\right)$.', r'$\frac{15}{17}$', same(sp.sin(sp.acos(Qx(8,17))),Qx(15,17)))
P(r'Draw a triangle. Find $\cos\left(\tan^{-1}\left(-\dfrac7{24}\right)\right)$.', r'$\frac{24}{25}$', same(sp.cos(sp.atan(-Qx(7,24))),Qx(24,25)))
P(r'Write $\sin\left(\tan^{-1}x\right)$ without trigonometric functions. $x>0$', r'$\frac x{\sqrt{x^2+1}}$', same(sp.sin(sp.atan(x)),x/R2(x**2+1)))
M(r'Bruno wrote: \; $\sin^{-1}\left(-\dfrac12\right)=\dfrac{7\pi}6$, because $\sin\dfrac{7\pi}6=-\dfrac12$. What went wrong? Write the correct answer.', r'$\frac{7\pi}6$ is not in $\left[-\frac\pi2,\frac\pi2\right]$. The answer is $-\frac\pi6$.', sp.asin(-Qx(1,2))==-sp.pi/6)
W(r'A road goes up 3 m for every 40 m along the ground. Find the angle the road makes with the ground, to one decimal place.', r'$\tan^{-1}\frac3{40}\approx4.3\degree$', near(atan(3/40)*180/pi,4.3,.05))
W(r'Rosa is 5.5 ft tall. Rosa’s shadow is 8 ft long. Find the angle of the sun above the ground, to one decimal place.', r'$\tan^{-1}\frac{5.5}8\approx34.5\degree$', near(atan(5.5/8)*180/pi,34.5,.05))
X(r'Find $\cos^{-1}\left(-\frac{\sqrt3}2\right)$.', r'$\frac{5\pi}6$', sp.acos(-R2(3)/2)==5*sp.pi/6)
X(r'Find $\tan^{-1}0$.', r'0', sp.atan(0)==0)
X(r'Find $\cos\left(\sin^{-1}\frac7{25}\right)$.', r'$\frac{24}{25}$', same(sp.cos(sp.asin(Qx(7,25))),Qx(24,25)))
