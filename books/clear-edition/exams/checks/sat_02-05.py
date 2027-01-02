from _sat import *
F=Rational
def lin(p1,p2):
    q=F(p2[1]-p1[1],p2[0]-p1[0]);return expand(q*(x-p1[0])+p1[1])
P("A tank has 30 L and gains 4 L each minute. Write $V$ after $t$ minutes.","$V=4t+30$",True)
P("$f(x)=5x-8$. Find $f(3)$.","7",5*3-8)
P("$f(x)=5x-8$. Find $x$ when $f(x)=22$.","6",solve(5*x-8-22,x)[0])
P("$f$ is linear, $f(0)=4$ and $f(6)=22$. Find the slope.","3",lin((0,4),(6,22)).coeff(x))
P("A line passes through $(2,9)$ and $(6,1)$. Write $y$ in terms of $x$.","$y=-2x+13$",lin((2,9),(6,1)))
P("$y=-4x+48$. Find the $x$-intercept.","12",solve(-4*x+48,x)[0])
P("$f$ is linear, $f(1)=6$ and $f(4)=15$. Find $f(10)$.","33",lin((1,6),(4,15)).subs(x,10))
M("The pay for $h$ hours is $P=16h+25$ dollars. What does 16 mean?","the pay rises \\$16 for each hour",["the pay for 0 hours is \\$16","the work takes 16 hours","the pay is \\$16 for 25 hours"],True,'16 multiplies $h$')
M("A linear function has $f(2)=10$ and $f(5)=4$. Which is $f(x)$?","$-2x+14$",["$2x+6$","$-2x+10$","$-\\frac12x+11$"],lin((2,10),(5,4)),'$m=-2$; $10=-4+b$')
M("$x$: 0, 3, 6, 9. $y$: 50, 44, 38, 32. Which equation fits?","$y=50-2x$",["$y=50-6x$","$y=44-2x$","$y=50-3x$"],lin((0,50),(3,44)) if lin((0,50),(9,32))==lin((3,44),(6,38)) else 0,'down 6 for each 3 in $x$')
M("In 2010 a town had 8,200 people. In 2020 it had 9,700. The growth is steady. How many people will it have in 2026?","10,600",["11,200","9,850","10,300"],9700+6*150,'150 people a year')
M("A battery has $100-8h$ percent of its power after $h$ hours. After how many hours is it empty?","12.5",["8","92","100"],F(100,8),'$100-8h=0$')
M("The line in the $xy$-plane has slope $\\frac34$ and passes through $(0,-2)$. Which point is on it?","$(8,4)$",["$(4,3)$","$(3,2)$","$(-2,0)$"],True,'$\\frac34\\cdot8-2=4$')
assert [F(3,4)*u-2==w for u,w in((8,4),(4,3),(3,2),(-2,0))]==[1,0,0,0]
M("$C(n)=3.5n+200$ is the cost in dollars to make $n$ cups. What does $C(100)=550$ mean?","100 cups cost \\$550 to make",["550 cups cost \\$100 to make","each cup costs \\$5.50","100 cups are sold for \\$550"],F(7,2)*100+200==550,'the input is cups; the output is dollars')
M("When $x$ goes up by 4, a linear $y$ goes down by 10. What is the slope?","$-\\frac52$",["$-\\frac25$","$\\frac52$","$-10$"],F(-10,4),'change in $y$ over change in $x$')
M("Which table is linear?","$x$: 1, 2, 5; $y$: 4, 7, 16",["$x$: 1, 2, 3; $y$: 2, 4, 8","$x$: 1, 2, 5; $y$: 4, 7, 10","$x$: 0, 1, 2; $y$: 0, 1, 4"],lin((1,4),(2,7))==lin((2,7),(5,16)) and lin((1,4),(2,7))!=lin((2,7),(5,10)),'$\\frac31=\\frac93$')
M("$f$ is linear. $f(4)-f(1)=12$. What is $f(9)-f(2)$?","28",["19","24","36"],7*F(12,3),'the slope is 4; $x$ moves 7')
M("The graph of $y=mx+6$ passes through $(3,0)$. What is $m$?","$-2$",["2","$-3$","$\\frac12$"],solve(3*m+6,m)[0],'$0=3m+6$')
M("A taxi costs \\$3 to start and \\$1.80 for each km. Which expression is the \\emph{mean} cost for each km of a ride of $k$ km?","$1.8+\\frac3k$",["$4.8$","$1.8k+3$","$3+\\frac{1.8}{k}$"],(F(9,5)*k+3)/k,'divide $1.8k+3$ by $k$')
M("$g(x)=f(x)+5$ and $f(x)=2x-1$. What is $g(3)$?","10",["5","15","9"],2*3-1+5,'$f(3)=5$, then add 5')
assert lin((2,11),(5,20))==3*x+5 and lin((3,7),(7,1)).subs(x,0)==F(23,2) and lin((2,17),(5,F(25,2))).subs(x,0)==20
finish('exams/sat/02-05.tex',25)
