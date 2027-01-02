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
def div(p,d): return sp.div(sp.expand(p),d,x)
def ends(p):
    p=sp.Poly(sp.expand(p),x); g=p.LC()>0; return ('down' if (g==(p.degree()%2==1)) else 'up','up' if g else 'down')

T('01-001',split=3)
R(r'$i^2=-1$. Change $\sqrt{-n}$ to $i\sqrt n$ \textbf{first}. To divide, multiply the top and the bottom by the conjugate of the bottom.')
F(r'Write $\dfrac{7+i}{1+2i}$ in $a+bi$ form.', [
 (r'\dfrac{7+i}{1+2i}\cdot\dfrac{1-2i}{\blk-\blk\, i}', r'Multiply by the conjugate of the bottom.'),
 (r'=\dfrac{7-14i+i-2i^2}{1^2+2^2}', r'Bottom: $a^2+b^2$.'),
 (r'=\dfrac{\blk-13i}{\blk}', r'Replace $i^2$ with $-1$. Then $7+2=9$.'),
 (r'=\dfrac95-\blk\, i', r'Divide each part by 5.')], ['1','2','9','5',r'$\frac{13}{5}$'])
P(r'Simplify: $\sqrt{-64}$', r'$8i$', (8*I)**2==-64)
P(r'Simplify: $\sqrt{-75}$', r'$5i\sqrt3$', same(R2(-75),5*I*R2(3)))
P(r'Simplify: $\sqrt{-3}\cdot\sqrt{-12}$', r'$-6$', same(R2(-3)*R2(-12),-6))
P(r'Simplify: $i^{39}$', r'$-i$', I**39==-I)
P(r'Add: $(4-7i)+(-9+2i)$', r'$-5-5i$', same(4-7*I-9+2*I,-5-5*I))
P(r'Subtract: $(3-2i)-(8-6i)$', r'$-5+4i$', same(3-2*I-(8-6*I),-5+4*I))
P(r'Multiply: $(5+2i)(1-3i)$', r'$11-13i$', same(expand((5+2*I)*(1-3*I)),11-13*I))
P(r'Write in $a+bi$ form: $\dfrac{2+i}{3-i}$', r'$\frac12+\frac12i$', same((2+I)/(3-I),Qx(1,2)+I/2))
P(r'Solve: $x^2+20=0$', r'$x=\pm2i\sqrt5$', zer(x**2+20)=={2*I*R2(5),-2*I*R2(5)})
P(r'Solve: $x^2-8x+25=0$', r'$x=4\pm3i$', zer(x**2-8*x+25)=={4+3*I,4-3*I})
M(r'Lucia multiplied like this: \; $(3+2i)(1+4i)=3+12i+2i+8i^2=11+14i$. What went wrong? Write the correct answer.', r'Lucia replaced $i^2$ with 1. $8i^2=-8$, so the answer is $-5+14i$.', same(expand((3+2*I)*(1+4*I)),-5+14*I) and 3+8==11)
W(r'In 1545 Girolamo Cardano asked for two numbers with sum 10 and product 40. Cardano found $5+\sqrt{-15}$ and $5-\sqrt{-15}$. Write them with $i$. Then add them and multiply them to check.', r'$5+i\sqrt{15}$ and $5-i\sqrt{15}$; sum 10; product $25+15=40$', same(expand((5+I*R2(15))*(5-I*R2(15))),40) and zer(x**2-10*x+40)=={5+I*R2(15),5-I*R2(15)})
W(r'In an alternating-current circuit, voltage = current $\times$ impedance. The current is $2+3i$ amperes. The impedance is $4-i$ ohms. Find the voltage.', r'$11+10i$ volts', same(expand((2+3*I)*(4-I)),11+10*I))
X(r'Multiply: $(2-5i)(1+i)$', r'$7-3i$', same(expand((2-5*I)*(1+I)),7-3*I))
X(r'Simplify $\sqrt{-50}$ with $i$.', r'$5i\sqrt2$', same(R2(-50),5*I*R2(2)))
X(r'Solve with complex numbers: $x^2+2x+10=0$', r'$x=-1\pm3i$', zer(x**2+2*x+10)=={-1+3*I,-1-3*I})

T('01-002',split=3)
R(r'$f(x)=a(x-h)^2+k$ has vertex $(h,k)$ and axis $x=h$. For $f(x)=ax^2+bx+c$, the vertex is at $x=-\dfrac{b}{2a}$. If $a>0$ it opens up. If $a<0$ it opens down.')
F(r'Write $f(x)=2x^2+20x+41$ in vertex form.', [
 (r'2(x^2+\blk x)+41', r'Factor 2 out of the $x$ terms only.'),
 (r'=2(x^2+10x+\blk-25)+41', r'Half of 10 is 5. Square it. Add it and subtract it.'),
 (r'=2(x+5)^2-\blk+41', r'$2\cdot(-25)$ comes out.'),
 (r'=2(x+5)^2-\blk', r'The vertex is $(-5,-9)$.')], ['10','25','50','9'])
def vf(p,a,h,k): return same(expand(p),expand(a*(x-h)**2+k))
P(r'Find the vertex: \; $f(x)=(x-6)^2-2$', r'$(6,-2)$', zer(sp.diff((x-6)**2-2,x))=={6})
P(r'Find the vertex and the axis: \; $f(x)=-3(x+5)^2+8$', r'$(-5,8)$; $x=-5$', zer(sp.diff(-3*(x+5)**2+8,x))=={-5})
P(r'Find the maximum value and the $y$-intercept: \; \mbox{$f(x)=-(x-2)^2+9$}', r'maximum 9; $(0,5)$', (-(x-2)**2+9).subs(x,0)==5 and (-(x-2)**2+9).subs(x,2)==9)
P(r'Write in vertex form: \; $f(x)=x^2-4x+9$', r'$(x-2)^2+5$', vf(x**2-4*x+9,1,2,5))
P(r'Graph $f(x)=(x+2)^2-4$. Mark the vertex and the $x$-intercepts.\par\vspace{3pt}\centerline{\tikzset{step=1}\grid[.4]{5}}', r'opens up; vertex $(-2,-4)$; $x$-intercepts $-4$ and 0', zer((x+2)**2-4)=={-4,0})
P(r'Graph $f(x)=-(x-1)^2+4$. Mark the vertex and the $x$-intercepts.\par\vspace{3pt}\centerline{\tikzset{step=1}\grid[.4]{5}}', r'opens down; vertex $(1,4)$; $x$-intercepts $-1$ and 3', zer(-(x-1)**2+4)=={-1,3})
P(r'Write in vertex form: \; $f(x)=3x^2+6x-5$', r'$3(x+1)^2-8$', vf(3*x**2+6*x-5,3,-1,-8))
P(r'Use the formula to find the vertex: \mbox{$f(x)=-2x^2+12x-11$}', r'$(3,7)$', vf(-2*x**2+12*x-11,-2,3,7))
P(r'Find the zeros and the vertex: \mbox{$f(x)=(x+2)(x-8)$}', r'zeros $-2$ and 8; vertex $(3,-25)$', vf((x+2)*(x-8),1,3,-25) and zer((x+2)*(x-8))=={-2,8})
P(r'Find $f(x)$: vertex $(-2,-5)$, passes through $(1,13)$.', r'$2(x+2)^2-5$', (2*(x+2)**2-5).subs(x,1)==13)
M(r'Kwame wrote: \; $2x^2-12x+5=2(x^2-6x+9)-9+5=2(x-3)^2-4$. What went wrong? Write the correct vertex form.', r'The 9 is inside $2(\;)$, so subtract $2\cdot9=18$. $2(x-3)^2-13$', vf(2*x**2-12*x+5,2,3,-13) and not vf(2*x**2-12*x+5,2,3,-4))
W(r'A farmer has 80 m of fence for three sides of a field. A river is the fourth side. The area is $A=x(80-2x)$. Find the largest area.', r'$x=20$ m; 800 m$^2$', vf(x*(80-2*x),-2,20,800))
W(r'A ball is thrown up. Its height is $h=-16t^2+64t+6$ feet after $t$ seconds. When is it highest? How high?', r'after 2 seconds; 70 feet', vf(-16*x**2+64*x+6,-16,2,70))
X(r'Find the vertex: $f(x)=x^2-10x+4$', r'$(5,-21)$', vf(x**2-10*x+4,1,5,-21))
X(r'Write in vertex form: $f(x)=x^2+12x+30$', r'$(x+6)^2-6$', vf(x**2+12*x+30,1,-6,-6))
X(r'Find the maximum value of $f(x)=-x^2+8x-3$.', r'13', vf(-x**2+8*x-3,-1,4,13))

T('01-003',split=3)
R(r'The \textbf{leading term} has the highest exponent. It decides both ends. Even degree: the ends go the same way. Odd degree: opposite ways. A polynomial of degree $n$ has at most $n-1$ turning points.')
F(r'Find the degree, the leading coefficient and the end behavior of $f(x)=(5-2x)(x+1)^2$.', [
 (r'-2x\cdot x^2=\blk x^3', r'Multiply the leading terms only.'),
 (r'\text{degree } \blk,\quad \text{leading coefficient } \blk', r'The exponent, then the number in front.'),
 (r'x\to\infty:\ f(x)\to-\infty', r'Odd degree, negative: the right end is down.'),
 (r'x\to-\infty:\ f(x)\to\blk', r'Odd degree: the left end is opposite.')], ['$-2$','3','$-2$',r'$\infty$'])
def dl(p): q=sp.Poly(sp.expand(p),x); return (q.degree(),q.LC())
P(r'Power function, polynomial, both, or neither? \; $f(x)=7x^6$', r'both', sp.Poly(7*x**6,x).is_monomial)
P(r'Power function, polynomial, both, or neither? \; $f(x)=5\sqrt[3]{x}$', r'power function only ($5x^{1/3}$)', not (5*x**Qx(1,3)).is_polynomial(x))
P(r'Power function, polynomial, both, or neither? \; $f(x)=x^5-4x^2$', r'polynomial only', (x**5-4*x**2).is_polynomial(x) and not sp.Poly(x**5-4*x**2,x).is_monomial)
P(r'Find the degree and the leading coefficient: \mbox{$f(x)=9x-4x^5+2x^2$}', r'degree 5; $-4$', dl(9*x-4*x**5+2*x**2)==(5,-4))
P(r'Find the degree and the leading coefficient: \mbox{$f(x)=(2x-5)^3(x+1)$}', r'degree 4; 8', dl((2*x-5)**3*(x+1))==(4,8))
P(r'What is the greatest number of turning points of $f(x)=x^8-3x+1$?', r'7', dl(x**8-3*x+1)[0]-1==7)
P(r'Describe the end behavior: \mbox{$f(x)=2x^6-50x$}', r'both ends up', ends(2*x**6-50*x)==('up','up'))
P(r'Describe the end behavior: \mbox{$f(x)=6x^4-x^5$}', r'left up, right down', ends(6*x**4-x**5)==('up','down'))
P(r'Describe the end behavior: \mbox{$f(x)=(2-x)(x+4)(x-1)^2$}', r'both ends down', ends((2-x)*(x+4)*(x-1)**2)==('down','down'))
P(r'$f(x)=kx^3$ passes through $(-2,40)$. Find $k$.', r'$k=-5$', -5*(-2)**3==40)
M(r'Jun says: ``$f(x)=4x^2-x^3+9$ starts with $4x^2$, so both ends go up.’’ What went wrong? Describe the ends correctly.', r'The leading term has the highest exponent: $-x^3$. Left up, right down.', ends(4*x**2-x**3+9)==('up','down'))
W(r'Braking distance is $d=kv^2$. A car at 30 miles per hour needs 45 feet to stop. Find $k$. Then find the braking distance at 60 miles per hour.', r'$k=0.05$; 180 feet', Q(45,900)==Q(5,100) and Q(5,100)*3600==180)
W(r'The power of a wind turbine is $P=kv^3$. At a wind speed of 5 m/s the power is 40 kW. Find the power at 10 m/s. How many times as much is it?', r'$k=0.32$; 320 kW; 8 times', Q(40,125)==Q(32,100) and Q(40,125)*1000==320)
X(r'Find the degree and leading coefficient: $f(x)=(3x-1)^2(x+7)$', r'degree 3; 9', dl((3*x-1)**2*(x+7))==(3,9))
X(r'Describe the end behavior: $f(x)=-5x^3+x^2-8$', r'left up, right down', ends(-5*x**3+x**2-8)==('up','down'))
X(r'$f(x)=kx^4$ passes through $(2,80)$. Find $k$.', r'$k=5$', 5*2**4==80)

T('01-004',split=3)
R(r'Zero $c$ $\longleftrightarrow$ factor $(x-c)$. \textbf{Odd} multiplicity: the graph \textbf{crosses} the $x$-axis. \textbf{Even} multiplicity: it \textbf{touches} and turns back.')
F(r'A cubic has zeros 4 and $-1$ (multiplicity 2). Its graph passes through $(0,-12)$. Find $f(x)$.', [
 (r'f(x)=a(x-\blk)(x+1)^2', r'A zero $c$ gives the factor $x-c$. Square the second factor.'),
 (r'-12=a(\blk)(1)^2', r'Put in $x=0$ and $f(x)=-12$.'),
 (r'a=\blk', r'Divide by $-4$.'),
 (r'f(x)=\blk(x-4)(x+1)^2', r'Write the function.')], ['4','$-4$','3','3'])
P(r'Find the zeros. Cross or touch? \; \mbox{$f(x)=(x+6)^2(x-1)$}', r'$-6$ touches; 1 crosses', sp.roots((x+6)**2*(x-1),x)=={-6:2,1:1})
P(r'Find the zeros. Cross or touch? \; \mbox{$f(x)=x(x-2)^4(x+3)^3$}', r'0 crosses; 2 touches; $-3$ crosses', sp.roots(sp.Poly(x*(x-2)**4*(x+3)**3,x))=={0:1,2:4,-3:3})
P(r'Factor. Find the zeros. Cross or touch? \mbox{$f(x)=x^3+4x^2+4x$}', r'$x(x+2)^2$; 0 crosses; $-2$ touches', sp.roots(x**3+4*x**2+4*x,x)=={0:1,-2:2})
P(r'Factor. Find the zeros. Cross or touch? \mbox{$f(x)=x^4-16x^2$}', r'$x^2(x-4)(x+4)$; 0 touches; 4 and $-4$ cross', sp.roots(x**4-16*x**2,x)=={0:2,4:1,-4:1})
P(r'Sketch $f(x)=(x+3)(x+1)(x-1)$.\par\vspace{3pt}\centerline{\tikzset{step=1}\grid[.36]{5}}', r'crosses at $-3$, $-1$, 1; $(0,-3)$; left down, right up', ((x+3)*(x+1)*(x-1)).subs(x,0)==-3 and ends((x+3)*(x+1)*(x-1))==('down','up'))
P(r'Sketch $f(x)=-x^2(x-3)$.\par\vspace{3pt}\centerline{\tikzset{step=1}\grid[.36]{5}}', r'touches at 0; crosses at 3; $(0,0)$; passes through $(2,4)$; left up, right down', (-x**2*(x-3)).subs(x,2)==4 and ends(-x**2*(x-3))==('up','down'))
P(r'Write a polynomial of least degree: zeros $-6$, 0, 1; leading coefficient 4.', r'$4x(x+6)(x-1)$', zer(4*x*(x+6)*(x-1))=={-6,0,1} and dl(4*x*(x+6)*(x-1))==(3,4))
P(r'A cubic has zeros 1 and $-3$ (multiplicity 2). Its $y$-intercept is $-18$. Find $f(x)$.', r'$2(x-1)(x+3)^2$', (2*(x-1)*(x+3)**2).subs(x,0)==-18)
P(r'This is the graph of a cubic. Find $f(x)$.\par\centerline{'+ax(-4,4,-3,6,r'\addplot[domain=-2.7:4]{.5*(x+2)*(x-2)^2};\addplot[only marks,mark=*,mark size=1.6pt] coordinates {(-2,0)(2,0)(0,4)};',5.6,4.4)+'}', r'$\frac12(x+2)(x-2)^2$', ((x+2)*(x-2)**2/2).subs(x,0)==4)
P(r'Show that $f(x)=x^3+x-7$ has a zero between 1 and 2.', r'$f(1)=-5<0$ and $f(2)=3>0$; the sign changes', (1+1-7,8+2-7)==(-5,3))
M(r'Ravi says: ``$f(x)=(x-4)^2(x+1)$ has zeros 4 and $-1$, so the graph crosses the $x$-axis at both.’’ What went wrong? Write the correct answer.', r'4 has multiplicity 2 (even), so the graph touches at 4. It crosses only at $-1$.', sp.roots((x-4)**2*(x+1),x)=={4:2,-1:1})
W(r'Squares with side $x$ inches are cut from the corners of a 12-inch by 10-inch sheet. The sides fold up to make an open box. The volume is $V=x(12-2x)(10-2x)$. Find the zeros of $V$. Which values of $x$ make sense? Find $V$ when $x=2$.', r'0, 5, 6; $0<x<5$; 96 cubic inches', zer(x*(12-2*x)*(10-2*x))=={0,5,6} and 2*8*6==96)
X(r'Find the zeros. Cross or touch? $f(x)=(x-7)^2(x+2)$', r'7 touches; $-2$ crosses', sp.roots((x-7)**2*(x+2),x)=={7:2,-2:1})
X(r'Write a cubic with zeros $-2$, 0, 6 and leading coefficient 1.', r'$x(x+2)(x-6)$', zer(x*(x+2)*(x-6))=={-2,0,6})
X(r'Find the $y$-intercept: $f(x)=2(x-1)(x+3)^2$', r'$(0,-18)$', 2*(-1)*9==-18)

T('01-005',split=3)
R(r'Write 0 for every missing power of $x$. Synthetic division works for $x-c$ only. When $f(x)$ is divided by $x-c$, the remainder is $f(c)$. If $f(c)=0$, then $x-c$ is a factor.')
F(r'Use synthetic division: \; $(x^3+5x^2-2x-20)\div(x+4)$', [
 (r'c=\blk', r'$x+4=x-(-4)$'),
 (r'\begin{array}{r|rrrr}-4&1&5&-2&-20\\&&-4&\blk&24\\\cline{2-5}&1&1&\blk&\blk\end{array}', r'Bring down 1. Then multiply by $-4$ and add, again and again.'),
 (r'x^2+x-6+\dfrac{\blk}{x+4}', r'Start one degree lower. The last number is the remainder.')], ['$-4$','$-4$','$-6$','4','4'])
P(r'Divide: $(12x^3-8x^2+4x)\div 4x$', r'$3x^2-2x+1$', same((12*x**3-8*x**2+4*x)/(4*x),3*x**2-2*x+1))
P(r'Divide: $(9x^2-6)\div 3x$', r'$3x-\frac2x$', same((9*x**2-6)/(3*x),3*x-2/x))
P(r'Long division: $(x^2+9x+20)\div(x+4)$', r'$x+5$', div(x**2+9*x+20,x+4)==(x+5,0))
P(r'Long division: \mbox{$(2x^3+5x^2-4x+1)\div(x+3)$}', r'$2x^2-x-1+\frac{4}{x+3}$', div(2*x**3+5*x**2-4*x+1,x+3)==(2*x**2-x-1,4))
P(r'Long division: \mbox{$(6x^3+x^2-5x+4)\div(2x+1)$}', r'$3x^2-x-2+\frac{6}{2x+1}$', div(6*x**3+x**2-5*x+4,2*x+1)==(3*x**2-x-2,6))
P(r'Synthetic division: \mbox{$(x^3-6x^2+7x+4)\div(x-2)$}', r'$x^2-4x-1+\frac{2}{x-2}$', div(x**3-6*x**2+7*x+4,x-2)==(x**2-4*x-1,2))
P(r'Synthetic division: \mbox{$(x^4-10x^2+2x+5)\div(x+3)$}', r'$x^3-3x^2-x+5-\frac{10}{x+3}$', div(x**4-10*x**2+2*x+5,x+3)==(x**3-3*x**2-x+5,-10))
P(r'Find the remainder: $(x^5-4x^2+3)\div(x-2)$', r'19', 32-16+3==19)
P(r'Is $x+4$ a factor of $x^3+2x^2-5x+12$?', r'yes, $f(-4)=0$', (-4)**3+2*16+20+12==0)
P(r'Find $k$ so that $x-2$ is a factor of $x^3+kx^2-3x+10$.', r'$k=-3$', 8+4*(-3)-6+10==0)
M(r'Sofia divided $(x^3-5x+6)\div(x-2)$ with the row \; $1\quad -5\quad 6$. The bottom row was $1\quad -3\quad 0$. So the answer was $x-3$. What went wrong? Write the correct answer.', r'There is no $x^2$ term, so write 0: \mbox{$1\;\;0\;\;-5\;\;6$}. $x^2+2x-1+\frac{4}{x-2}$', div(x**3-5*x+6,x-2)==(x**2+2*x-1,4))
W(r'The volume of a box is $x^3+9x^2+26x+24$ cubic inches. Its height is $x+2$ inches. Find the area of its base.', r'$x^2+7x+12$ square inches', div(x**3+9*x**2+26*x+24,x+2)==(x**2+7*x+12,0))
W(r'The number of fish in a lake after $t$ years is $f(t)=t^3-12t^2+40t+150$. What is the remainder when $f(t)$ is divided by $t-5$? What does it tell you?', r'175; there are 175 fish after 5 years', 125-300+200+150==175)
X(r'Divide: $(x^3-3x^2-4x+7)\div(x-1)$', r'$x^2-2x-6+\frac{1}{x-1}$', div(x**3-3*x**2-4*x+7,x-1)==(x**2-2*x-6,1))
X(r'Find the remainder: $(x^4-5x+2)\div(x+1)$', r'8', 1+5+2==8)
X(r'Is $x-3$ a factor of $x^3-2x^2-9$?', r'yes, $f(3)=0$', 27-18-9==0)

T('01-006',split=3)
R(r'List the possible zeros $\pm\frac pq$ ($p$ divides the constant term, $q$ divides the leading coefficient). Test until one gives 0. Divide by that factor. Solve what is left. With real coefficients, complex zeros come in pairs $a\pm bi$.')
F(r'Find all zeros of $f(x)=x^3-7x^2+14x-8$.', [
 (r'f(1)=1-7+14-8=\blk', r'So 1 is a zero.'),
 (r'\begin{array}{r|rrrr}1&1&-7&14&-8\\&&1&-6&8\\\cline{2-5}&1&\blk&\blk&0\end{array}', r'Divide by $x-1$.'),
 (r'x^2-6x+8=(x-2)(x-\blk)=0', r'Factor the quotient.'),
 (r'x=1,\ 2,\ \blk', r'Degree 3: three zeros.')], ['0','$-6$','8','4','4'])
def pq(p): 
    q=sp.Poly(p,x); return {s*Q(a,b) for a in sp.divisors(q.TC()) for b in sp.divisors(q.LC()) for s in (1,-1)}
P(r'List the possible rational zeros: \mbox{$f(x)=x^3+5x-9$}', r'$\pm1,\ \pm3,\ \pm9$', pq(x**3+5*x-9)=={1,-1,3,-3,9,-9})
P(r'List the possible rational zeros: \mbox{$f(x)=5x^3-2x^2+2$}', r'$\pm1,\ \pm2,\ \pm\frac15,\ \pm\frac25$', pq(5*x**3-2*x**2+2)=={s*v for s in(1,-1) for v in (1,2,Q(1,5),Q(2,5))})
P(r'Find all zeros: \mbox{$f(x)=x^3-2x^2-5x+6$}', r'$1,\ 3,\ -2$', zer(x**3-2*x**2-5*x+6)=={1,3,-2})
P(r'Find all zeros: \mbox{$f(x)=3x^3-4x^2-5x+2$}', r'$2,\ -1,\ \frac13$', zer(3*x**3-4*x**2-5*x+2)=={2,-1,Qx(1,3)})
P(r'Find all zeros: \mbox{$f(x)=x^3+x^2+4x+4$}', r'$-1,\ 2i,\ -2i$', zer(x**3+x**2+4*x+4)=={-1,2*I,-2*I})
P(r'Find all zeros: \mbox{$f(x)=x^3-3x^2+7x-5$}', r'$1,\ 1+2i,\ 1-2i$', zer(x**3-3*x**2+7*x-5)=={1,1+2*I,1-2*I})
P(r'Find all zeros: \mbox{$f(x)=x^4-13x^2+36$}', r'$\pm2,\ \pm3$', zer(x**4-13*x**2+36)=={2,-2,3,-3})
P(r'Find all zeros: \mbox{$f(x)=x^4+3x^2-4$}', r'$\pm1,\ \pm2i$', zer(x**4+3*x**2-4)=={1,-1,2*I,-2*I})
P(r'$1+3i$ is a zero of \mbox{$f(x)=x^3-4x^2+14x-20$}. Find all zeros.', r'$1+3i,\ 1-3i,\ 2$', zer(x**3-4*x**2+14*x-20)=={1+3*I,1-3*I,2})
P(r'Degree 3, real coefficients, zeros $-5$ and $2i$, $f(0)=40$. Find $f(x)$.', r'$2(x+5)(x^2+4)$', zer(2*(x+5)*(x**2+4))=={-5,2*I,-2*I} and 2*5*4==40)
M(r'A polynomial with real coefficients has zeros 3 and $i$. Omar wrote $f(x)=(x-3)(x-i)$. What went wrong? Write the polynomial of least degree with leading coefficient 1.', r'$-i$ is also a zero. $f(x)=(x-3)(x^2+1)$', same(expand((x-3)*(x-I)*(x+I)),expand((x-3)*(x**2+1))))
W(r'A crate is 3 feet longer than it is wide. Its height is 1 foot less than its width. Its volume is 36 cubic feet. Write an equation and find the width.', r'$w(w+3)(w-1)=36$; $w=3$ feet (the other two zeros are not real)', [r for r in sp.solve(x*(x+3)*(x-1)-36,x) if r.is_real]==[3])
W(r'In 1799 Carl Friedrich Gauss wrote about the Fundamental Theorem of Algebra. How many zeros does $x^5-7x^2+x-3$ have, counted with multiplicity? What is the greatest number that can be not real?', r'5; at most 4, because they come in pairs', dl(x**5-7*x**2+x-3)[0]==5 and (5//2)*2==4)
X(r'Find all zeros: $f(x)=x^3-x^2-10x-8$', r'$-1,\ -2,\ 4$', zer(x**3-x**2-10*x-8)=={-1,-2,4})
X(r'Find all zeros: $f(x)=x^3-2x^2+9x-18$', r'$2,\ 3i,\ -3i$', zer(x**3-2*x**2+9*x-18)=={2,3*I,-3*I})
X(r'Real coefficients; $4-7i$ is a zero. Name another zero.', r'$4+7i$', sp.conjugate(4-7*I)==4+7*I)

T('01-007',split=3)
R(r'Factor first. A factor that \textbf{cancels} gives a hole. A factor that \textbf{stays} on the bottom gives a vertical asymptote (VA). Compare the degrees for the horizontal asymptote (HA): top $<$ bottom, $y=0$; equal, leading coefficients; top 1 more, divide (slant).')
F(r'Find the hole and the vertical asymptote of $f(x)=\dfrac{x^2+x-12}{x^2-3x}$.', [
 (r'\dfrac{(x-3)(x+\blk)}{x(x-\blk)}', r'Factor the top and the bottom.'),
 (r'=\dfrac{x+4}{x},\quad x\neq\blk', r'$x-3$ cancels: a hole.'),
 (r'\dfrac{3+4}{3}=\blk', r'The height of the hole.'),
 (r'\text{VA } x=\blk', r'The factor $x$ stays on the bottom.')], ['4','3','3',r'$\frac73$','0'])
def hole(n,d,c,h): return sp.expand(n).subs(x,c)==0 and sp.expand(d).subs(x,c)==0 and sp.limit(n/d,x,c)==h
def va(n,d): return zer(sp.denom(sp.cancel(n/d)))
def ha(f): return sp.limit(f,x,oo)
P(r'Find the domain: \; $f(x)=\dfrac{x-2}{x^2+6x}$', r'all real numbers except 0 and $-6$', zer(x**2+6*x)=={0,-6})
P(r'Find the hole and the VA: \; \mbox{$f(x)=\dfrac{x^2-9}{x^2-2x-3}$}', r'hole $\left(3,\frac32\right)$; VA $x=-1$', hole(x**2-9,x**2-2*x-3,3,Qx(3,2)) and va(x**2-9,x**2-2*x-3)=={-1})
P(r'Find the hole and the VA: \; \mbox{$f(x)=\dfrac{x+4}{x^2-16}$}', r'hole $\left(-4,-\frac18\right)$; VA $x=4$', hole(x+4,x**2-16,-4,-Qx(1,8)) and va(x+4,x**2-16)=={4})
P(r'Find the HA: \; $f(x)=\dfrac{8x^2-3}{2x^2+x}$', r'$y=4$', ha((8*x**2-3)/(2*x**2+x))==4)
P(r'Find the HA: \; $f(x)=\dfrac{5x+1}{x^2-7}$', r'$y=0$', ha((5*x+1)/(x**2-7))==0)
P(r'Find the slant asymptote: \; \mbox{$f(x)=\dfrac{2x^2-5x+1}{x-4}$}', r'$y=2x+3$', div(2*x**2-5*x+1,x-4)[0]==2*x+3)
P(r'Find the asymptotes and intercepts. Graph \mbox{$f(x)=\dfrac{x-3}{x+1}$}.\par\vspace{3pt}\centerline{\tikzset{step=1}\grid[.38]{6}}', r'VA $x=-1$; HA $y=1$; $(3,0)$, $(0,-3)$', ha((x-3)/(x+1))==1 and va(x-3,x+1)=={-1})
P(r'Find the asymptotes and intercepts. Graph \mbox{$f(x)=\dfrac{4}{x+2}$}.\par\vspace{3pt}\centerline{\tikzset{step=1}\grid[.38]{6}}', r'VA $x=-2$; HA $y=0$; no $x$-intercept; $(0,2)$', ha(4/(x+2))==0 and va(4,x+2)=={-2} and Q(4,2)==2)
P(r'Find the intercepts: \; \mbox{$f(x)=\dfrac{x^2-2x-8}{x+4}$}', r'$(4,0)$, $(-2,0)$, $(0,-2)$', zer(x**2-2*x-8)=={4,-2} and Q(-8,4)==-2)
P(r'Write a rational function with VA $x=5$, HA $y=-1$ and $x$-intercept 2.', r'$\frac{-(x-2)}{x-5}$ (one answer)', ha(-(x-2)/(x-5))==-1 and va(-(x-2),x-5)=={5})
M(r'Mei says the horizontal asymptote of $f(x)=\dfrac{6x+5}{3x^2-1}$ is $y=\dfrac63=2$. What went wrong? Write the correct answer.', r'The degrees are not equal: $1<2$. The HA is $y=0$.', ha((6*x+5)/(3*x**2-1))==0)
W(r'A club pays \$600 for a machine and \$8 for each T-shirt. The mean cost of $x$ shirts is $C=\dfrac{8x+600}{x}$ dollars. Find the mean cost for 100 shirts. Find the HA. What does it mean?', r'\$14; $y=8$; with many shirts the mean cost gets close to \$8', Q(1400,100)==14 and ha((8*x+600)/x)==8)
W(r'The amount of a medicine in the blood after $t$ hours is $C=\dfrac{20t}{t^2+4}$ mg per liter. Find $C$ after 2 hours. What happens to $C$ after a long time?', r'5 mg per liter; $C$ gets close to 0', Q(40,8)==5 and ha(20*x/(x**2+4))==0)
X(r'Find the vertical asymptotes: $f(x)=\dfrac{x+1}{x^2-5x}$', r'$x=0$, $x=5$', va(x+1,x**2-5*x)=={0,5})
X(r'Find the horizontal asymptote: $f(x)=\dfrac{7-9x}{3x+4}$', r'$y=-3$', ha((7-9*x)/(3*x+4))==-3)
X(r'Find the hole: $f(x)=\dfrac{x^2-4x}{x-4}$', r'$(4,4)$', hole(x**2-4*x,x-4,4,4))

T('01-008',split=3)
R(r'Inverse: write $y=f(x)$, swap $x$ and $y$, solve for $y$. The domain of $f^{-1}$ is the range of $f$. Under a square root, the expression must be $\geq0$.')
F(r'Find the inverse of $f(x)=\dfrac{x+5}{x-3}$.', [
 (r'x=\dfrac{y+5}{y-3}', r'Swap $x$ and $y$.'),
 (r'xy-\blk x=y+5', r'Multiply by $y-3$.'),
 (r'xy-\blk=3x+5', r'All $y$ terms on the left.'),
 (r'y(x-\blk)=3x+5', r'Factor out $y$.'),
 (r'f^{-1}(x)=\dfrac{3x+5}{\blk}', r'Divide.')], ['3','$y$','1','$x-1$'])
def inv(f,g,v=(0,)): return same(f.subs(x,g),x) if v==(0,) else all(near(f.subs(x,g.subs(x,u)),u) and near(g.subs(x,f.subs(x,w)),w) for u,w in v)
P(r'$f^{-1}(7)=-1$. Find $f(-1)$.', r'7', 'hand: the inverse undoes the function')
P(r'Find the inverse: $f(x)=4x+9$', r'$f^{-1}(x)=\frac{x-9}{4}$', inv(4*x+9,(x-9)/4))
P(r'Find the inverse: $f(x)=\dfrac{x+2}{3}$', r'$f^{-1}(x)=3x-2$', inv((x+2)/3,3*x-2))
P(r'Find the inverse: $f(x)=2x^3+1$', r'$f^{-1}(x)=\sqrt[3]{\frac{x-1}{2}}$', same((2*x**3+1).subs(x,sp.Pow((x-1)/2,Qx(1,3))),x))
P(r'Find the inverse: $f(x)=\dfrac{4x}{x+7}$', r'$f^{-1}(x)=\frac{7x}{4-x}$', inv(4*x/(x+7),7*x/(4-x)))
P(r'Find the inverse and its domain: \mbox{$f(x)=x^2+7$} for $x\geq0$', r'$f^{-1}(x)=\sqrt{x-7}$, $x\geq7$', inv(x**2+7,R2(x-7),((11,3),(16,5))))
P(r'Find the inverse and its domain: \mbox{$f(x)=(x-4)^2-1$} for $x\geq4$', r'$f^{-1}(x)=4+\sqrt{x+1}$, $x\geq-1$', inv((x-4)**2-1,4+R2(x+1),((3,6),(8,9))))
P(r'Find the inverse and its domain: \mbox{$f(x)=\sqrt{x+6}-2$}', r'$f^{-1}(x)=(x+2)^2-6$, $x\geq-2$', inv(R2(x+6)-2,(x+2)**2-6,((1,3),(0,10))))
P(r'Find the domain and range: \mbox{$f(x)=\sqrt{x-3}+1$}', r'domain $[3,\infty)$; range $[1,\infty)$', ine(x-3>=0)==Iv(3,oo) and (R2(x-3)+1).subs(x,3)==1)
P(r'Find the domain: \mbox{$f(x)=\sqrt{x^2-4}$}', r'$(-\infty,-2]\cup[2,\infty)$', ine(x**2-4>=0)==Iv(-oo,-2)+Iv(2,oo))
M(r'Hana wrote: ``$f(x)=3x+6$, so $f^{-1}(x)=\dfrac x3-6$.’’ What went wrong? Write the correct inverse.', r'Undo the last step first: subtract 6, then divide by 3. $f^{-1}(x)=\frac{x-6}{3}$', inv(3*x+6,(x-6)/3) and not inv(3*x+6,x/3-6))
W(r'From a height of $h$ feet you can see about $d=1.22\sqrt h$ miles to the horizon. Solve for $h$. How high must you be to see 12.2 miles?', r'$h=\left(\frac{d}{1.22}\right)^2$; 100 feet', (Q(1220,100)/Q(122,100))**2==100)
W(r'A taxi costs \$5 plus \$3 for each mile: $f(m)=3m+5$. Find $f^{-1}(x)$. A ride costs \$26. How many miles was it?', r'$f^{-1}(x)=\frac{x-5}{3}$; 7 miles', 3*7+5==26 and inv(3*x+5,(x-5)/3))
X(r'Find the inverse: $f(x)=6x-11$', r'$f^{-1}(x)=\frac{x+11}{6}$', inv(6*x-11,(x+11)/6))
X(r'Find the domain: $f(x)=\sqrt{12-3x}$', r'$(-\infty,4]$', ine(12-3*x>=0)==Iv(-oo,4))
X(r'Find the inverse: $f(x)=(x-8)^3$', r'$f^{-1}(x)=\sqrt[3]{x}+8$', inv((x-8)**3,sp.Pow(x,Qx(1,3))+8))

T('01-009',split=3)
R(r'Get 0 on one side. Factor and mark the critical values. Test one number in each interval. For $>$ and $<$ leave the critical values out. For $\geq$ and $\leq$ put them in. Multiply by a negative: reverse the sign.')
F(r'Solve: \; $x^2+3x<10$', [
 (r'x^2+3x-\blk<0', r'Get 0 on the right.'),
 (r'(x+5)(x-\blk)<0', r'Critical values: $-5$ and 2.'),
 (r'x=-6:\ 8\quad x=0:\ \blk\quad x=3:\ 8', r'Test one number in each interval.'),
 (r'(\blk,\ \blk)', r'We want $-$. Endpoints out.')], ['10','2','$-10$','$-5$','2'])
P(r'What is the sign of $(x-4)(x+1)$ at $x=2$?', r'negative', (2-4)*(2+1)<0)
P(r'Solve and mark the answer: \; $(x-3)(x+4)<0$\par\vspace{8pt}\numline[.6]{-6}{5}{1}', r'$(-4,3)$', ine((x-3)*(x+4)<0)==Io(-4,3))
P(r'Solve and mark the answer: \; $x(x-6)\geq0$\par\vspace{8pt}\numline[.6]{-3}{8}{1}', r'$(-\infty,0]\cup[6,\infty)$', ine(x*(x-6)>=0)==Iv(-oo,0)+Iv(6,oo))
P(r'Solve: \; $x^2\leq49$', r'$[-7,7]$', ine(x**2<=49)==Iv(-7,7))
P(r'Solve: \; $x^2-3x-10>0$', r'$(-\infty,-2)\cup(5,\infty)$', ine(x**2-3*x-10>0)==Io(-oo,-2)+Io(5,oo))
P(r'Solve: \; $x^2+2x\leq24$', r'$[-6,4]$', ine(x**2+2*x<=24)==Iv(-6,4))
P(r'Solve: \; $2x^2-x-6<0$', r'$\left(-\frac32,2\right)$', ine(2*x**2-x-6<0)==Io(-Qx(3,2),2))
P(r'Solve: \; $-x^2+6x-8\geq0$', r'$[2,4]$', ine(-x**2+6*x-8>=0)==Iv(2,4))
P(r'Solve: \; $x^3-16x\leq0$', r'$(-\infty,-4]\cup[0,4]$', ine(x**3-16*x<=0)==Iv(-oo,-4)+Iv(0,4))
P(r'Solve: \; $(x-2)^2(x+1)\geq0$', r'$[-1,\infty)$', ine((x-2)**2*(x+1)>=0)==Iv(-1,oo))
M(r'Diego solved $-x^2+25>0$. First step: $x^2-25>0$. Answer: $(-\infty,-5)\cup(5,\infty)$. What went wrong? Write the correct answer.', r'Multiplying by $-1$ reverses the sign: $x^2-25<0$. $(-5,5)$', ine(-x**2+25>0)==Io(-5,5))
W(r'A ball’s height is $h=-16t^2+48t+4$ feet after $t$ seconds. When is it higher than 36 feet?', r'$1<t<2$: between 1 second and 2 seconds', ine(-16*x**2+48*x+4>36)==Io(1,2))
W(r'A bakery sells a cake for $x$ dollars. Its weekly profit is $P=-20x^2+800x-6{,}000$ dollars. Which prices give a profit?', r'$10<x<30$: between \$10 and \$30', ine(-20*x**2+800*x-6000>0)==Io(10,30))
X(r'Solve: $x^2-5x-14<0$', r'$(-2,7)$', ine(x**2-5*x-14<0)==Io(-2,7))
X(r'Solve: $x^2\geq81$', r'$(-\infty,-9]\cup[9,\infty)$', ine(x**2>=81)==Iv(-oo,-9)+Iv(9,oo))
X(r'Solve: $x^3-25x>0$', r'$(-5,0)\cup(5,\infty)$', ine(x**3-25*x>0)==Io(-5,0)+Io(5,oo))

T('01-010')
R(r'Get 0 on one side. Write \textbf{one} fraction. Mark the zeros of the top and of the bottom. Test each interval. A number that makes the bottom 0 is never in the answer.')
F(r'Solve: \; $\dfrac{x+7}{x+1}\geq3$', [
 (r'\dfrac{x+7-3(x+1)}{x+1}\geq0', r'Subtract 3. Write one fraction.'),
 (r'\dfrac{\blk-2x}{x+1}\geq0', r'$7-3=4$ and $x-3x=-2x$'),
 (r'x=\blk\text{ (top)},\quad x=\blk\text{ (bottom)}', r'Critical values.'),
 (r'x=-2:\ -8\quad x=0:\ \blk\quad x=3:\ -\tfrac12', r'Test each interval. We want $+$ or 0.'),
 (r'(-1,\ \blk\,]', r'$-1$ makes the bottom 0, so leave it out.')], ['4','2','$-1$','4','2'])
P(r'Find the critical values of $\dfrac{x+6}{x-4}$.', r'$-6$ and 4', zer(x+6)|zer(x-4)=={-6,4})
P(r'Solve and mark the answer: \; $\dfrac{x-2}{x+5}\geq0$\par\vspace{8pt}\numline[.6]{-7}{4}{1}', r'$(-\infty,-5)\cup[2,\infty)$', ine((x-2)/(x+5)>=0)==Io(-oo,-5)+Iv(2,oo))
P(r'Solve and mark the answer: \; $\dfrac{x+1}{x-4}\leq0$\par\vspace{8pt}\numline[.6]{-4}{7}{1}', r'$[-1,4)$', ine((x+1)/(x-4)<=0)==Ro(-1,4))
P(r'Solve: \; $\dfrac{5}{x-3}<0$', r'$(-\infty,3)$', ine(5/(x-3)<0)==Io(-oo,3))
P(r'Solve: \; $\dfrac{3x-6}{x+1}>0$', r'$(-\infty,-1)\cup(2,\infty)$', ine((3*x-6)/(x+1)>0)==Io(-oo,-1)+Io(2,oo))
P(r'Solve: \; $\dfrac{x^2-16}{x}\leq0$', r'$(-\infty,-4]\cup(0,4]$', ine((x**2-16)/x<=0)==Iv(-oo,-4)+Lo(0,4))
P(r'Solve: \; $\dfrac{x-1}{x^2-9}\geq0$', r'$(-3,1]\cup(3,\infty)$', ine((x-1)/(x**2-9)>=0)==Lo(-3,1)+Io(3,oo))
P(r'Solve: \; $\dfrac{6}{x-2}>3$', r'$(2,4)$', ine(6/(x-2)>3)==Io(2,4))
P(r'Solve: \; $\dfrac{x+4}{x-1}\leq2$', r'$(-\infty,1)\cup[6,\infty)$', ine((x+4)/(x-1)<=2)==Io(-oo,1)+Iv(6,oo))
P(r'Solve: \; $\dfrac{3}{x+2}<\dfrac{1}{x-2}$', r'$(-\infty,-2)\cup(2,4)$', ine(3/(x+2)-1/(x-2)<0)==Io(-oo,-2)+Io(2,4))
M(r'Fatima solved $\dfrac8x\geq2$ like this: \; $8\geq2x$, so $x\leq4$. What went wrong? Write the correct answer.', r'$x$ may be negative, so do not multiply by $x$. $\frac{8-2x}{x}\geq0$ gives $(0,4]$.', ine(8/x>=2)==Lo(0,4))
W(r'A tank holds 10 liters of a drink that has 2 liters of juice. You add $x$ liters of pure juice. How much must you add to make at least half of the drink juice? Use $\dfrac{2+x}{10+x}\geq\dfrac12$.', r'at least 6 liters', all((Q(2+k)/(10+k)>=Q(1,2))==(k>=6) for k in range(0,20)))
W(r'A shop pays \$500 to start and \$4 for each mug. The mean cost of $x$ mugs is $\dfrac{500+4x}{x}$ dollars. How many mugs make the mean cost less than \$6?', r'more than 250 mugs', all((Q(500+4*k,k)<6)==(k>250) for k in range(1,600)))
X(r'Solve: $\dfrac{x-7}{x+2}<0$', r'$(-2,7)$', ine((x-7)/(x+2)<0)==Io(-2,7))
X(r'Solve: $\dfrac{x+3}{x-6}\geq0$', r'$(-\infty,-3]\cup(6,\infty)$', ine((x+3)/(x-6)>=0)==Iv(-oo,-3)+Io(6,oo))
X(r'Solve: $\dfrac{10}{x}<5$', r'$(-\infty,0)\cup(2,\infty)$', ine(10/x<5)==Io(-oo,0)+Io(2,oo))
