# Written questions for AP Precalculus: chapter practice (two for each chapter) and the free-response parts of the two tests. (question, scoring list). Numbers are checked at the bottom.
from pc import *
W={
1:[(r'''A tank fills with water. The table gives the liters $f(t)$ after $t$ minutes.\newline\ptab{c|c|c|c}{t&0&2&4&6\\\hline f(t)&5&13&19&23}\newline (a) Find the average rate of change on each of the three intervals. (b) On $[0,6]$, is $f$ increasing or decreasing? Is its graph concave up or down? Give a reason. (c) Use the rate on $[4,6]$ to estimate $f(8)$. If the pattern goes on, is the estimate too high or too low?''',
r'''(a) 4, 3 and 2 liters per minute: 1 point for the quotients, 1 point for the units. (b) Increasing, because the rates are positive: 1 point. Concave down, because the rates decrease: 1 point. (c) $23+2(2)=27$ liters: 1 point. Too high, because the next rate will be less than 2: 1 point.'''),
(r'''$f(x)=x^2-6x+2$. (a) Find the average rate of change of $f$ on $[1,4]$. (b) Write the secant line through the points with $x=1$ and $x=4$. (c) Show that the average rate of change on $[x,x+1]$ is $2x-5$. What does this say about the graph?''',
r'''(a) $\frac{-6-(-3)}{4-1}=-1$: 1 point for the quotient, 1 point for the value. (b) $y=-x-2$: 1 point. (c) $f(x+1)-f(x)=(x+1)^2-6(x+1)-x^2+6x=2x-5$: 2 points. The rates increase by 2 each step, so the graph is concave up: 1 point.''')],
2:[(r'''$f(x)=x^3-x^2-8x+12$. (a) Show that 2 is a zero. Then factor $f$ completely. (b) What does the graph do at each zero? (c) Describe both ends of the graph with limits. (d) Solve $f(x)<0$.''',
r'''(a) $f(2)=8-4-16+12=0$: 1 point. $f(x)=(x-2)^2(x+3)$: 1 point. (b) It touches the $x$-axis at 2 and crosses at $-3$: 1 point. (c) $\lim_{x\to-\infty}f(x)=-\infty$ and $\lim_{x\to\infty}f(x)=\infty$: 2 points. (d) $x<-3$: 1 point.'''),
(r'''$p$ is a polynomial of degree 4 with real coefficients. It has the zero $2i$. It has the zero 3 with multiplicity 2. Also $p(0)=-36$. (a) Name the other zero and give a reason. (b) Find a rule for $p$. (c) Describe both ends of the graph with limits. (d) Is $p(x)$ ever positive for real $x$? Give a reason.''',
r'''(a) $-2i$: 1 point. Complex zeros of a polynomial with real coefficients come in pairs. (b) $a(x^2+4)(x-3)^2$: 1 point. $36a=-36$, so $p(x)=-(x^2+4)(x-3)^2$: 1 point. (c) Both limits are $-\infty$: 1 point. (d) No: 1 point. $x^2+4>0$ and $(x-3)^2\geq0$, so $p(x)\leq0$: 1 point.''')],
3:[(r'''$r(x)=\dfrac{2x^2-2x-12}{x^2-9}$. (a) Find the hole. (b) Find the vertical asymptote. Describe $r$ on each side of it with a limit. (c) Find the horizontal asymptote. (d) Solve $r(x)\geq0$.''',
r'''$r(x)=\frac{2(x-3)(x+2)}{(x-3)(x+3)}$. (a) $\left(3,\frac53\right)$: 1 point. (b) $x=-3$: 1 point. $\lim_{x\to-3^-}r(x)=\infty$ and $\lim_{x\to-3^+}r(x)=-\infty$: 1 point. (c) $y=2$: 1 point. (d) $x<-3$ or $x\geq-2$: 1 point. $x\neq3$: 1 point.'''),
(r'''$g(x)=\dfrac{x^2+3x-1}{x-1}$. (a) Write $g(x)$ as a linear part plus a remainder over $x-1$. (b) Name the slant asymptote. (c) Find $\displaystyle\lim_{x\to1^+}g(x)$. (d) For large positive $x$, is the graph above or below the slant asymptote? Give a reason.''',
r'''(a) $x+4+\frac{3}{x-1}$: 2 points. (b) $y=x+4$: 1 point. (c) $\infty$: 1 point. (d) Above: 1 point. $\frac3{x-1}>0$ when $x>1$: 1 point.''')],
4:[(r'''Calculator. Squares of side $x$ cm are cut from the corners of a card 24 cm by 18 cm. The sides are folded up to make an open box. (a) Write the volume $V(x)$. (b) Give the domain. (c) Find the $x$ that gives the greatest volume, and that volume. (d) Name one thing that the model assumes.''',
r'''(a) $V(x)=x(24-2x)(18-2x)$: 2 points. (b) $0<x<9$: 1 point. (c) $x\approx3.394$ cm: 1 point. $V\approx654.98$ cubic cm: 1 point. (d) For example: the card has no thickness, or the cuts are exact squares: 1 point.'''),
(r'''A garage charges \$5 for one hour or less. After that it charges \$3 for each more hour, and a part of an hour costs its share. The most it charges for one day is \$29. (a) Write the cost $C(t)$ as a piecewise function for $0<t\leq24$. (b) Find $C(6)$. (c) Find the average rate of change of $C$ on $[1,9]$ and on $[1,24]$. Why are they different?''',
r'''(a) $C(t)=5$ for $0<t\leq1$; $C(t)=5+3(t-1)$ for $1<t\leq9$; $C(t)=29$ for $9<t\leq24$: 3 points, one for each rule with its inputs. (b) \$20: 1 point. (c) \$3 per hour and $\frac{24}{23}\approx\$1.04$ per hour: 1 point. After 9 hours the cost does not change: 1 point.''')],
5:[(r'''Job A pays \$30,000 in year 0 and \$1,500 more each year. Job B pays \$30,000 in year 0 and 4\% more each year. (a) Write a rule for each pay in year $n$. (b) Which job pays more in year 5, and how much more? (c) In which year does job B first pay more than job A? (d) Why must job B pay more in the end?''',
r'''(a) $A_n=30{,}000+1500n$: 1 point. $B_n=30{,}000(1.04)^n$: 1 point. (b) Job A: $37{,}500-36{,}499.59=\$1{,}000.41$ more: 1 point. (c) Year 12: \$48,030.97 and \$48,000. 2 points: one for comparing years 11 and 12. (d) Equal steps multiply $B$ and only add to $A$. An increasing exponential function always passes a linear one: 1 point.'''),
(r'''\ptab{c|c|c|c}{x&0&2&4&6\\\hline y&48&24&12&6}\newline (a) Explain why an exponential function fits this table. (b) Write its rule. (c) By what percent does $y$ change when $x$ goes up by 1? (d) Find $\displaystyle\lim_{x\to\infty}y$ and say what it means.''',
r'''(a) Equal steps in $x$ multiply $y$ by the same number, $\frac12$: 1 point. (b) $y=48\left(\frac12\right)^{x/2}$: 2 points. (c) $\left(\frac12\right)^{1/2}\approx0.707$, so it falls by about 29.3\%: 1 point for the factor, 1 point for the percent. (d) 0. The values come as close to 0 as you like: 1 point.''')],
6:[(r'''Calculator. $f(x)=2e^{x-1}+3$. (a) Find $f^{-1}(x)$. (b) Give the domain and the range of $f^{-1}$. (c) Solve $f(x)=11$. (d) Find $\displaystyle\lim_{x\to-\infty}f(x)$.''',
r'''(a) $x=2e^{y-1}+3$: 1 point. $f^{-1}(x)=1+\ln\frac{x-3}2$: 1 point. (b) Domain $x>3$: 1 point. Range: all real numbers: 1 point. (c) $x=1+\ln4\approx2.386$: 1 point. (d) 3: 1 point.'''),
(r'''$f(x)=x^2-1$ and $g(x)=\log_2(x+1)$. (a) Find $f(g(7))$. (b) Solve $g(x)+\log_2(x-1)=3$. (c) Solve $g(x)\leq4$. (d) Does $f$ have an inverse on all real numbers? Give a reason.''',
r'''(a) $g(7)=3$, $f(3)=8$: 1 point. (b) $(x+1)(x-1)=8$: 1 point. $x=3$; $-3$ is not in the domain: 1 point. (c) $-1<x\leq15$: 1 point. (d) No: 1 point. $f(2)=f(-2)=3$, so two inputs have one output: 1 point.''')],
7:[(r'''Calculator. Tea cools in a room at $22\degree$C. Its temperature is $T(t)=22+ab^t$ after $t$ minutes. $T(0)=86$ and $T(10)=54$. (a) Write two equations for $a$ and $b$. (b) Find $a$ and $b$. (c) Find the average rate of change of $T$ from $t=0$ to $t=10$, with units. (d) A student uses this rate to find $T(20)$. Is the answer greater or less than $T(20)$ from the model? Give a reason.''',
r'''(a) $22+a=86$ and $22+ab^{10}=54$: 1 point. (b) $a=64$, $b=\left(\frac12\right)^{1/10}\approx0.933$: 1 point. (c) $\frac{54-86}{10}=-3.2$ degrees per minute: 1 point for the value, 1 point for the units. (d) Less: $22$ and $38$. 1 point. $T$ is concave up, so outside $[0,10]$ the secant line is below the graph: 1 point.'''),
(r'''Calculator. \ptab{c|c|c|c}{x&0&1&2&3\\\hline y&10&16&24&38}\newline The model is $y=10(1.55)^x$. (a) Find the four residuals, to 2 decimal places. (b) At $x=3$, is the model too high or too low? (c) On a semi-log plot with $\log y$, what are the slope and the starting height of the model? (d) What would you look for in the residual plot to trust the model?''',
r'''(a) $0,\;0.50,\;-0.02,\;0.76$ (the third is $-0.025$): 2 points. (b) Too low, because the residual is positive: 1 point. (c) Slope $\log1.55\approx0.190$: 1 point. Height $\log10=1$: 1 point. (d) Small residuals with no pattern: 1 point.''')],
8:[(r'''An angle of $\frac{5\pi}6$ is in standard position. (a) Give the exact sine, cosine and tangent. (b) Give the exact secant and cosecant. (c) The ray meets a circle of radius 6 with center $(0,0)$ at $P$. Find $P$. (d) Find the length of the arc from $(6,0)$ to $P$.''',
r'''(a) $\frac12,\;-\frac{\sqrt3}2,\;-\frac{\sqrt3}3$: 2 points. (b) $-\frac{2\sqrt3}3$ and 2: 2 points. (c) $\left(-3\sqrt3,3\right)$: 1 point. (d) $6\cdot\frac{5\pi}6=5\pi$: 1 point.'''),
(r'''$y=3\cos2x-1$. (a) Give the amplitude, the midline and the period. (b) Give five key points, starting at $x=0$. (c) Find all $x$ in $[0,\pi]$ with $y=-1$. (d) On which part of $[0,\pi]$ is $y$ increasing?''',
r'''(a) 3; $y=-1$; $\pi$: 2 points. (b) $(0,2)$, $\left(\frac\pi4,-1\right)$, $\left(\frac\pi2,-4\right)$, $\left(\frac{3\pi}4,-1\right)$, $(\pi,2)$: 2 points. (c) $\frac\pi4$ and $\frac{3\pi}4$: 1 point. (d) From $\frac\pi2$ to $\pi$: 1 point.''')],
9:[(r'''A seat on a wheel is at its lowest height, 3 feet, at $t=0$ seconds. It is first at its highest, 43 feet, at $t=15$. The height is $h(t)=a\cos(bt)+d$. (a) Give five key points of the graph, from $t=0$. (b) Find $a$, $b$ and $d$. (c) On $0<t<7.5$, is $h$ increasing or decreasing? Is its rate of change increasing or decreasing?''',
r'''(a) $(0,3)$, $(7.5,23)$, $(15,43)$, $(22.5,23)$, $(30,3)$: 2 points, one for the times and one for the heights. (b) $a=-20$ and $d=23$: 1 point. $b=\frac{2\pi}{30}=\frac\pi{15}$: 1 point. (c) $h$ is increasing: 1 point. Its rate is increasing, because the graph is concave up: 1 point.'''),
(r'''No calculator. (a) Show that $\dfrac{\sin2x}{1+\cos2x}=\tan x$ where both sides are defined. (b) Solve $2\cos^2x-1=\cos x$ for $0\leq x<2\pi$. (c) Give the exact value of $\arcsin\left(-\frac{\sqrt2}2\right)$.''',
r'''(a) $\frac{2\sin x\cos x}{1+2\cos^2x-1}$: 1 point. $=\frac{2\sin x\cos x}{2\cos^2x}=\tan x$: 1 point. (b) $(2\cos x+1)(\cos x-1)=0$: 1 point. $x=0,\;\frac{2\pi}3,\;\frac{4\pi}3$: 2 points. (c) $-\frac\pi4$: 1 point.''')],
10:[(r'''$r=1+2\sin\theta$. (a) Find $r$ at $\theta=0$, $\frac\pi2$ and $\frac{7\pi}6$. (b) Find the average rate of change of $r$ from $\theta=0$ to $\theta=\frac\pi2$. (c) From $\theta=\frac{7\pi}6$ to $\theta=\frac{3\pi}2$, does the point move closer to the origin or farther away? Give a reason. (d) What is the greatest distance from the origin?''',
r'''(a) 1, 3 and 0: 1 point. (b) $\frac{3-1}{\pi/2}=\frac4\pi$: 2 points. (c) Farther away: 1 point. $r$ goes from 0 to $-1$: it is negative and decreasing, so $|r|$ increases: 1 point. (d) 3: 1 point.'''),
(r'''$P$ is the point $\left(-2,2\sqrt3\right)$. (a) Give polar coordinates of $P$ with $r>0$ and $0\leq\theta<2\pi$. (b) Give polar coordinates of $P$ with $r<0$. (c) Write $-2+2\sqrt3\,i$ in polar form. (d) Write $r=4\cos\theta$ in $x$ and $y$, and name the graph.''',
r'''(a) $\left(4,\frac{2\pi}3\right)$: 2 points. (b) $\left(-4,\frac{5\pi}3\right)$: 1 point. (c) $4\left(\cos\frac{2\pi}3+i\sin\frac{2\pi}3\right)$: 1 point. (d) $x^2+y^2=4x$: 1 point. A circle with center $(2,0)$ and radius 2: 1 point.''')]}
_g=r'''\newline\pgx[xmin=-4.6,xmax=4.8,ymin=-3.7,ymax=3.7,xtick={-4,...,4},ytick={-3,...,3},width=7.4cm,height=5.4cm]{\addplot[navy,thick] coordinates {(-4,-1)(-2,3)(1,-3)(4,3)};\pdot{(-4,-1)(-2,3)(1,-3)(4,3)}}'''
F={1:[('P06-01',r'''\ptab{c|c|c|c|c}{x&0&1&2&3&4\\\hline f(x)&9&5&3&2&1}\newline The function $f$ is decreasing on $[0,4]$, and the table gives some of its values. The function $g$ is $g(x)=3\ln(x+1)-2$. Let $h(x)=g(f(x))$.\par
(A)~(i)~Find $h(2)$, to three decimal places. (ii)~Find every $x$ in $[0,4]$ with $f(x)=5$.\par
(B)~(i)~Find every $x$ with $g(x)=1$, to three decimal places. (ii)~Describe the end behavior of $g$ to the right with a limit.\par
(C)~(i)~Does $f$ have an inverse function on $[0,4]$? (ii)~Give a reason.''',
r'''(A)(i) $h(2)=g(3)=3\ln4-2\approx2.159$. (ii) Only $x=1$. (B)(i) $\ln(x+1)=1$, $x=e-1\approx1.718$. (ii) $\lim_{x\to\infty}g(x)=\infty$. (C)(i) Yes. (ii) $f$ is decreasing on $[0,4]$, so no two inputs have the same output. One point for each of the six parts.'''),
('P06-02',r'''A town has 5 million people. A new library app had 40 thousand users when it opened ($t=0$) and 95 thousand users after 5 months. The number of users, in thousands, is modeled by $U(t)=ab^t$.\par
(A)~(i)~Write two equations that can be used to find $a$ and $b$. (ii)~Find $a$ and $b$.\par
(B)~(i)~Find the average rate of change of $U$ from $t=0$ to $t=5$, with units. (ii)~Use this rate to estimate $U(3)$. (iii)~Is the estimate greater or less than the value of the model? Give a reason with the shape of the graph.\par
(C)~Explain why the model cannot be right at $t=60$.''',
r'''(A)(i) $ab^0=40$ and $ab^5=95$. (ii) $a=40$, $b=\left(\frac{95}{40}\right)^{1/5}\approx1.189$. (B)(i) $\frac{95-40}5=11$ thousand users per month. (ii) $40+11(3)=73$ thousand. (iii) Greater. The graph is concave up, so between 0 and 5 the secant line is above it. (The model gives about 67.2.) (C) $U(60)$ is more than 1 billion people, and the town has 5 million. One point for each of the six parts.'''),
('P06-03',r'''A water wheel has a radius of 6 feet. Its center is 4 feet above the water. It turns at a constant speed, one turn every 8 seconds. At $t=0$ a mark on the rim is at its highest point. Let $h(t)$ be the height of the mark above the water in feet. Below the water, $h$ is negative.\par
(A)~The graph of $h$ has five key points $F$, $G$, $J$, $K$, $P$: a maximum at $F$, then the midline, a minimum, the midline, and the next maximum at $P$. Give their coordinates.\par
(B)~Write $h(t)=a\sin(b(t+c))+d$. Find $a$, $b$, $c$ and $d$.\par
(C)~Look at the interval from $G$ to $J$. (i)~Is $h$ increasing or decreasing? (ii)~Is the rate of change of $h$ increasing or decreasing?''',
r'''(A) $F(0,10)$, $G(2,4)$, $J(4,-2)$, $K(6,4)$, $P(8,10)$: 1 point for the times, 1 point for the heights. (B) $a=6$ and $d=4$: 1 point. $b=\frac{2\pi}8=\frac\pi4$ and $c=2$: 1 point. (Other values of $c$ are right too, such as $-6$.) (C)(i) Decreasing: 1 point. (ii) Increasing, because the graph is concave up there: 1 point.'''),
('P06-04',r'''(A)~(i)~Solve $3^{2x-1}=27$. (ii)~Solve $\log_2x+\log_2(x-2)=3$.\par
(B)~(i)~Write $3\ln x-\ln(4x)+\ln8$ as one logarithm, for $x>0$. (ii)~Write $\dfrac{\sec x-\cos x}{\sin x}$ with only one trigonometric function.\par
(C)~Find all solutions of $2\sin^2x+\sin x-1=0$ in $[0,2\pi)$.''',
r'''(A)(i) $2x-1=3$, $x=2$: 1 point. (ii) $x(x-2)=8$; $x=4$, because $-2$ is not in the domain: 1 point. (B)(i) $\ln\frac{8x^3}{4x}=\ln(2x^2)$: 1 point. (ii) $\frac{1-\cos^2x}{\cos x\sin x}=\frac{\sin x}{\cos x}=\tan x$: 1 point. (C) $(2\sin x-1)(\sin x+1)=0$: 1 point. $x=\frac\pi6,\;\frac{5\pi}6,\;\frac{3\pi}2$: 1 point.''')],
2:[('P06-01',r'''The graph of $f$ on $[-4,4]$ is made of three line segments, as shown. The function $g$ is $g(x)=x^3-5x+2$. Let $h(x)=g(f(x))$.'''+_g+r'''\par
(A)~(i)~Find $h(-2)$. (ii)~Find every zero of $f$.\par
(B)~(i)~Find every zero of $g$, to three decimal places. (ii)~Describe the end behavior of $g$ to the left with a limit.\par
(C)~(i)~Does $f$ have an inverse function on $[-4,4]$? (ii)~Give a reason.''',
r'''(A)(i) $h(-2)=g(3)=27-15+2=14$. (ii) $x=-3.5,\;-0.5,\;2.5$. (B)(i) $x\approx-2.414,\;0.414,\;2$. (ii) $\lim_{x\to-\infty}g(x)=-\infty$. (C)(i) No. (ii) $f(-3.5)=f(-0.5)=0$, so two inputs have the same output. One point for each of the six parts.'''),
('P06-02',r'''A student measures a bean plant. It is 6 cm tall after 1 week and 20 cm tall after 10 weeks. The height in centimeters after $t$ weeks is modeled by $S(t)=a+b\ln t$ for $t>0$.\par
(A)~(i)~Write two equations that can be used to find $a$ and $b$. (ii)~Find $a$ and $b$.\par
(B)~(i)~Find the average rate of change of $S$ from $t=1$ to $t=10$, with units. (ii)~Use this rate to estimate $S(4)$. (iii)~Is the estimate greater or less than the value of the model? Give a reason with the shape of the graph.\par
(C)~Explain why the model cannot be right for values of $t$ very close to 0.''',
r'''(A)(i) $a+b\ln1=6$ and $a+b\ln10=20$. (ii) $a=6$, $b=\frac{14}{\ln10}\approx6.080$. (B)(i) $\frac{20-6}{10-1}\approx1.556$ cm per week. (ii) $6+3\cdot\frac{14}9\approx10.667$ cm. (iii) Less. The graph is concave down, so between 1 and 10 the secant line is below it. (The model gives about 14.429.) (C) For $t$ less than about 0.373 the model gives a negative height. One point for each of the six parts.'''),
('P06-03',r'''A bicycle wheel has a radius of 14 inches. It turns at a constant speed, 2 turns every second. A dot of paint on the tire touches the ground at $t=0$ seconds. Let $h(t)$ be the height of the dot above the ground in inches.\par
(A)~The graph of $h$ has five key points $F$, $G$, $J$, $K$, $P$: a minimum at $F$, then the midline, a maximum, the midline, and the next minimum at $P$. Give their coordinates.\par
(B)~Write $h(t)=a\sin(b(t+c))+d$ with $a>0$. Find $a$, $b$, $c$ and $d$.\par
(C)~Look at the interval from $J$ to $K$. (i)~Is $h$ increasing or decreasing? (ii)~Is the rate of change of $h$ increasing or decreasing?''',
r'''(A) $F(0,0)$, $G\left(\frac18,14\right)$, $J\left(\frac14,28\right)$, $K\left(\frac38,14\right)$, $P\left(\frac12,0\right)$: 1 point for the times, 1 point for the heights. (B) $a=14$ and $d=14$: 1 point. $b=\frac{2\pi}{1/2}=4\pi$ and $c=-\frac18$: 1 point. (Other values of $c$ are right too, such as $\frac38$.) (C)(i) Decreasing: 1 point. (ii) Decreasing, because the graph is concave down there: 1 point.'''),
('P06-04',r'''(A)~(i)~Solve $4^{x+1}=\dfrac18$. (ii)~Solve $\ln(x+3)-\ln x=\ln4$.\par
(B)~(i)~Write $\dfrac{4\cdot8^x}{2^x}$ in the form $a\cdot b^x$. (ii)~Write $(1-\cos^2x)\csc x\cot x$ with only one trigonometric function.\par
(C)~Find all solutions of $2\cos2x=\sqrt3$ in $[0,\pi)$.''',
r'''(A)(i) $2x+2=-3$, $x=-\frac52$: 1 point. (ii) $\frac{x+3}x=4$, $x=1$: 1 point. (B)(i) $4\cdot4^x$: 1 point. (ii) $\sin^2x\cdot\frac1{\sin x}\cdot\frac{\cos x}{\sin x}=\cos x$: 1 point. (C) $\cos2x=\frac{\sqrt3}2$, so $2x=\frac\pi6$ or $\frac{11\pi}6$: 1 point. $x=\frac\pi{12},\;\frac{11\pi}{12}$: 1 point.''')]}
if __name__=='__main__':
    assert [d/2 for d in diffs([5,13,19,23])]==[4,3,2]
    f=x**2-6*x+2;eq(roc(f,1,4),-1);eq((-x-2).subs(x,1),f.subs(x,1));eq(expand(f.subs(x,x+1)-f),2*x-5)
    f=x**3-x**2-8*x+12;eq(expand((x-2)**2*(x+3)),f);assert solve_univariate_inequality(f<0,x,relational=False)==Interval.open(-oo,-3)
    p=-(x**2+4)*(x-3)**2;assert p.subs(x,0)==-36 and p.subs(x,2*I)==0 and end(p)==-oo and end(p,-1)==-oo
    r=(2*x**2-2*x-12)/(x**2-9);eq(L(r,3),R(5,3));assert limit(r,x,-3,'-')==oo and limit(r,x,-3,'+')==-oo and end(r)==2;eq(r.subs(x,-2),0);assert r.subs(x,-4)>0 and r.subs(x,-R(5,2))<0 and r.subs(x,0)>0 and r.subs(x,5)>0
    g=(x**2+3*x-1)/(x-1);eq(x+4+3/(x-1),g);assert limit(g,x,1,'+')==oo
    V=x*(24-2*x)*(18-2*x);s=[v for v in solve(diff(V,x)) if v<9][0];near(s,3.394);near(V.subs(x,s),654.98,.01)
    C=lambda t:5 if t<=1 else 5+3*(t-1) if t<=9 else 29;assert C(6)==20 and C(9)==29 and (C(9)-C(1))/8==3;near(24/23,1.04,.006)
    A=lambda n:30000+1500*n;B=lambda n:30000*1.04**n;near(A(5)-B(5),1000.41,.006);assert [n for n in range(1,60) if B(n)>A(n)][0]==12;near(B(12),48030.97,.006)
    assert set(rats([48,24,12,6]))=={R(1,2)};near(1-.5**.5,.293)
    f=2*exp(x-1)+3;eq(simplify(f.subs(x,1+log((x-3)/2))),x);near(1+math.log(4),2.386);eq(f.subs(x,1+log(4)),11);assert end(f,-1)==3
    eq(3**2-1,8);eq(log(8,2),3);eq(4*2,8);eq(log(16,2),4)
    near(.5**.1,.933);near(22+64*.5**2,38);eq(54+10*R(-32,10),22)
    for v,w in zip([10,16,24,38],[0,.5,-.025,.76]):near(v-10*1.55**[10,16,24,38].index(v),w,.002)
    near(math.log10(1.55),.190);a=5*pi/6;eq(sin(a),R(1,2));eq(cos(a),-sqrt(3)/2);eq(tan(a),-sqrt(3)/3);eq(sec(a),-2*sqrt(3)/3);eq(csc(a),2);eq(6*cos(a),-3*sqrt(3))
    y_=3*cos(2*x)-1;assert [y_.subs(x,pi*R(i,4)) for i in range(5)]==[2,-1,-4,-1,2]
    h_=-20*cos(pi*t/15)+23;assert [h_.subs(t,R(15*i,2)) for i in range(5)]==[3,23,43,23,3];assert diff(h_,t,2).subs(t,3)>0
    eq(simplify(sin(2*x)/(1+cos(2*x))-tan(x)),0);assert all(simplify(2*cos(v)**2-1-cos(v))==0 for v in(0,2*pi/3,4*pi/3));assert asin(-sqrt(2)/2)==-pi/4
    r=1+2*sin(x);assert [r.subs(x,v) for v in(0,pi/2,7*pi/6,3*pi/2)]==[1,3,0,-1];eq(roc(r,0,pi/2),4/pi)
    z=-2+2*sqrt(3)*I;eq(Abs(z),4);eq(arg(z),2*pi/3);eq(-4*cos(5*pi/3),-2);eq(-4*sin(5*pi/3),2*sqrt(3))
    near(3*math.log(4)-2,2.159);near(math.e-1,1.718);b=(95/40)**.2;near(b,1.189);near(40*b**3,67.2,.05);assert 40*b**60>1e6
    h_=6*sin(pi/4*(t+2))+4;assert [h_.subs(t,2*i) for i in range(5)]==[10,4,-2,4,10] and diff(h_,t,2).subs(t,3)>0;eq(simplify(6*sin(pi/4*(t-6))+4-h_),0)
    eq(3**3,27);eq(4*2,8);assert all(simplify(2*sin(v)**2+sin(v)-1)==0 for v in(pi/6,5*pi/6,3*pi/2));near(3*math.log(1.7)-math.log(6.8)+math.log(8),math.log(2*1.7**2));near((1/math.cos(.7)-math.cos(.7))/math.sin(.7),math.tan(.7),1e-9)
    G=x**3-5*x+2;eq(G.subs(x,3),14);close(Poly(G).nroots(),[-2.414,.414,2]);B=14/math.log(10);near(B,6.080);near(14/9,1.556);near(6+42/9,10.667);near(6+B*math.log(4),14.429);near(math.exp(-6/B),.373)
    for X,(p,q_),(r_,s) in((-3.5,(-4,-1),(-2,3)),(-.5,(-2,3),(1,-3)),(2.5,(1,-3),(4,3))):near(q_+(X-p)*(s-q_)/(r_-p),0,1e-9)
    h_=14*sin(4*pi*(t-R(1,8)))+14;assert [h_.subs(t,R(i,8)) for i in range(5)]==[0,14,28,14,0] and diff(h_,t,2).subs(t,R(5,16))<0;eq(simplify(14*sin(4*pi*(t+R(3,8)))+14-h_),0)
    eq(4**R(-3,2),R(1,8));eq(R(4),4);near(4*8**1.3/2**1.3,4*4**1.3,1e-9);near(math.sin(.7)*math.cos(.7)/math.sin(.7),math.cos(.7));assert all(simplify(2*cos(2*v)-sqrt(3))==0 for v in(pi/12,11*pi/12))
    print('written questions ok')
