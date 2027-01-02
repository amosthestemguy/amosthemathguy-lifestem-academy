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
def lg(b,v): return log(v)/log(b)

T('02-011')
R(r'$f(x)=ab^x$. Work out the power first. Then multiply by $a$. A rise of $r$: $b=1+r$. A fall of $r$: $b=1-r$. Interest: $A=P\left(1+\frac rn\right)^{nt}$. Continuous: $A=Pe^{rt}$.')
F(r'Find $f(x)=ab^x$ through $(1,12)$ and $(3,108)$.', [
 (r'\dfrac{ab^3}{ab^1}=\dfrac{108}{\blk}', r'Divide. The $a$ cancels.'),
 (r'b^2=\blk,\quad b=\blk', r'The base is positive.'),
 (r'12=a\cdot 3^1,\quad a=\blk', r'Use $(1,12)$ to find $a$.'),
 (r'f(x)=4\cdot 3^x', r'Check: $4\cdot 3^3=108$')], ['12','9','3','4'])
P(r'$f(x)=2\cdot5^x$. Find $f(3)$.', r'250', 2*5**3==250)
P(r'$f(x)=7\cdot4^x$. Find $f(-1)$.', r'$\frac74$', 7*Q(4)**-1==Q(7,4))
P(r'$f(x)=27\left(\frac23\right)^x$. Find $f(2)$.', r'12', 27*Q(2,3)**2==12)
P(r'A quantity rises 23\% each year. Find the growth factor.', r'1.23', Q(123,100)==1+Q(23,100))
P(r'Growth or decay: $y=40(0.72)^x$? Find the percent rate.', r'decay, 28\%', 100-72==28)
P(r'Find $f(x)=ab^x$ through $(0,6)$ and $(2,96)$.', r'$f(x)=6\cdot4^x$', 6*4**2==96)
P(r'Find $f(x)=ab^x$ through $(0,250)$ and $(3,2)$.', r'$f(x)=250\left(\frac15\right)^x$', 250*Q(1,5)**3==2)
P(r'Find $f(x)=ab^x$ through $(1,14)$ and $(4,112)$.', r'$f(x)=7\cdot2^x$', (7*2,7*2**4)==(14,112))
P(r'\$1,500 is invested at 4\% compounded monthly. Find the balance after 3 years.', r'\$1,690.91', near(1500*(1+.04/12)**36,1690.91,.005))
P(r'\$900 is invested at 5\% compounded continuously. Find the balance after 6 years.', r'\$1,214.87', near(900*exp(.3),1214.87,.005))
M(r'A town loses 6\% of its people each year. Amara wrote $P=5000(0.06)^t$. What went wrong? Write the correct model.', r'0.06 is the part that leaves. 94\% stays. $P=5000(0.94)^t$', 1-Q(6,100)==Q(94,100))
W(r'A new phone costs \$800. It loses 30\% of its value each year. Find its value after 3 years.', r'\$274.40', 800*Q(7,10)**3==Q(27440,100))
W(r'Jacob Bernoulli studied \$1 at 100\% interest for 1 year: $A=\left(1+\frac1n\right)^n$. Find $A$ for $n=12$ and $n=365$ to two decimal places. Which number does $A$ get close to?', r'\$2.61 and \$2.71; $e\approx2.718$', near((1+1/12)**12,2.61,.005) and near((1+1/365)**365,2.71,.005))
X(r'$f(x)=6\cdot2^x$. Find $f(-3)$.', r'$\frac34$', 6*Q(1,8)==Q(3,4))
X(r'Find $f(x)=ab^x$ through $(0,7)$ and $(2,63)$.', r'$f(x)=7\cdot3^x$', 7*9==63)
X(r'Growth or decay: $y=12(1.45)^x$? Find the percent rate.', r'growth, 45\%', 145-100==45)

T('02-012')
R(r'$y=a\,b^{x-h}+k$ has the horizontal asymptote $y=k$. The range is $y>k$ if $a>0$ and $y<k$ if $a<0$. Put $x=0$ for the $y$-intercept. Only $k$ moves the asymptote.')
F(r'Find the asymptote, the range and the $y$-intercept of $y=-2\cdot3^x+7$.', [
 (r'\text{asymptote } y=\blk', r'$k=7$'),
 (r'\text{range } y\ \blk\ 7', r'$a=-2$ is negative. Write $<$ or $>$.'),
 (r'-2\cdot3^0+7=-2\cdot\blk+7=\blk', r'Put $x=0$. The $y$-intercept is $(0,5)$.')], ['7','$<$','1','5'])
P(r'Find the horizontal asymptote of $y=6^x+7$.', r'$y=7$', near(6**-30+7,7))
P(r'Describe the shift from $y=3^x$ to $y=3^{x-5}+2$.', r'right 5, up 2', (3**(5-5)+2,3**0)==(3,1))
P(r'Asymptote, range, $y$-intercept: \mbox{$y=2^{x+3}-6$}', r'$y=-6$; $y>-6$; $(0,2)$', 2**3-6==2 and near(2**-40-6,-6))
P(r'Asymptote, range, $y$-intercept: \mbox{$y=-4^x+5$}', r'$y=5$; $y<5$; $(0,4)$', -4**0+5==4)
P(r'Graph $y=2^x-4$ for $x$ from $-3$ to 3. Draw the asymptote as a dashed line.'+G(), r'asymptote $y=-4$; points $(0,-3)$, $(1,-2)$, $(2,0)$, $(3,4)$; rises', [2**k-4 for k in range(4)]==[-3,-2,0,4])
P(r'Graph $y=-2^x+3$. Draw the asymptote as a dashed line.'+G(), r'asymptote $y=3$; points $(0,2)$, $(1,1)$, $(2,-1)$, $(3,-5)$; falls', [-2**k+3 for k in range(4)]==[2,1,-1,-5])
P(r'Asymptote, range, $y$-intercept: \mbox{$y=3\left(\frac12\right)^x-2$}', r'$y=-2$; $y>-2$; $(0,1)$', 3-2==1)
P(r'Shift $y=7^x$ right 3 and down 4. Write the equation.', r'$y=7^{x-3}-4$', 7**(3-3)-4==7**0-4)
P(r'$y=b^x$ passes through $(3,64)$. Find $b$.', r'$b=4$', 4**3==64)
P(r'$y=ab^x+3$ passes through $(0,5)$ and $(1,13)$. Find $a$ and $b$.', r'$a=2$, $b=5$', 2+3==5 and 2*5+3==13)
M(r'Luis says the $y$-intercept of $y=5\cdot2^x$ is $(0,1)$, because $2^0=1$. What went wrong? Write the correct answer.', r'Multiply by 5 after the power: $5\cdot1=5$. The $y$-intercept is $(0,5)$.', 5*2**0==5)
W(r'A pie cools by $T=70+110(0.9)^t$. $T$ is in $\degree$F and $t$ is in minutes. How hot is the pie at the start? Which temperature does it get close to?', r'$180\degree$F; $70\degree$F (the asymptote)', 70+110==180 and near(70+110*.9**300,70))
W(r'Algae cover twice as much of a pond each day. After 20 days the whole pond is covered. On which day was half the pond covered? One quarter?', r'day 19; day 18', Q(2**19,2**20)==Q(1,2) and Q(2**18,2**20)==Q(1,4))
X(r'Find the asymptote and $y$-intercept: $y=4\cdot3^x-9$', r'$y=-9$; $(0,-5)$', 4-9==-5)
X(r'Find the range: $y=-5^x+8$', r'$y<8$', -5**-3+8<8)
X(r'Shift $y=2^x$ left 5 and up 1. Write the equation.', r'$y=2^{x+5}+1$', 2**(-5+5)+1==2)

T('02-013',split=3)
R(r'A logarithm is an exponent: $\log_b x=y$ means $b^y=x$. No base written: base 10. $\ln$: base $e$. The argument must be greater than 0.')
F(r'Solve: \; $\log_3(x-4)=3$', [
 (r'x-4=\blk^3', r'Write it as a power. The base is 3.'),
 (r'x-4=\blk', r'Work out the power.'),
 (r'x=\blk', r'Add 4.'),
 (r'\log_3(31-4)=\log_3 27=\blk', r'Check.')], ['3','27','31','3'])
P(r'Write as a power: $\log_4 64=3$', r'$4^3=64$', 4**3==64)
P(r'Write as a logarithm: $6^3=216$', r'$\log_6 216=3$', near(lg(6,216),3))
P(r'Evaluate $\log_2 64$.', r'6', near(lg(2,64),6))
P(r'Evaluate $\log_5\frac1{25}$.', r'$-2$', near(lg(5,1/25),-2))
P(r'Evaluate $\log 10{,}000$.', r'4', near(log10(10000),4))
P(r'Evaluate $\log_8 2$.', r'$\frac13$', near(lg(8,2),1/3))
P(r'Find the domain: $f(x)=\log_2(4x+20)$', r'$x>-5$', ine(4*x+20>0)==Io(-5,oo))
P(r'Find the domain: $f(x)=\ln(9-3x)$', r'$x<3$', ine(9-3*x>0)==Io(-oo,3))
P(r'Solve: $\log_{16}x=\frac34$', r'$x=8$', near(lg(16,8),.75))
P(r'Solve: $\log_x 81=4$', r'$x=3$', 3**4==81)
M(r'Chen wrote: \; $\log_3 9=3$, because $9\div3=3$. What went wrong? Write the correct answer.', r'A logarithm asks for the exponent. $3^2=9$, so $\log_3 9=2$.', near(lg(3,9),2))
W(r'$\text{pH}=-\log[\text{H}^+]$. In lemon juice $[\text{H}^+]=10^{-2}$. In black coffee $[\text{H}^+]=10^{-5}$. Find each pH. How many times as much $\text{H}^+$ does lemon juice have?', r'2 and 5; 1,000 times', near(-log10(1e-2),2) and near(-log10(1e-5),5) and near(1e-2/1e-5,1000,1e-3))
W(r'The magnitude of an earthquake goes up by 1 when the ground waves are 10 times as large. How many times as large are the waves at magnitude 7 as at magnitude 5?', r'$10^2=100$ times', 10**(7-5)==100)
X(r'Evaluate $\log_2\frac18$.', r'$-3$', near(lg(2,1/8),-3))
X(r'Solve: $\log_7 x=2$', r'$x=49$', near(lg(7,49),2))
X(r'Find the domain: $f(x)=\log_3(2x-14)$', r'$x>7$', ine(2*x-14>0)==Io(7,oo))

T('02-014')
R(r'$y=a\log_b(x-h)+k$ has the vertical asymptote $x=h$ and domain $x>h$. The range is all real numbers. For the $x$-intercept, set $y=0$. For the inverse, switch $x$ and $y$, then solve for $y$.')
F(r'Find the inverse of $f(x)=\log_4(x+3)-1$.', [
 (r'x=\log_4(y+3)-1', r'Switch $x$ and $y$.'),
 (r'x+\blk=\log_4(y+3)', r'Add 1.'),
 (r'\blk^{\,x+1}=y+3', r'Write it as a power.'),
 (r'f^{-1}(x)=4^{x+1}-\blk', r'Subtract 3.')], ['1','4','3'])
P(r'Find the asymptote and the domain: \mbox{$y=\log_3(x-8)$}', r'$x=8$; $x>8$', ine(x-8>0)==Io(8,oo))
P(r'Find the asymptote and the domain: \mbox{$y=\ln(12-4x)$}', r'$x=3$; $x<3$', ine(12-4*x>0)==Io(-oo,3))
P(r'Find the $x$-intercept: $y=\log_5 x-1$', r'$(5,0)$', near(lg(5,5)-1,0))
P(r'Find the $x$-intercept: $y=\log_4(x-3)-2$', r'$(19,0)$', near(lg(4,19-3)-2,0))
P(r'Graph $y=\log_2(x+2)$. Draw the asymptote as a dashed line.'+G(), r'asymptote $x=-2$; points $(-1,0)$, $(0,1)$, $(2,2)$; rises', [lg(2,k+2) for k in (-1,0,2)]==[0,1,2])
P(r'Graph $y=-\log_2 x+1$. Draw the asymptote as a dashed line.'+G(), r'asymptote $x=0$; points $(1,1)$, $(2,0)$, $(4,-1)$; falls', [1-lg(2,k) for k in (1,2,4)]==[1,0,-1])
P(r'Find the inverse: $f(x)=\log_7(x-4)$', r'$f^{-1}(x)=7^x+4$', near(lg(7,7**1.3+4-4),1.3))
P(r'Find the inverse: $f(x)=5^{x+2}$', r'$f^{-1}(x)=\log_5 x-2$', near(5**(lg(5,3.7)-2+2),3.7))
P(r'Where does $y=\log_2(x+16)$ cross the $y$-axis?', r'$(0,4)$', near(lg(2,16),4))
P(r'$y=\log_b(x+4)$ passes through $(12,2)$. Find $b$.', r'$b=4$', near(lg(4,16),2))
M(r'Aisha says the vertical asymptote of $y=\log_2x-6$ is $x=6$. What went wrong? Write the correct answer.', r'$-6$ is outside the logarithm: the graph shifts down 6. The asymptote is $x=0$.', ine(x>0)==Io(0,oo))
W(r'The loudness of a sound is $L=10\log R$ decibels. $R$ is how many times as strong it is as the quietest sound. Normal talk has $R=1{,}000{,}000$. Find $L$. A concert has $L=110$. Find $R$.', r'60 decibels; $R=10^{11}$', near(10*log10(1e6),60) and near(10*log10(1e11),110))
W(r'Students take a test again after $t$ months. The mean score is $S=84-10\log(t+1)$. Find the score at $t=0$ and at $t=9$. When is the score 64?', r'84; 74; after 99 months', 84-10*log10(1)==84 and near(84-10*log10(10),74) and near(84-10*log10(100),64))
X(r'Find the asymptote and domain: $y=\log(x+11)$', r'$x=-11$; $x>-11$', ine(x+11>0)==Io(-11,oo))
X(r'Find the $x$-intercept: $y=\log_3 x-3$', r'$(27,0)$', near(lg(3,27),3))
X(r'Find the inverse: $f(x)=\log_2 x+7$', r'$f^{-1}(x)=2^{x-7}$', near(lg(2,2**(9.5-7))+7,9.5))

T('02-015',split=3)
R(r'$\log_b(MN)=\log_bM+\log_bN$. \; $\log_b\frac MN=\log_bM-\log_bN$. \; $\log_b(M^p)=p\log_bM$. \; $\log_bx=\frac{\ln x}{\ln b}$. The log of a \textbf{sum} does not split.')
F(r'Expand: \; $\log_5\dfrac{25x^4}{y^2}$', [
 (r'=\log_5(25x^4)-\log_5\blk', r'Quotient rule.'),
 (r'=\log_5 25+\log_5\blk-\log_5y^2', r'Product rule.'),
 (r'=\blk+\blk\log_5x-\blk\log_5y', r'Power rule. $25=5^2$')], ['$y^2$','$x^4$','2','4','2'])
u,v,w=2.3,3.1,1.7
P(r'Evaluate $\log 8+\log 125$.', r'3', 8*125==10**3)
P(r'Evaluate $\log_5 250-\log_5 2$.', r'3', Q(250,2)==5**3)
P(r'Evaluate $\log_3 9^4$.', r'8', 9**4==3**8)
P(r'Expand $\log_7(x^3y)$.', r'$3\log_7x+\log_7y$', near(lg(7,u**3*v),3*lg(7,u)+lg(7,v)))
P(r'Expand $\log_3\dfrac{27x^2}{y}$.', r'$3+2\log_3x-\log_3y$', near(lg(3,27*u**2/v),3+2*lg(3,u)-lg(3,v)))
P(r'Expand $\ln\dfrac{\sqrt x}{y^5}$.', r'$\frac12\ln x-5\ln y$', near(log(u**.5/v**5),.5*log(u)-5*log(v)))
P(r'Condense $4\log x+\log 7$.', r'$\log(7x^4)$', near(4*log(u)+log(7),log(7*u**4)))
P(r'Condense $\ln x-3\ln y+\frac12\ln z$.', r'$\ln\frac{x\sqrt z}{y^3}$', near(log(u)-3*log(v)+.5*log(w),log(u*w**.5/v**3)))
P(r'Condense $\log_5x+2$.', r'$\log_5(25x)$', near(lg(5,u)+2,lg(5,25*u)))
P(r'Evaluate $\log_8 30$ to three decimal places.', r'1.636', near(lg(8,30),1.636,.0005))
M(r'Mateo wrote: \; $\log_2(x+8)=\log_2x+\log_28=\log_2x+3$. What went wrong? Which logarithm is equal to $\log_2x+3$?', r'The log of a sum does not split. $\log_2x+3=\log_2(8x)$', near(lg(2,u)+3,lg(2,8*u)) and not near(lg(2,u+8),lg(2,u)+3))
W(r'Before calculators, engineers used slide rules. A slide rule adds the lengths $\log a$ and $\log b$. You add $\log 3$ and $\log 8$. Which product does the slide rule show? Why?', r'24, because $\log3+\log8=\log(3\cdot8)$', near(log10(3)+log10(8),log10(24)))
W(r'One machine makes a sound of $10\log R$ decibels. Two such machines make $10\log(2R)$ decibels. How many decibels louder are two machines? Round to one decimal place.', r'$10\log2\approx3.0$ decibels', near(10*log10(2),3.0,.05))
X(r'Expand $\log_2(16x^5)$.', r'$4+5\log_2x$', near(lg(2,16*u**5),4+5*lg(2,u)))
X(r'Condense $2\ln x-\ln 9$.', r'$\ln\frac{x^2}{9}$', near(2*log(u)-log(9),log(u**2/9)))
X(r'Evaluate $\log_6 3+\log_6 12$.', r'2', 3*12==6**2)

T('02-016',split=3)
R(r'Isolate the power or the logarithm first. Then undo it. Take $\ln$ to undo a power. Write a power to undo a logarithm. Check every logarithm answer: each argument must be positive.')
F(r'Solve: \; $\log_6x+\log_6(x+5)=2$', [
 (r'\log_6[x(x+5)]=2', r'Condense: product rule.'),
 (r'x^2+5x=\blk', r'Write it as a power: $6^2$.'),
 (r'(x+9)(x-\blk)=0', r'Get 0 on one side. Factor.'),
 (r'x=\blk', r'$x=-9$ makes an argument negative, so it is extraneous.')], ['36','4','4'])
def s1(f,r,tol=1e-6): return near(f(r),0,tol)
P(r'Solve: $3^{x-4}=9$', r'$x=6$', 3**(6-4)==9)
P(r'Solve: $2^{5x+1}=64$', r'$x=1$', 2**6==64)
P(r'Solve: $8^x=16$', r'$x=\frac43$', near(8**(4/3),16))
P(r'Solve to three decimal places: $6^x=50$', r'$x=\frac{\ln50}{\ln6}\approx2.183$', near(lg(6,50),2.183,.0005))
P(r'Solve to three decimal places: \mbox{$3e^{0.4x}=48$}', r'$x=\frac{\ln16}{0.4}\approx6.931$', near(log(16)/.4,6.931,.0005) and near(3*exp(log(16)),48))
P(r'Solve to three decimal places: \mbox{$5^{x-1}=30$}', r'$x=1+\frac{\ln30}{\ln5}\approx3.113$', near(1+lg(5,30),3.113,.0005))
P(r'Solve: $2\ln x+5=11$', r'$x=e^3\approx20.086$', near(2*log(exp(3))+5,11) and near(exp(3),20.086,.0005))
P(r'Solve: $\log_5(2x+3)=2$', r'$x=11$', 2*11+3==25)
P(r'Solve: $\log_2x+\log_2(x+6)=4$', r'$x=2$', [r for r in sp.solve(x*(x+6)-16,x) if r>0]==[2])
P(r'Solve: $2^{2x}-9\cdot2^x+8=0$', r'$x=0$ or $x=3$', zer(x**2-9*x+8)=={2**0,2**3})
M(r'Elena solved $\log_3x+\log_3(x-8)=2$. The work gives $(x-9)(x+1)=0$. The answer given is $x=9$ or $x=-1$. What went wrong? Write the correct answer.', r'$\log_3(-1)$ does not exist, so $-1$ is extraneous. $x=9$', near(lg(3,9)+lg(3,1),2) and zer(x*(x-8)-9)=={9,-1})
W(r'\$2,000 is invested at 5\% compounded yearly. After how many years is the balance \$3,000? Solve $2000(1.05)^t=3000$. Round to one decimal place.', r'about 8.3 years', near(log(1.5)/log(1.05),8.3,.05))
W(r'Human blood has pH 7.4. Solve $7.4=-\log H$ for $H$. Write $H$ in scientific notation with two digits.', r'$H=10^{-7.4}\approx4.0\times10^{-8}$', near(10**-7.4*1e8,4.0,.05))
X(r'Solve: $5^{2x}=125$', r'$x=\frac32$', near(5**3,125))
X(r'Solve: $\log_2(x-3)=5$', r'$x=35$', 2**5+3==35)
X(r'Solve to three decimal places: $4^x=11$', r'$x\approx1.730$', near(lg(4,11),1.730,.0005))

T('02-017',split=3)
R(r'Doubles every $d$: $A=A_0\cdot2^{\,t/d}$. Half-life $h$: $A=A_0\left(\frac12\right)^{t/h}$. Continuous: $A=A_0e^{kt}$. To find a time, isolate the power. Then take $\ln$.')
F(r'Carbon-14 has a half-life of 5,730 years. A bone has 45\% of its carbon-14 left. How old is it?', [
 (r'\left(\tfrac12\right)^{t/5730}=\blk', r'Write 45\% as a decimal.'),
 (r'\dfrac{t}{5730}\ln0.5=\ln\blk', r'Take $\ln$. Bring the exponent down.'),
 (r't=5730\cdot\dfrac{\ln0.45}{\ln\blk}', r'Multiply by 5,730. Divide by $\ln 0.5$.'),
 (r't\approx\blk\text{ years}', r'Round to the nearest year.')], ['0.45','0.45','0.5','6,601'])
assert round(5730*log(.45)/log(.5))==6601
P(r'200 bacteria double every 6 hours. Find the number after 24 hours.', r'3,200', 200*2**4==3200)
P(r'The half-life is 4 days. Start with 96 mg. Find the mass after 12 days.', r'12 mg', 96*Q(1,2)**3==12)
P(r'What fraction is left after 6 half-lives?', r'$\frac1{64}$', Q(1,2)**6==Q(1,64))
P(r'A population grows continuously at 2\% per year. Find its doubling time.', r'$\frac{\ln2}{0.02}\approx34.7$ years', near(log(2)/.02,34.7,.05))
P(r'A town of 3,000 people grows continuously at 3.5\% per year. When will it have 4,500 people?', r'about 11.6 years', near(log(1.5)/.035,11.6,.05))
P(r'A substance has a half-life of 20 years. Find $k$ to four decimal places.', r'$k\approx-0.0347$ per year', near(log(.5)/20,-.0347,.00005))
P(r'A culture grows from 150 to 600 cells in 8 hours. Find $k$ to three decimal places.', r'$k\approx0.173$ per hour', near(log(4)/8,.173,.0005))
P(r'$T=22+58e^{-0.08t}$, with $t$ in minutes and $T$ in $\degree$C. Find $T$ when $t=5$.', r'about $60.9\degree$C', near(22+58*exp(-.4),60.9,.05))
P(r'Use the model in problem 8. When is $T=45\degree$C?', r'about 11.6 minutes', near(log(23/58)/-.08,11.6,.05))
P(r'$P=\dfrac{5000}{1+24e^{-0.5t}}$. Find the starting population and the carrying capacity.', r'200; 5,000', Q(5000,25)==200)
M(r'The half-life of a substance is 10 days. Start with 60 g. Noor says: ``Half is gone after 10 days, so nothing is left after 20 days.’’ What went wrong? How much is left after 20 days?', r'Each 10 days takes half of what is left. $60\to30\to15$: 15 g', 60*Q(1,2)**2==15)
W(r'Doctors use iodine-131. Its half-life is 8 days. After how many days is 10\% left? Round to one decimal place.', r'about 26.6 days', near(8*log(.1)/log(.5),26.6,.05))
W(r'Caffeine in the body has a half-life of about 5 hours. A drink at 3 p.m.\ has 160 mg of caffeine. How much is left at 1 a.m.?', r'40 mg', 160*Q(1,2)**(10//5)==40)
X(r'The half-life is 7 days. Start with 200 g. Find the mass after 21 days.', r'25 g', 200*Q(1,2)**3==25)
X(r'Find the doubling time of $A=50e^{0.07t}$, with $t$ in years.', r'about 9.9 years', near(log(2)/.07,9.9,.05))
X(r'What fraction is left after 7 half-lives?', r'$\frac1{128}$', Q(1,2)**7==Q(1,128))
