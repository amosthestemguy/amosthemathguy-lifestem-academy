from api import *
h_,k_,p_,u_=sp.symbols('h k p u')
r_=sp.Symbol('r')
D_=lambda e,v=x,n=1: sp.diff(e,v,n)
def same(a,b): return simplify(a-b)==0
def dd(e,ans,v=x): return same(D_(e,v),ans)           # ans is the derivative of e
def ii(e,ans,v=x): return same(D_(ans,v),e)           # ans is an integral of e
def di(e,a,b,v=x): return sp.integrate(e,(v,a,b))
def st(e,v=x): return sorted((s,e.subs(v,s),sp.sign(D_(e,v,2).subs(v,s))) for s in sp.solve(D_(e,v),v) if s.is_real)
def lim(e,v,a): return sp.limit(e,v,a)
def fp(e,ans): return same(sp.limit(sp.expand(e.subs(x,x+h_)-e)/h_,h_,0),ans)
half=Rational(1,2)
def fig(s): return r'\par\vspace{3pt}{\centering '+s+r'\par}'
def TK(b,o=''): return r'\begin{tikzpicture}[font=\footnotesize,line cap=round,line join=round,>=Stealth'+o+']'+b+r'\end{tikzpicture}'
def graph(f,a,b,x0,x1,y0,y1,sx=.5,sy=.25,xt=(),yt=(),shade=None,extra=''):
    """curve y=f(\\x) to scale, from x=a to x=b"""
    P=r'({\x*%s},{%s*(%s)})'%(sx,sy,f); s=''
    if shade: s+=r'\fill[black!18] (%.3f,0)--plot[domain=%s:%s,samples=60] %s--(%.3f,0)--cycle;'%(shade[0]*sx,shade[0],shade[1],P,shade[1]*sx)
    s+=r'\draw[->] (%.3f,0)--(%.3f,0) node[right]{\scriptsize$x$};\draw[->] (0,%.3f)--(0,%.3f) node[above]{\scriptsize$y$};'%(x0*sx,x1*sx,y0*sy,y1*sy)
    s+=r'\draw[semithick,domain=%s:%s,samples=80,smooth] plot %s;'%(a,b,P)
    for t in xt: s+=r'\draw (%.3f,.05)--(%.3f,-.05) node[below,font=\tiny,inner sep=1.5pt]{$%s$};'%(t*sx,t*sx,t)
    for t in yt: s+=r'\draw (.05,%.3f)--(-.05,%.3f) node[left,font=\tiny,inner sep=1.5pt]{$%s$};'%(t*sy,t*sy,t)
    return TK(s+extra)
DY=r'\dfrac{dy}{dx}'

T('13-01',split=3)
R(r'Gradient of a chord $=\dfrac{f(x+h)-f(x)}{h}$. From first principles: write $f(x+h)$; subtract $f(x)$; divide by $h$; let $h\to 0$. For a limit that gives $\frac00$, factorise and cancel first.')
F(r'Differentiate $y=5x^2$ from first principles.', [
 (r'5(x+h)^2=5x^2+\blk+5h^2', r'Write $f(x+h)$ and expand.'),
 (r'10xh+5h^2', r'Subtract $5x^2$.'),
 (r'10x+\blk', r'Divide by $h$.'),
 (r'\dfrac{dy}{dx}=\blk', r'Let $h\to 0$.')], ['$10xh$','$5h$','$10x$'])
P(r'Find $\displaystyle\lim_{x\to 3}(4x-5)$.', r'7', lim(4*x-5,x,3)==7)
P(r'Find $\displaystyle\lim_{x\to 6}\frac{x^2-36}{x-6}$.', r'12', lim((x**2-36)/(x-6),x,6)==12)
P(r'Find $\displaystyle\lim_{x\to 4}\frac{x^2-x-12}{x-4}$.', r'7', lim((x**2-x-12)/(x-4),x,4)==7)
P(r'Find $\displaystyle\lim_{h\to 0}\frac{9h+2h^2}{h}$.', r'9', lim((9*h_+2*h_**2)/h_,h_,0)==9)
P(r'Find the gradient of the chord $PQ$ of $y=x^2$.'+fig(graph(r'\x*\x',-1.2,3.25,-1.5,3.9,-.6,10.8,.55,.2,(1,3),(1,9),extra=r'\draw[dashed] (.55,.2)--(1.65,1.8);\fill (.55,.2) circle (1.3pt) node[right,inner sep=4pt,font=\scriptsize]{$P$};\fill (1.65,1.8) circle (1.3pt) node[right,font=\scriptsize]{$Q$};')), r'4', (9-1)/(3-1)==4)
P(r'(JAMB style) Find $\displaystyle\lim_{x\to 2}\frac{x^2+3x-10}{x-2}$.\wbopts{$0$}{$5$}{$7$}{$10$}', r'C (7)', lim((x**2+3*x-10)/(x-2),x,2)==7)
P(r'Find the gradient of the chord of $y=x^2$ from $x=3$ to $x=3+h$. What does it become when $h\to 0$?', r'$6+h$; 6', same(sp.cancel(((3+h_)**2-9)/h_),6+h_))
P(r'Differentiate $y=9x$ from first principles.', r'9', fp(9*x,9))
P(r'Differentiate $y=x^2-5x$ from first principles.', r'$2x-5$', fp(x**2-5*x,2*x-5))
P(r'(WAEC style) Differentiate $y=4x^2+3x$ from first principles. Hence find the gradient of the curve at $x=2$.', r'$8x+3$; 19', fp(4*x**2+3*x,8*x+3) and 8*2+3==19)
M(r'Lara wrote: $(x+h)^2=x^2+h^2$, so the gradient of $y=x^2$ is $\displaystyle\lim_{h\to 0}\frac{h^2}{h}=0$. What went wrong? Write the correct answer.', r'$(x+h)^2=x^2+2xh+h^2$. The middle term was left out. The gradient is $2x$.', fp(x**2,2*x))
W(r'A stone falls $s=5t^2$ metres in $t$ seconds. Find its average speed from $t=2$ to $t=2+h$. What does this become when $h\to 0$?', r'$20+5h$ m/s; 20 m/s', same(sp.cancel((5*(2+h_)**2-20)/h_),20+5*h_))
X(r'Find $\displaystyle\lim_{x\to 5}(x^2-20)$.', r'5', lim(x**2-20,x,5)==5)
X(r'Find the gradient of the chord of $y=x^2$ from $x=1$ to $x=6$.', r'7', (36-1)/5==7)
X(r'Differentiate $y=6x^2$ from first principles.', r'$12x$', fp(6*x**2,12*x))

T('13-02',split=3)
R(r'If $y=ax^n$, then $\dfrac{dy}{dx}=anx^{n-1}$: multiply by the power, then take 1 from the power. The derivative of a constant is 0. Remove brackets, and write roots and fractions as powers, before you start.')
F(r'Differentiate $y=3x^5-4x^2+7x-1$.', [
 (r'3x^5\to\blk', r'$3\times 5$, then take 1 from the power.'),
 (r'-4x^2\to\blk,\quad 7x\to\blk,\quad -1\to\blk', r'One term at a time'),
 (r'\dfrac{dy}{dx}=15x^4-8x+7', r'Put the terms together.')], ['$15x^4$','$-8x$','7','0'])
P(r'Differentiate $y=x^9$.', r'$9x^8$', dd(x**9,9*x**8))
P(r'Differentiate $y=-6x^3$.', r'$-18x^2$', dd(-6*x**3,-18*x**2))
P(r'Differentiate $y=5x^4-2x^3+x-8$.', r'$20x^3-6x^2+1$', dd(5*x**4-2*x**3+x-8,20*x**3-6*x**2+1))
P(r'Differentiate $y=\dfrac{x^6}{3}+\dfrac{x^2}{4}$.', r'$2x^5+\frac{x}{2}$', dd(x**6/3+x**2/4,2*x**5+x/2))
P(r'Differentiate $y=(x+6)(x-2)$.', r'$2x+4$', dd((x+6)*(x-2),2*x+4))
P(r'(JAMB style) If $y=(4x-1)^2$, find $\dfrac{dy}{dx}$.\wbopts{$8x-2$}{$16x-8$}{$32x-8$}{$32x+8$}', r'C ($32x-8$)', dd((4*x-1)**2,32*x-8))
P(r'Differentiate $y=\dfrac{8x^3-6x^2}{2x}$.', r'$8x-3$', dd((8*x**3-6*x**2)/(2*x),8*x-3))
P(r'Differentiate $y=\dfrac{5}{x^4}$.', r'$-\frac{20}{x^5}$', dd(5/x**4,-20/x**5))
P(r'$y=x^3-7x+2$. Find $\dfrac{dy}{dx}$ when $x=3$.', r'20', D_(x**3-7*x+2).subs(x,3)==20)
P(r'(WAEC style) $y=ax^2+bx$. $\dfrac{dy}{dx}=1$ when $x=1$ and $\dfrac{dy}{dx}=13$ when $x=3$. Find $a$ and $b$.', r'$a=3$, $b=-5$', solve([2*a_+b_-1,6*a_+b_-13],[a_,b_])=={a_:3,b_:-5})
M(r'Differentiate $y=\dfrac{4}{x^3}$. Ayo wrote: $4x^{-3}\to -12x^{-2}$. What went wrong? Write the correct answer.', r'Take 1 \textbf{from} the power: $-3-1=-4$. The answer is $-12x^{-4}=-\frac{12}{x^4}$', dd(4/x**3,-12/x**4))
W(r'The cost of $x$ chairs is $C=2x^2+300x+5000$ naira. Find $\dfrac{dC}{dx}$ when $x=25$. This is close to the cost of one more chair.', r'\naira 400', D_(2*x**2+300*x+5000).subs(x,25)==400)
W(r'The braking distance of a truck at $v$ m/s is $s=0.08v^2$ metres. Find $\dfrac{ds}{dv}$ when $v=20$.', r'3.2 (metres for each m/s)', same(D_(Rational(8,100)*x**2).subs(x,20),Rational(32,10)))
X(r'Differentiate $y=7x^4$.', r'$28x^3$', dd(7*x**4,28*x**3))
X(r'Differentiate $y=10\sqrt x$.', r'$\frac{5}{\sqrt x}$', near(float(D_(10*sp.sqrt(x)).subs(x,4)),5/2))
X(r'$f(x)=x^2-10x$. Find $x$ when $f\,\'(x)=0$.'.replace("\\'","'"), r'5', solve(2*x-10)==[5])

T('13-03',split=3)
R(r'The gradient at a point is the value of $\dfrac{dy}{dx}$ there. Tangent: $y-y_1=m(x-x_1)$. Normal: $y-y_1=-\dfrac1m(x-x_1)$. A tangent parallel to the $x$-axis has gradient 0.')
F(r'Find the equation of the tangent to $y=x^2-2x$ at the point where $x=4$.', [
 (r'y=16-8=\blk', r'Find $y$ first.'),
 (r'\dfrac{dy}{dx}=2x-2=\blk', r'Gradient at $x=4$'),
 (r'y-8=6(x-4)', r'$y-y_1=m(x-x_1)$'),
 (r'y=6x-\blk', r'Remove the brackets and collect.')], ['8','6','16'])
def tl(e,a): return expand(D_(e).subs(x,a)*(x-a)+e.subs(x,a))
def nl(e,a): return expand(-1/D_(e).subs(x,a)*(x-a)+e.subs(x,a))
P(r'Find the gradient of $y=x^2+7x$ at $x=2$.', r'11', D_(x**2+7*x).subs(x,2)==11)
P(r'Find the gradient of $y=x^3-6x$ at $x=-2$.', r'6', D_(x**3-6*x).subs(x,-2)==6)
P(r'At which point is the gradient of $y=x^2-5x+1$ equal to 3?', r'$(4,-3)$', solve(2*x-5-3)==[4] and 16-20+1==-3)
P(r'At which points is the tangent to $y=x^3-27x$ parallel to the $x$-axis?', r'$(3,-54)$ and $(-3,54)$', [s[:2] for s in st(x**3-27*x)]==[(-3,54),(3,-54)])
P(r'Find the equation of the tangent to $y=x^2$ at $P$.'+fig(graph(r'\x*\x',-2.9,2.9,-3.3,3.4,-1.6,9.6,.42,.19,(-1,2),(1,),extra=r'\draw[dashed] (.63,-.76)--(-1.26,.95);\fill (-.42,.19) circle (1.4pt) node[left,inner sep=5pt,font=\scriptsize]{$P(-1,1)$};')), r'$y=-2x-1$', same(tl(x**2,-1),-2*x-1))
P(r'(JAMB style) Find the gradient of the \textbf{normal} to $y=x^2-x$ at $x=3$.\wbopts{$-5$}{$-\frac15$}{$\frac15$}{$5$}', r'B ($-\frac15$)', -1/D_(x**2-x).subs(x,3)==Rational(-1,5))
P(r'Find the equation of the tangent to $y=x^3-x$ at the point where $x=2$.', r'$y=11x-16$', same(tl(x**3-x,2),11*x-16))
P(r'Find the equation of the normal to $y=x^2+x$ at $(1,2)$.', r'$x+3y=7$', same(nl(x**2+x,1),(7-x)/3))
P(r'The gradient of $y=ax^2+3x$ at $x=2$ is 23. Find $a$.', r'$a=5$', solve(4*a_+3-23)==[5])
P(r'(WAEC style) A curve is $y=x^2-4x-5$. Find the equations of the tangent and the normal at $(5,0)$.', r'$y=6x-30$; $x+6y=5$', same(tl(x**2-4*x-5,5),6*x-30) and same(nl(x**2-4*x-5,5),(5-x)/6))
M(r'Find the gradient of $y=x^2-3x$ at the point $(5,10)$. Obi wrote: $2(10)-3=17$. What went wrong? Write the correct gradient.', r'Obi put in the $y$-value. Put in the $x$-value: $2(5)-3=7$', D_(x**2-3*x).subs(x,5)==7)
W(r'A water slide has the shape $y=\frac14x^2-3x+9$ metres for $0\le x\le 6$. Find the gradient of the slide at the top ($x=0$) and at the bottom ($x=6$).', r'$-3$ and 0', [D_(x**2/4-3*x+9).subs(x,v) for v in (0,6)]==[-3,0])
X(r'Find the gradient of $y=4x^2-9x$ at $x=1$.', r'$-1$', D_(4*x**2-9*x).subs(x,1)==-1)
X(r'A tangent has gradient 4. Find the gradient of the normal.', r'$-\frac14$', Q(-1,4)*4==-1)
X(r'Find the equation of the tangent to $y=x^2$ at $(5,25)$.', r'$y=10x-25$', same(tl(x**2,5),10*x-25))

T('13-04',split=3)
R(r'Velocity $v=\dfrac{ds}{dt}$. \; Acceleration $a=\dfrac{dv}{dt}$. \; At rest, or at the greatest height, $v=0$. Here $s$ and $h$ are in metres and $t$ is in seconds. A negative rate means the quantity is going down.')
F(r'$s=t^3-3t^2+4t$. Find the velocity and the acceleration at $t=3$.', [
 (r'v=3t^2-6t+4', r'Differentiate $s$.'),
 (r'v=27-18+4=\blk\text{ m/s}', r'Put $t=3$.'),
 (r'a=\blk-6', r'Differentiate $v$.'),
 (r'a=18-6=\blk\text{ m/s}^2', r'Put $t=3$.')], ['13','$6t$','12'])
t=t_
def va(s,v): return (D_(s,t).subs(t,v),D_(s,t,2).subs(t,v))
P(r'$s=6t^2$. Find $v$ at $t=2$.', r'24 m/s', va(6*t**2,2)[0]==24)
P(r'$s=t^2+9t$. Find $v$ at $t=5$.', r'19 m/s', va(t**2+9*t,5)[0]==19)
P(r'$s=2t^3-t^2$. Find $v$ and $a$ at $t=2$.', r'20 m/s; 22 m/s$^2$', va(2*t**3-t**2,2)==(20,22))
P(r'$A=\pi r^2$. Find $\dfrac{dA}{dr}$ when $r=8$ cm.', r'$16\pi$ cm$^2$ per cm', 2*8==16)
P(r'$s=t^2-14t+20$. When is the particle at rest?', r'7 s', solve(2*t-14)==[7])
P(r'(JAMB style) $s=t^3-4t^2+1$. Find the acceleration at $t=3$.\wbopts{3 m/s$^2$}{8 m/s$^2$}{10 m/s$^2$}{18 m/s$^2$}', r'C (10 m/s$^2$)', va(t**3-4*t**2+1,3)[1]==10)
P(r'$s=t^3-12t^2+36t$. At what times is the particle at rest?', r'2 s and 6 s', solve(D_(t**3-12*t**2+36*t,t))==[2,6])
P(r'A tank holds $V=300-20t+t^2$ litres after $t$ minutes ($0\le t\le 10$). How fast is it emptying at $t=4$?', r'12 litres per minute', D_(300-20*t+t**2,t).subs(t,4)==-12)
P(r'A ball is thrown up. Its height is $h=40t-5t^2$. Find its greatest height, and its velocity when it lands.', r'80 m; $-40$ m/s', (40*4-5*16,40-10*8)==(80,-40) and solve(40-10*t)==[4])
P(r'(WAEC style) A particle moves so that $s=2t^3-9t^2+12t$. Find (a)~the times when it is at rest, (b)~its acceleration at each of these times.', r'(a) 1 s and 2 s (b) $-6$ m/s$^2$ and 6 m/s$^2$', solve(D_(2*t**3-9*t**2+12*t,t))==[1,2] and [va(2*t**3-9*t**2+12*t,v)[1] for v in (1,2)]==[-6,6])
M(r'$s=t^3-12t$. When is the particle at rest? Kemi wrote: $t^3-12t=0$, so $t=0$ or $t=\sqrt{12}$. What went wrong? Write the correct time.', r'At rest means $v=0$, not $s=0$. $3t^2-12=0$, so $t=2$ s', D_(t**3-12*t,t).subs(t,2)==0)
W(r'A bus brakes. Its distance after $t$ seconds is $s=20t-2t^2$ metres. How long does it take to stop? How far does it travel?', r'5 s; 50 m', solve(20-4*t)==[5] and 100-50==50)
W(r'The number of people with malaria in a town is $N=50+24t-2t^2$ after $t$ weeks. How fast is $N$ changing at $t=8$? Is it going up or down?', r'$-8$ people per week; down', D_(50+24*t-2*t**2,t).subs(t,8)==-8)
X(r'$s=3t^2+t$. Find $v$ at $t=4$.', r'25 m/s', va(3*t**2+t,4)[0]==25)
X(r'$v=t^2-8t$ m/s. When is the acceleration zero?', r'4 s', solve(2*t-8)==[4])
X(r'$V=x^3$. Find $\dfrac{dV}{dx}$ when $x=5$.', r'75', D_(x**3).subs(x,5)==75)

T('13-05',split=3)
R(r'Stationary point: solve $\dfrac{dy}{dx}=0$. Use the curve to find $y$. Then find $\dfrac{d^2y}{dx^2}$: \textbf{negative} means maximum, \textbf{positive} means minimum. On an interval, always test the two ends.')
F(r'Find the stationary point of $y=x^2-10x+7$ and its nature.', [
 (r'2x-10=0,\quad x=\blk', r'The tangent is flat.'),
 (r'y=25-50+7=\blk', r'Put $x=5$ in the curve.'),
 (r'\dfrac{d^2y}{dx^2}=\blk', r'Positive or negative?'),
 (r'\blkl\text{ at }(5,-18)', r'Write maximum or minimum.')], ['5','$-18$','2','Minimum'])
P(r'Find the stationary point of $y=x^2+8x+3$ and its nature.', r'$(-4,-13)$, minimum', st(x**2+8*x+3)==[(-4,-13,1)])
P(r'Find the stationary point of $y=12x-x^2$ and its nature.', r'$(6,36)$, maximum', st(12*x-x**2)==[(6,36,-1)])
P(r'Find the stationary point of $y=5-6x-3x^2$ and its nature.', r'$(-1,8)$, maximum', st(5-6*x-3*x**2)==[(-1,8,-1)])
P(r'(JAMB style) Find the minimum value of $y=x^2-6x+14$.\wbopts{$3$}{$5$}{$9$}{$14$}', r'B (5)', st(x**2-6*x+14)==[(3,5,1)])
P(r'The curve is $y=x^3-3x^2+2$. Find the points $A$ and $B$.'+fig(graph(r'\x^3-3*\x*\x+2',-1.05,3.1,-1.6,3.9,-2.7,3.4,.7,.36,(),(),extra=r'\fill (0,.72) circle (1.4pt) node[above right,inner sep=2pt,font=\scriptsize]{$A$};\fill (1.4,-.72) circle (1.4pt) node[below,inner sep=3pt,font=\scriptsize]{$B$};')), r'$A(0,2)$, $B(2,-2)$', [s[:2] for s in st(x**3-3*x**2+2)]==[(0,2),(2,-2)])
P(r'Find the stationary points of $y=x^3-27x+10$ and their nature.', r'$(3,-44)$ minimum; $(-3,64)$ maximum', st(x**3-27*x+10)==[(-3,64,-1),(3,-44,1)])
P(r'Find the stationary points of $y=x+\dfrac{9}{x}$ and their nature.', r'$(3,6)$ minimum; $(-3,-6)$ maximum', st(x+9/x)==[(-3,-6,-1),(3,6,1)])
P(r'Find the greatest and least values of $y=x^2-6x+4$ for $0\le x\le 5$.', r'4 and $-5$', max(4,25-30+4,9-18+4)==4 and min(4,-1,-5)==-5)
P(r'$y=ax^2+bx$ has a minimum at $(2,-12)$. Find $a$ and $b$.', r'$a=3$, $b=-12$', solve([4*a_+b_,4*a_+2*b_+12],[a_,b_])=={a_:3,b_:-12})
P(r'(WAEC style) Find the maximum and minimum points of $y=x^3-6x^2-15x+20$.', r'Maximum $(-1,28)$, minimum $(5,-80)$', st(x**3-6*x**2-15*x+20)==[(-1,28,-1),(5,-80,1)])
M(r'Find the greatest value of $y=10x-x^2$. Dami wrote: $10-2x=0$, so the greatest value is 5. What went wrong? Write the correct answer.', r'5 is the value of $x$. Put it in the curve: $y=50-25=25$', st(10*x-x**2)==[(5,25,-1)])
W(r'An arch of a bridge has the shape $y=8x-\frac12x^2$ metres, where $x$ is the distance from one end. How high is the arch at its highest point?', r'32 m', st(8*x-x**2/2)==[(8,32,-1)])
X(r'Find the stationary point of $y=x^2-2x+6$.', r'$(1,5)$', st(x**2-2*x+6)==[(1,5,1)])
X(r'Find the greatest value of $y=4x-x^2$.', r'4', st(4*x-x**2)==[(2,4,-1)])
X(r'$y=x^3-6x^2$. Find $\dfrac{d^2y}{dx^2}$ when $x=4$.', r'12', D_(x**3-6*x**2,x,2).subs(x,4)==12)

T('13-06',split=3)
R(r'1.~Name the unknown $x$. Write the quantity you want as a formula in $x$ only. \; 2.~Differentiate and solve $=0$. \; 3.~Check: maximum or minimum? \; 4.~Answer the question that was asked.')
F(r'Two numbers add up to 18. Find the greatest product they can have.', [
 (r'P=x(18-x)=\blk-x^2', r'The numbers are $x$ and $18-x$.'),
 (r'18-2x=0,\quad x=\blk', r'Differentiate and solve.'),
 (r'\tfrac{d^2P}{dx^2}=-2', r'Negative: maximum'),
 (r'P=9\times 9=\blk', r'The question asks for the product.')], ['$18x$','9','81'])
P(r'Two numbers add up to 30. Find the greatest product they can have.', r'225', st(30*x-x**2)==[(15,225,-1)])
P(r'Two positive numbers have product 49. Find the least sum they can have.', r'14', st(x+49/x)[-1]==(7,14,1))
P(r'A rectangle has perimeter 52 cm. Find its greatest area.', r'169 cm$^2$', st(26*x-x**2)==[(13,169,-1)])
P(r'A pen has a wall on one side and 100 m of fence for the other three. Find $x$ for the greatest area, and that area.'+fig(TK(r'\fill[black!30] (-.3,0) rectangle (2.8,.12);\draw[semithick] (0,0)--(0,-1.25)--(2.5,-1.25)--(2.5,0);\node[left] at (0,-.62){$x$};\node[right] at (2.5,-.62){$x$};\node[above] at (1.25,.1){\scriptsize wall};')), r'25 m; 1,250 m$^2$', st(x*(100-2*x))==[(25,1250,-1)])
P(r'(JAMB style) The sum of two numbers is 16. Find the greatest value of their product.\wbopts{16}{32}{64}{256}', r'C (64)', st(16*x-x**2)==[(8,64,-1)])
P(r'The profit from $x$ bags is $P=800x-20x^2$ naira. Find the greatest profit.', r'\naira 8,000', st(800*x-20*x**2)==[(20,8000,-1)])
P(r'A garden has a wall on one side and area 72 m$^2$. Find the least length of fence for the other three sides.', r'24 m', st(2*x+72/x)[-1]==(6,24,1))
P(r'An open box has a square base and volume 256 cm$^3$. Find the least area of card needed.', r'192 cm$^2$', st(x**2+1024/x)==[(8,192,1)])
P(r'(WAEC style) Equal squares of side $x$ cm are cut from the corners of a 24 cm by 24 cm card. The sides are folded up to make an open box. (a)~Show that $V=576x-96x^2+4x^3$. (b)~Find the greatest volume.', r'(a) $V=x(24-2x)^2$. Expand. (b) 1,024 cm$^3$, when $x=4$', same(x*(24-2*x)**2,576*x-96*x**2+4*x**3) and st(x*(24-2*x)**2)[0]==(4,1024,-1))
P(r'A closed cylinder holds $128\pi$ cm$^3$. Find the radius and height that use the least metal.', r'$r=4$ cm, $h=8$ cm', [s for s in st(2*x**2+256/x)]==[(4,96,1)] and 128/16==8)
M(r'A rectangle has perimeter 20 cm. Funmi wrote: $A=xy$, so $\frac{dA}{dx}=y=0$. What went wrong? Find the greatest area.', r'$y$ is not a constant: it changes with $x$. $y=10-x$, so $A=10x-x^2$. Greatest area: 25 cm$^2$', st(10*x-x**2)==[(5,25,-1)])
W(r'At \naira 300 a shop sells 60 loaves a day. Each \naira 10 off the price sells 4 more loaves. What price brings in the most money?', r'\naira 225', solve(D_((300-10*x)*(60+4*x)))==[Rational(15,2)] and 300-75==225)
X(r'Two numbers add up to 8. Find their greatest product.', r'16', st(8*x-x**2)==[(4,16,-1)])
X(r'Two positive numbers have product 81. Find their least sum.', r'18', st(x+81/x)[-1]==(9,18,1))
X(r'A ball has height $h=1+20t-5t^2$ metres. Find its greatest height.', r'21 m', st(1+20*t-5*t**2,t)==[(2,21,-1)])

T('13-07',split=3)
R(r'$\displaystyle\int ax^n\,dx=\frac{ax^{n+1}}{n+1}+c$ (when $n$ is not $-1$): add 1 to the power, then divide by the new power. Always write $+\,c$. One known point is enough to find $c$. Check by differentiating.')
F(r'$\dfrac{dy}{dx}=6x^2+2$. The curve passes through $(1,9)$. Find its equation.', [
 (r'y=\blk+2x+c', r'Integrate each term.'),
 (r'9=2+2+c,\quad c=\blk', r'Put in $x=1$, $y=9$.'),
 (r'y=2x^3+2x+5', r'Check: differentiate it.')], ['$2x^3$','5'])
P(r'Find $\displaystyle\int x^5\,dx$.', r'$\frac{x^6}{6}+c$', ii(x**5,x**6/6))
P(r'Find $\displaystyle\int 12x^3\,dx$.', r'$3x^4+c$', ii(12*x**3,3*x**4))
P(r'Find $\displaystyle\int(9x^2-4x+6)\,dx$.', r'$3x^3-2x^2+6x+c$', ii(9*x**2-4*x+6,3*x**3-2*x**2+6*x))
P(r'Find $\displaystyle\int(x+4)(x-1)\,dx$.', r'$\frac{x^3}{3}+\frac{3x^2}{2}-4x+c$', ii((x+4)*(x-1),x**3/3+3*x**2/2-4*x))
P(r'Find $\displaystyle\int\frac{10}{x^2}\,dx$.', r'$-\frac{10}{x}+c$', ii(10/x**2,-10/x))
P(r'(JAMB style) Find $\displaystyle\int(4x-5)\,dx$.\wbopts{$4+c$}{$2x^2-5+c$}{$2x^2-5x+c$}{$4x^2-5x+c$}', r'C ($2x^2-5x+c$)', ii(4*x-5,2*x**2-5*x))
P(r'Find $\displaystyle\int\frac{x^4-3x^3}{x^2}\,dx$.', r'$\frac{x^3}{3}-\frac{3x^2}{2}+c$', ii((x**4-3*x**3)/x**2,x**3/3-3*x**2/2))
P(r'$\dfrac{dy}{dx}=8x$ and $y=7$ when $x=1$. Find $y$.', r'$y=4x^2+3$', ii(8*x,4*x**2+3) and 4+3==7)
P(r'$\dfrac{dy}{dx}=3x^2-2x$ and $y=6$ when $x=2$. Find $y$ when $x=4$.', r'50', 6+di(3*x**2-2*x,2,4)==50)
P(r'(WAEC style) The gradient of a curve is $kx-12$. The curve has a stationary point at $(2,-5)$. Find $k$ and the equation of the curve.', r'$k=6$; $y=3x^2-12x+7$', solve(2*k_-12)==[6] and ii(6*x-12,3*x**2-12*x+7) and 12-24+7==-5)
M(r'Femi wrote: $\displaystyle\int 6x^2\,dx=12x+c$. What went wrong? Write the correct answer.', r'Femi differentiated. Add 1 to the power and divide by 3: $2x^3+c$', ii(6*x**2,2*x**3))
W(r'A motorcycle starts from rest at a traffic light. Its velocity is $v=3t^2$ m/s for the first 3 seconds. How far has it gone after 2 seconds?', r'8 m', di(3*t**2,0,2,t)==8)
W(r'Water flows into an empty tank at $\dfrac{dV}{dt}=6t+20$ litres per minute. How much water is in the tank after 5 minutes?', r'175 litres', di(6*t+20,0,5,t)==175)
X(r'Find $\displaystyle\int 7\,dx$.', r'$7x+c$', ii(sp.Integer(7),7*x))
X(r'Find $\displaystyle\int(2x+9)\,dx$.', r'$x^2+9x+c$', ii(2*x+9,x**2+9*x))
X(r'$\dfrac{dy}{dx}=2x$ and $y=10$ when $x=3$. Find $y$.', r'$y=x^2+1$', 9+1==10 and ii(2*x,x**2+1))

T('13-08',split=3)
R(r'$\displaystyle\int_a^b f(x)\,dx=\Big[F(x)\Big]_a^b=F(b)-F(a)$. There is no $c$. Above the $x$-axis this is the area under the curve. Below the axis the integral is negative: drop the sign for the area. If the curve crosses the axis, take each side alone.')
F(r'Evaluate $\displaystyle\int_1^4(2x+3)\,dx$.', [
 (r'\Big[x^2+\blk\Big]_1^4', r'Integrate. Write the limits outside.'),
 (r'=(16+12)-(1+3)', r'Top limit first, then the bottom limit'),
 (r'=\blk-\blk=\blk', r'Subtract.')], ['$3x$','28','4','24'])
P(r'Evaluate $\displaystyle\int_0^5 2x\,dx$.', r'25', di(2*x,0,5)==25)
P(r'Evaluate $\displaystyle\int_1^3 3x^2\,dx$.', r'26', di(3*x**2,1,3)==26)
P(r'Evaluate $\displaystyle\int_{-2}^{1}(4x+1)\,dx$.', r'$-3$', di(4*x+1,-2,1)==-3)
P(r'Evaluate $\displaystyle\int_1^4\frac{8}{x^2}\,dx$.', r'6', di(8/x**2,1,4)==6)
P(r'Find the shaded area.'+fig(graph(r'\x*\x+2',-1.6,3.2,-1.9,4,-1.6,13,.55,.14,(3,),(2,11),(0,3),r'\draw (1.65,0)--(1.65,1.54);\node[left,font=\scriptsize] at (1.55,1.5){$y=x^2+2$};')), r'15 square units', di(x**2+2,0,3)==15)
P(r'(JAMB style) Evaluate $\displaystyle\int_0^2(6x^2-2x)\,dx$.\wbopts{$8$}{$12$}{$16$}{$20$}', r'B (12)', di(6*x**2-2*x,0,2)==12)
P(r'Find the area enclosed by $y=x^2-6x$ and the $x$-axis.'+fig(graph(r'\x*\x-6*\x',-.6,6.6,-1.1,7.4,-10,5.2,.36,.12,(6,),(),(0,6))), r'36 square units', di(x**2-6*x,0,6)==-36)
P(r'Find the area enclosed by $y=16-x^2$ and the $x$-axis.', r'$\frac{256}{3}$ square units', di(16-x**2,-4,4)==Rational(256,3))
P(r'$\displaystyle\int_0^k 4x\,dx=50$ and $k>0$. Find $k$.', r'$k=5$', di(4*x,0,5)==50)
P(r'(WAEC style) The curve $y=(x-2)(8-x)$ meets the $x$-axis at $P$ and $Q$. Find (a)~the coordinates of $P$ and $Q$, (b)~the area enclosed by the curve and the $x$-axis.', r'(a) $(2,0)$ and $(8,0)$ (b) 36 square units', di((x-2)*(8-x),2,8)==36)
M(r'Find the total area between $y=x-3$ and the $x$-axis from $x=0$ to $x=6$. Nura wrote: $\Big[\frac{x^2}2-3x\Big]_0^6=0$. What went wrong? Write the correct area.', r'The line crosses the axis at 3. Take each side alone: $4.5+4.5=9$ square units', di(x-3,0,6)==0 and -di(x-3,0,3)+di(x-3,3,6)==9)
W(r'The velocity of a train is $v=18t-t^2$ m/s for the first 9 seconds. How far does it travel in this time?', r'486 m', di(18*t-t**2,0,9,t)==486)
X(r'Evaluate $\displaystyle\int_3^7 5\,dx$.', r'20', di(sp.Integer(5),3,7)==20)
X(r'Evaluate $\displaystyle\int_0^1 10x^4\,dx$.', r'2', di(10*x**4,0,1)==2)
X(r'Find the area under $y=2x+1$ from $x=0$ to $x=4$.', r'20 square units', di(2*x+1,0,4)==20)

T('13-09',split=3)
R(r'Chain: $\dfrac{dy}{dx}=\dfrac{dy}{du}\times\dfrac{du}{dx}$. \; Product: $u\dfrac{dv}{dx}+v\dfrac{du}{dx}$. \; Quotient: $\left(v\dfrac{du}{dx}-u\dfrac{dv}{dx}\right)\div v^2$. \; $\dfrac{d}{dx}\sin kx=k\cos kx$, \; $\dfrac{d}{dx}\cos kx=-k\sin kx$.')
F(r'Differentiate $y=(4x-3)^6$.', [
 (r'u=4x-3,\quad y=u^6', r'Give the inside a name.'),
 (r'\dfrac{du}{dx}=\blk,\quad\dfrac{dy}{du}=\blk', r'Differentiate each part.'),
 (r'\dfrac{dy}{dx}=\blk\,(4x-3)^5', r'Multiply. Put $4x-3$ back for $u$.')], ['4','$6u^5$','24'])
sx,cx=sp.sin,sp.cos
P(r'Differentiate $y=(x-7)^5$.', r'$5(x-7)^4$', dd((x-7)**5,5*(x-7)**4))
P(r'Differentiate $y=(x^2+3)^6$.', r'$12x(x^2+3)^5$', dd((x**2+3)**6,12*x*(x**2+3)**5))
P(r'Differentiate $y=\sqrt{6x+1}$. Find its value at $x=4$.', r'$\frac{3}{\sqrt{6x+1}}$; $\frac35$', D_(sp.sqrt(6*x+1)).subs(x,4)==Rational(3,5))
P(r'Differentiate $y=x(x-2)^3$.', r'$(x-2)^2(4x-2)$', dd(x*(x-2)**3,(x-2)**2*(4*x-2)))
P(r'Differentiate $y=\dfrac{x}{x+5}$.', r'$\frac{5}{(x+5)^2}$', dd(x/(x+5),5/(x+5)**2))
P(r'(JAMB style) If $y=\cos 6x$, find $\dfrac{dy}{dx}$.\wbopts{$-6\sin 6x$}{$-\sin 6x$}{$6\sin 6x$}{$6\cos 6x$}', r'A ($-6\sin 6x$)', dd(cx(6*x),-6*sx(6*x)))
P(r'Differentiate $y=3\sin x+\cos 2x$.', r'$3\cos x-2\sin 2x$', dd(3*sx(x)+cx(2*x),3*cx(x)-2*sx(2*x)))
P(r'Differentiate $y=x\sin x$.', r'$x\cos x+\sin x$', dd(x*sx(x),x*cx(x)+sx(x)))
P(r'Find $\displaystyle\int 8\cos 4x\,dx$.', r'$2\sin 4x+c$', ii(8*cx(4*x),2*sx(4*x)))
P(r'(JAMB style) Find the gradient of $y=(3x-5)^4$ at $x=2$.\wbopts{$4$}{$12$}{$27$}{$108$}', r'B (12)', D_((3*x-5)**4).subs(x,2)==12)
M(r'Gift wrote: if $y=(5x+1)^3$, then $\dfrac{dy}{dx}=3(5x+1)^2$. What went wrong? Write the correct answer.', r'Multiply by the derivative of the inside, 5: $15(5x+1)^2$', dd((5*x+1)**3,15*(5*x+1)**2))
W(r'The height of the sea at a port is $h=3+2\sin t$ metres, where $t$ is in radians. Find $\dfrac{dh}{dt}$. How fast is the sea rising when $t=0$?', r'$2\cos t$; 2 metres for each unit of $t$', dd(3+2*sx(t),2*cx(t),t) and (2*cx(t)).subs(t,0)==2)
X(r'Differentiate $y=(2x+5)^4$.', r'$8(2x+5)^3$', dd((2*x+5)**4,8*(2*x+5)**3))
X(r'Differentiate $y=\sin 7x$.', r'$7\cos 7x$', dd(sx(7*x),7*cx(7*x)))
X(r'Find $\displaystyle\int 5\sin x\,dx$.', r'$-5\cos x+c$', ii(5*sx(x),-5*cx(x)))
