from api import *
rt=lambda e,v=x: set(solve(e,v))
sq=sp.sqrt
same=lambda u,v: expand(u-v)==0
eq=lambda u,v: simplify(u-v)==0
ss=lambda *e: set(solve(list(e),[x,y]))
H=r'\rule[-17pt]{0pt}{41pt}'

T('04-01',split=3)
R(r'Factorise first. Cancel only \textbf{factors}. To add or subtract, use the LCD. A fraction is undefined when its bottom is 0, so reject any value that makes a bottom 0.')
F(r'Solve $\dfrac{4}{x}+\dfrac{1}{x-1}=3$.', [
 (r'4(\blk)+x=3x(x-1)', r'Multiply every term by the LCD, $x(x-1)$.'),
 (r'5x-4=3x^2-3x', r'Expand and combine.'),
 (r'3x^2-\blk x+4=0', r'Make one side 0.'),
 (r'(3x-2)(x-\blk)=0', r'Factorise.'),
 (r'x=\tfrac23\ \text{or}\ x=\blk', r'Neither value makes a bottom 0.')], ['$x-1$','8','2','2'])
assert rt(4/x+1/(x-1)-3)=={Rational(2,3),2}
P(r'Simplify $\dfrac{18a^3b}{24ab^2}$.', r'$\dfrac{3a^2}{4b}$', eq(18*a_**3*b_/(24*a_*b_**2),3*a_**2/(4*b_)))
P(r'For which value of $x$ is $\dfrac{5}{2x-9}$ undefined?', r'$x=\dfrac92$', solve(2*x-9)==[Rational(9,2)])
P(r'Simplify $\dfrac{x^2-49}{x^2+9x+14}$.', r'$\dfrac{x-7}{x+2}$', eq((x**2-49)/(x**2+9*x+14),(x-7)/(x+2)))
P(r'Multiply $\dfrac{x+3}{4x}\times\dfrac{8x^2}{x^2-9}$.', r'$\dfrac{2x}{x-3}$', eq((x+3)/(4*x)*8*x**2/(x**2-9),2*x/(x-3)))
P(r'Divide $\dfrac{x^2-5x}{6}\div\dfrac{x-5}{9}$.', r'$\dfrac{3x}{2}$', eq((x**2-5*x)/6/((x-5)/9),3*x/2))
P(r'Write $\dfrac{3}{x+2}+\dfrac{2}{x-3}$ as one fraction.', r'$\dfrac{5x-5}{(x+2)(x-3)}$', eq(3/(x+2)+2/(x-3),(5*x-5)/((x+2)*(x-3))))
P(r'Write $\dfrac{7}{x-4}-\dfrac{2x-1}{x-4}$ \rule[-15pt]{0pt}{0pt}as one fraction. Then simplify.', r'$\dfrac{8-2x}{x-4}=-2$', eq(7/(x-4)-(2*x-1)/(x-4),-2))
P(r'Solve $\dfrac{x-1}{4}+\dfrac{x+3}{6}=3$.', r'$x=\dfrac{33}{5}$', solve((x-1)/4+(x+3)/6-3)==[Rational(33,5)])
P(r'(WAEC style) Solve $\dfrac{12}{x}-\dfrac{12}{x+2}=1$.', r'$x=4$ or $x=-6$', rt(12/x-12/(x+2)-1)=={4,-6})
P(r'(JAMB style) Simplify $\dfrac{1}{x-1}-\dfrac{1}{x+1}$.\wbopts{$\dfrac{2}{x^2-1}$}{0}{$\dfrac{-2}{x^2-1}$}{$\dfrac{2x}{x^2-1}$}', r'A, $\dfrac{2}{x^2-1}$', eq(1/(x-1)-1/(x+1),2/(x**2-1)))
M(r'\rule[-15pt]{0pt}{0pt}Ngozi wrote $\dfrac{x+6}{6}=x$, because the 6s cancel. What went wrong? Test $x=6$. Then write the fraction as two fractions.', r'6 is a term of the top, not a factor. $x=6$ gives 2, not 6. $\frac{x+6}{6}=\frac x6+1$', eq((x+6)/6,x/6+1) and (6+6)/6==2)
W(r'A nurse drives 60 km to a clinic. The trip back is 10 km/h slower and takes half an hour longer. Write an equation and find the speed on the way there.', r'$\frac{60}{x-10}-\frac{60}{x}=\frac12$; 40 km/h', [k for k in rt(60/(x-10)-60/x-Rational(1,2)) if k>10]==[40])
W(r'A tap fills a tank in 6 hours. A second tap fills it in 3 hours. Both are open. How long does the tank take to fill?', r'2 hours', 1/(Q(1,6)+Q(1,3))==2)
X(r'Simplify $\frac{x^2-9}{x+3}$.', r'$x-3$', eq((x**2-9)/(x+3),x-3))
X(r'For which $x$ is $\frac{4}{x-8}$ undefined?', r'$x=8$', solve(x-8)==[8])
X(r'Write $\frac2x+\frac3{2x}$ as one fraction.', r'$\frac{7}{2x}$', eq(2/x+3/(2*x),Rational(7,2)/x))

f=lambda p,k: p.subs(x,k)
T('04-02',split=3)
R(r'Divide $f(x)$ by $(x-c)$: the remainder is $f(c)$. If $f(c)=0$, then $(x-c)$ is a factor. For $(x+c)$, use $f(-c)$.')
F(r'Factorise $f(x)=x^3-7x+6$.', [
 (r'f(1)=1-7+6=\blk', r'So $(x-1)$ is a factor.'),
 (r'f(x)=(x-1)(x^2+x-\blk)', r'Divide $f(x)$ by $(x-1)$.'),
 (r'=(x-1)(x+\blk)(x-\blk)', r'Factorise the quadratic.')], ['0','6','3','2'])
assert same((x-1)*(x+3)*(x-2),x**3-7*x+6)
P(r'Find the remainder when $x^3+2x^2-5x+1$ is divided by $(x-2)$.', r'7', f(x**3+2*x**2-5*x+1,2)==7)
P(r'Find the remainder when $2x^3-x+4$ is divided by $(x+1)$.', r'3', f(2*x**3-x+4,-1)==3)
P(r'Find the remainder when $4x^2-6x+9$ is divided by $(2x-1)$.', r'7', f(4*x**2-6*x+9,Rational(1,2))==7)
P(r'Is $(x-3)$ a factor of $x^3-4x^2+x+6$? Show how you know.', r'Yes: $f(3)=27-36+3+6=0$', f(x**3-4*x**2+x+6,3)==0)
P(r'$(x-2)$ is a factor of $x^3+kx-14$. Find $k$.', r'$k=3$', solve(8+2*a_-14)==[3])
P(r'Divide $x^3+3x^2-6x-8$ by $(x+4)$.', r'$x^2-x-2$', same((x+4)*(x**2-x-2),x**3+3*x**2-6*x-8))
P(r'Use Problem 6. Solve $x^3+3x^2-6x-8=0$.', r'$x=-4$, $-1$ or 2', rt(x**3+3*x**2-6*x-8)=={-4,-1,2})
P(r'Factorise $2x^3+x^2-13x+6$ completely. Try $x=2$ first.', r'$(x-2)(2x-1)(x+3)$', same((x-2)*(2*x-1)*(x+3),2*x**3+x**2-13*x+6))
P(r'(WAEC style) $x^3+ax^2+bx-6$ has factors $(x-1)$ and $(x+2)$. Find $a$ and $b$.', r'$a=4$, $b=1$', solve([1+a_+b_-6,-8+4*a_-2*b_-6],[a_,b_])=={a_:4,b_:1})
P(r'(JAMB style) $x^2+px+10$ leaves a remainder of 4 when it is divided by $(x-3)$. Find $p$.\wbopts{$-5$}{$-3$}{3}{5}', r'A, $-5$', solve(9+3*a_+10-4)==[-5])
M(r'To find the remainder when $x^2+5x$ is divided by $(x+2)$, Dele used $f(2)=14$. What went wrong? Write the correct answer.', r'$x+2=0$ gives $x=-2$. $f(-2)=4-10=-6$', f(x**2+5*x,-2)==-6 and f(x**2+5*x,2)==14)
W(r'The volume of a wooden box is $x^3+9x^2+26x+24$ cm$^3$. One side is $(x+2)$ cm. Find expressions for the other two sides.', r'$(x+3)$ cm and $(x+4)$ cm', same((x+2)*(x+3)*(x+4),x**3+9*x**2+26*x+24))
X(r'Find the remainder when $x^2-3x+8$ is divided by $(x-5)$.', r'18', f(x**2-3*x+8,5)==18)
X(r'Is $(x+1)$ a factor of $x^3+1$? Give a reason.', r'Yes: $(-1)^3+1=0$', f(x**3+1,-1)==0)
X(r'$(x-1)$ is a factor of $x^2+kx-7$. Find $k$.', r'$k=6$', solve(1+a_-7)==[6])

T('04-03',split=3)
R(r'Make one side 0. Factorise. Set each factor equal to 0. \; If the roots are $r$ and $s$, an equation is $x^2-(r+s)x+rs=0$.')
F(r'Solve $3x^2-10x=8$.', [
 (r'3x^2-10x-\blk=0', r'Make one side 0.'),
 (r'3x^2-12x+\blk x-8=0', r'$3\times(-8)=-24$: use $-12$ and $+2$.'),
 (r'(x-\blk)(3x+2)=0', r'Factor each pair.'),
 (r'x=\blk\ \text{or}\ x=-\tfrac23', r'Set each factor equal to 0.')], ['8','2','4','4'])
assert rt(3*x**2-10*x-8)=={4,Rational(-2,3)}
P(r'Solve $x^2+11x+28=0$.', r'$x=-4$ or $x=-7$', rt(x**2+11*x+28)=={-4,-7})
P(r'$x^2-13x+36=0$', r'$x=4$ or $x=9$', rt(x**2-13*x+36)=={4,9})
P(r'$x^2+4x-32=0$', r'$x=4$ or $x=-8$', rt(x**2+4*x-32)=={4,-8})
P(r'$9x^2-12x=0$', r'$x=0$ or $x=\dfrac43$', rt(9*x**2-12*x)=={0,Rational(4,3)})
P(r'$16x^2-25=0$', r'$x=\pm\dfrac54$', rt(16*x**2-25)=={Rational(5,4),Rational(-5,4)})
P(r'$2x^2+11x+12=0$', r'$x=-\dfrac32$ or $x=-4$', rt(2*x**2+11*x+12)=={Rational(-3,2),-4})
P(r'$(x-3)(x+2)=14$', r'$x=5$ or $x=-4$', rt((x-3)*(x+2)-14)=={5,-4})
P(r'Write a quadratic equation with roots 7 and $-3$.', r'$x^2-4x-21=0$', rt(x**2-4*x-21)=={7,-3})
P(r'(WAEC style) Write a quadratic equation with whole-number coefficients and roots $\frac12$ and $-\frac34$.', r'$8x^2+2x-3=0$', rt(8*x**2+2*x-3)=={Rational(1,2),Rational(-3,4)})
P(r'(JAMB style) One root of $x^2-9x+k=0$ is 2. Find the other root.\wbopts{$-7$}{7}{11}{14}', r'B, 7', rt(x**2-9*x-(4-18))=={2,7})
M(r'Kemi solved $x^2=6x$ by dividing both sides by $x$. Kemi wrote $x=6$. What went wrong? Write the correct answer.', r'$x$ can be 0, and you cannot divide by 0. A root was lost. $x(x-6)=0$: $x=0$ or $x=6$', rt(x**2-6*x)=={0,6})
W(r'A garden is 5 m longer than it is wide. Its area is 84 m$^2$. Find its length and width.', r'12 m by 7 m', [k for k in rt(x*(x+5)-84) if k>0]==[7])
W(r'About 1{,}200 years ago al-Khwarizmi in Baghdad wrote a famous book on equations like $x^2+10x=39$. Find both roots. Al-Khwarizmi gave only the positive one. Which is it?', r'$x=3$ or $x=-13$; it is 3', rt(x**2+10*x-39)=={3,-13})
X(r'Solve $x^2-2x-15=0$.', r'$x=5$ or $x=-3$', rt(x**2-2*x-15)=={5,-3})
X(r'Solve $4x^2=9$.', r'$x=\pm\frac32$', rt(4*x**2-9)=={Rational(3,2),Rational(-3,2)})
X(r'Write a quadratic equation with roots 2 and 6.', r'$x^2-8x+12=0$', rt(x**2-8*x+12)=={2,6})

T('04-04',split=3)
R(r'Halve the coefficient of $x$. Square it. Add it to both sides. \; $x^2+bx+\left(\dfrac b2\right)^2=\left(x+\dfrac b2\right)^2$. \; $a(x+p)^2+q$ has its least or greatest value, $q$, at $x=-p$.')
F(r'Solve $x^2-10x+18=0$. Leave the answer in surd form.', [
 (r'x^2-10x=\blk', r'Move the constant.'),
 (r'x^2-10x+\blk=-18+25', r'Half of $-10$ is $-5$. Its square is 25.'),
 (r'(x-\blk)^2=\blk', r'Write the left side as a square.'),
 (r'x=5\pm\sqrt{\blk}', r'Find the square roots. Add 5.')], ['$-18$','25','5','7','7'])
assert rt(x**2-10*x+18)=={5+sq(7),5-sq(7)}
P(r'What must be added to $x^2+22x$ to make a perfect square?', r'121', same(x**2+22*x+121,(x+11)**2))
P(r'What must be added to $x^2-3x$ to make a perfect square?', r'$\dfrac94$', same(x**2-3*x+Rational(9,4),(x-Rational(3,2))**2))
P(r'Solve $x^2+4x-21=0$ by completing the square.', r'$x=3$ or $x=-7$', same((x+2)**2-25,x**2+4*x-21) and rt((x+2)**2-25)=={3,-7})
P(r'Solve $x^2-6x+4=0$ by completing the square. Use surds.', r'$x=3\pm\sqrt5$', rt(x**2-6*x+4)=={3+sq(5),3-sq(5)})
P(r'Solve $x^2+8x+3=0$ by completing the square. Give 2 decimal places.', r'$x=-0.39$ or $x=-7.61$', sorted(round(float(k),2) for k in rt(x**2+8*x+3))==[-7.61,-0.39])
P(r'Solve $2x^2-12x+7=0$. Divide by 2 first. Give 2 decimal places.', r'$x=5.35$ or $x=0.65$', sorted(round(float(k),2) for k in rt(2*x**2-12*x+7))==[0.65,5.35])
P(r'Write $x^2+6x+13$ in the form $(x+p)^2+q$. What is its least value?', r'$(x+3)^2+4$; 4', same((x+3)**2+4,x**2+6*x+13))
P(r'(WAEC style) Write $3x^2-12x+5$ in the form $a(x+p)^2+q$.', r'$3(x-2)^2-7$', same(3*(x-2)**2-7,3*x**2-12*x+5))
P(r'Find the greatest value of $9+4x-x^2$. For which $x$ is it?', r'13, at $x=2$', same(13-(x-2)**2,9+4*x-x**2))
P(r'(JAMB style) Which number makes $x^2-16x+k$ a perfect square?\wbopts{8}{16}{64}{256}', r'C, 64', same(x**2-16*x+64,(x-8)**2))
M(r'Bode wrote $x^2+8x+16=9$, so $x+4=3$ and $x=-1$. What went wrong? Write the correct answer.', r'9 has two square roots, 3 and $-3$. $x+4=\pm3$: $x=-1$ or $x=-7$', rt(x**2+8*x+7)=={-1,-7})
W(r'The height of a ball is $h=20t-5t^2$ metres after $t$ seconds. Complete the square. Find the greatest height and when the ball reaches it.', r'$h=20-5(t-2)^2$; 20 m after 2 seconds', same(20-5*(x-2)**2,20*x-5*x**2))
W(r'A farmer has 40 m of fence for a rectangular pen. If one side is $x$ m, the area is $x(20-x)$ m$^2$. Find the greatest area and the sides.', r'100 m$^2$; 10 m by 10 m', same(100-(x-10)**2,x*(20-x)))
X(r'What must be added to $x^2+18x$ to make a perfect square?', r'81', same(x**2+18*x+81,(x+9)**2))
X(r'Write $x^2-4x+9$ in the form $(x+p)^2+q$.', r'$(x-2)^2+5$', same((x-2)**2+5,x**2-4*x+9))
X(r'Solve $(x-1)^2=16$.', r'$x=5$ or $x=-3$', rt((x-1)**2-16)=={5,-3})

D=lambda a,b,c:b*b-4*a*c
T('04-05',split=3)
R(r'\rule[-15pt]{0pt}{0pt}$x=\dfrac{-b\pm\sqrt{b^2-4ac}}{2a}$. \quad $D=b^2-4ac$. \; $D>0$: two different real roots. \; $D=0$: equal roots. \; $D<0$: no real roots.')
F(r'Solve $2x^2-5x+1=0$ to 2 decimal places.', [
 (r'a=2,\; b=\blk,\; c=\blk', r'Read the coefficients with their signs.'),
 (r'D=(-5)^2-4(2)(1)=\blk', r'Work out the discriminant.'),
 (H+r'x=\dfrac{5\pm\sqrt{17}}{\blk}', r'$-b=5$ and $2a=4$'),
 (r'x\approx 2.28\ \text{or}\ x\approx\blk', r'$\sqrt{17}\approx 4.123$')], ['$-5$','1','17','4','0.22'])
assert sorted(round(float(k),2) for k in rt(2*x**2-5*x+1))==[0.22,2.28]
P(r'Solve $x^2+7x+5=0$ to 2 decimal places.', r'$x=-0.81$ or $x=-6.19$', sorted(round(float(k),2) for k in rt(x**2+7*x+5))==[-6.19,-0.81])
P(r'Solve $3x^2-2x-4=0$ to 2 decimal places.', r'$x=1.54$ or $x=-0.87$', sorted(round(float(k),2) for k in rt(3*x**2-2*x-4))==[-0.87,1.54])
P(r'Solve $x^2-4x-6=0$. Leave the answer in surd form.', r'$x=2\pm\sqrt{10}$', rt(x**2-4*x-6)=={2+sq(10),2-sq(10)})
P(r'Rearrange, then solve $5x=3-4x^2$ to 2 decimal places.', r'$x=0.44$ or $x=-1.69$', sorted(round(float(k),2) for k in rt(4*x**2+5*x-3))==[-1.69,0.44])
P(r'Find $D$ for $3x^2+x+2=0$. What are its roots like?', r'$D=-23$; no real roots', D(3,1,2)==-23)
P(r'Find $D$ for $4x^2-20x+25=0$. What are its roots like?', r'$D=0$; equal roots', D(4,-20,25)==0)
P(r'$x^2+kx+64=0$ has equal roots. Find $k$.', r'$k=\pm16$', rt(x**2-4*64)=={16,-16})
P(r'For which values of $k$ has $x^2-6x+k=0$ two different real roots?', r'$k<9$', all((D(1,-6,Q(k,2))>0)==(Q(k,2)<9) for k in range(-40,60)))
P(r'(WAEC style) $(k+1)x^2-8x+2=0$ has equal roots. Find $k$.', r'$k=7$', solve(64-8*(x+1))==[7])
P(r'(JAMB style) Which equation has no real roots?\wbopts{$x^2-5x+6=0$}{$x^2+2x+1=0$}{$x^2-3=0$}{$x^2+x+1=0$}', r'D, $x^2+x+1=0$', [D(*t)<0 for t in((1,-5,6),(1,2,1),(1,0,-3),(1,1,1))]==[False,False,False,True])
M(r'For $x^2-6x+2=0$, Aisha wrote $x=\dfrac{-6\pm\sqrt{28}}{2}$. What went wrong? Write the correct answer in surd form.', r'$b=-6$, so $-b=+6$. $x=\frac{6\pm\sqrt{28}}{2}=3\pm\sqrt7$', rt(x**2-6*x+2)=={3+sq(7),3-sq(7)})
W(r'A cyclist rides 60 km. At a speed 5 km/h faster, the ride takes 1 hour less. Write an equation and find the speed.', r'$x^2+5x-300=0$; 15 km/h', [k for k in rt(60/x-60/(x+5)-1) if k>0]==[15])
W(r'A stone thrown up is $h=2+12t-5t^2$ metres high after $t$ seconds. When does it hit the ground? Give 1 decimal place.', r'2.6 seconds', [round(float(k),1) for k in rt(2+12*x-5*x**2) if k>0]==[2.6])
X(r'Find the discriminant of $2x^2-3x-1=0$.', r'17', D(2,-3,-1)==17)
X(r'$x^2+10x+k=0$ has equal roots. Find $k$.', r'$k=25$', solve(100-4*x)==[25])
X(r'Solve $x^2-2x-5=0$. Leave surds.', r'$x=1\pm\sqrt6$', rt(x**2-2*x-5)=={1+sq(6),1-sq(6)})

T('04-06',split=3)
R(r'Make $x$ or $y$ the subject of the linear equation. Substitute it into the other equation. Solve the quadratic. Use the \textbf{linear} equation to find the partner of each root.')
F(r'Solve $y=x+2$ and $x^2+y^2=34$.', [
 (r'x^2+(x+\blk)^2=34', r'Substitute for $y$.'),
 (r'2x^2+4x-\blk=0', r'Expand. Make one side 0.'),
 (r'(x+\blk)(x-3)=0', r'Divide by 2. Factorise.'),
 (r'(3,\blk)\ \text{and}\ (-5,\blk)', r'Use $y=x+2$ for each root.')], ['2','30','5','5','$-3$'])
assert ss(y-x-2,x**2+y**2-34)=={(3,5),(-5,-3)}
P(r'Solve $y=2x$ and $y=x^2-3$.', r'$(3,6)$ and $(-1,-2)$', ss(y-2*x,y-x**2+3)=={(3,6),(-1,-2)})
P(r'Solve $y=x+4$ and $y=x^2-2x$.', r'$(4,8)$ and $(-1,3)$', ss(y-x-4,y-x**2+2*x)=={(4,8),(-1,3)})
P(r'Solve $x+y=9$ and $xy=14$.', r'$(2,7)$ and $(7,2)$', ss(x+y-9,x*y-14)=={(2,7),(7,2)})
P(r'Solve $x-y=1$ and $x^2+y^2=25$.', r'$(4,3)$ and $(-3,-4)$', ss(x-y-1,x**2+y**2-25)=={(4,3),(-3,-4)})
P(r'Solve $2x+y=7$ and $x^2+xy=6$.', r'$(1,5)$ and $(6,-5)$', ss(2*x+y-7,x**2+x*y-6)=={(1,5),(6,-5)})
P(r'Solve $x+y=8$ and $x^2-y^2=16$. Factorise the second equation.', r'$x=5$, $y=3$', ss(x+y-8,x**2-y**2-16)=={(5,3)})
P(r'Solve $3x-y=5$ and $9x^2-y^2=65$.', r'$x=3$, $y=4$', ss(3*x-y-5,9*x**2-y**2-65)=={(3,4)})
P(r'The line $y=4x+k$ touches the curve $y=x^2$. Find $k$. (Use $D=0$.)', r'$k=-4$', solve(16+4*x)==[-4])
P(r'(WAEC style) Solve $x+2y=5$ and $x^2+3y=7$.', r'$(1,2)$ and $\left(\frac12,\frac94\right)$', ss(x+2*y-5,x**2+3*y-7)=={(1,2),(Rational(1,2),Rational(9,4))})
P(r'(JAMB style) If $x-y=3$ and $x^2-y^2=33$, find $x+y$.\wbopts{7}{11}{30}{99}', r'B, 11', Q(33,3)==11)
M(r'For $y=x-1$ and $x^2+y^2=13$, Umar found $x=3$ or $x=-2$. Umar wrote $(3,-2)$ as the answer. What went wrong? Write the correct answers.', r'3 and $-2$ are two values of $x$. Each needs its own $y$: $(3,2)$ and $(-2,-3)$', ss(y-x+1,x**2+y**2-13)=={(3,2),(-2,-3)})
W(r'A rectangular solar panel has a perimeter of 34 dm and an area of 60 dm$^2$. Write two equations and find its sides.', r'$x+y=17$, $xy=60$; 5 dm by 12 dm', ss(x+y-17,x*y-60)=={(5,12),(12,5)})
W(r'Two square floors have areas that add up to 89 m$^2$. A side of one is 3 m longer than a side of the other. Find the sides.', r'5 m and 8 m', [p for p in ss(x-y-3,x**2+y**2-89) if p[1]>0]==[(8,5)])
X(r'Solve $x+y=11$ and $xy=24$.', r'$(3,8)$ and $(8,3)$', ss(x+y-11,x*y-24)=={(3,8),(8,3)})
X(r'Solve $y=x$ and $y=x^2-6$.', r'$(3,3)$ and $(-2,-2)$', ss(y-x,y-x**2+6)=={(3,3),(-2,-2)})
X(r'$x+y=6$ and $x^2-y^2=24$. Find $x-y$.', r'4', Q(24,6)==4)
