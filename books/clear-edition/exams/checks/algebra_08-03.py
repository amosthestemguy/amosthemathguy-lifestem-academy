from _alg import *
f=x**2+1;g=2*x-5;at=lambda e,u:sympify(e).subs(x,u)
assert at(f+g,3)==11 and at(f-g,3)==9 and at(f*g,-1)==-14 and at(f/g,-1)==-Rational(2,7) and expand(3*x**2-x-(x**2+4*x-7))==2*x**2-5*x+7 and expand((x-3)*(x**2+2*x))==x**3-x**2-6*x and expand(5*x-(2*x-3))==3*x+3
F=x/2+1;G=Abs(x-2)+1
assert [at(F,u) for u in(0,2,4)]==[1,2,3] and [at(G,u) for u in(0,2,4)]==[3,1,3] and at(F,Rational(4,3))==at(G,Rational(4,3)) and 15*20-(6*20+90)==90 and (40+20)/(5+1)==10
tf=dict(zip(range(5),(5,2,-1,4,0)));tg=dict(zip(range(5),(1,3,0,-2,4)))
assert tf[1]+tg[1]==5 and tf[3]*tg[3]==-8 and [u for u in tf if tf[u]>tg[u]]==[0,3]
a1='$f(x)=4x-1$ and $g(x)=x^2+2$. ';p1=4*x-1;q1=x**2+2
P(a1+'Find $(f+g)(2)$.','13',at(p1+q1,2))
P(a1+'Find $(f-g)(-1)$.','$-8$',at(p1-q1,-1))
P(a1+'Find $(fg)(3)$.','121',at(p1*q1,3))
P(a1+r'Find $\left(\frac fg\right)(0)$.',r'$-\frac12$',at(p1/q1,0))
P(a1+'Find $(f-g)(x)$.','$-x^2+4x-3$',p1-q1)
P('$f(x)=2x+3$ and $g(x)=x-6$. Find $(fg)(x)$.','$2x^2-9x-18$',(2*x+3)*(x-6))
P(r'$f(x)=x^2-9$ and $g(x)=x-3$. Find $\left(\frac fg\right)(x)$ and its domain.',r'$x+3$, $x\neq3$',cancel((x**2-9)/(x-3))==x+3)
P(r'$f(x)=\sqrt{x-2}$ and $g(x)=\sqrt{9-x}$. Find the domain of $f+g$.','$[2,9]$','hand')
P(r'$f(x)=\sqrt x$ and $g(x)=x-5$. Find the domain of $\frac fg$.',r'$[0,5)\cup(5,\infty)$','hand')
tb='Use the table before Example 9. '
P(tb+'Find $(f-g)(2)$.','$-1$',tf[2]-tg[2])
P(tb+'Find $(fg)(0)$.','5',tf[0]*tg[0])
P(tb+r'Find $\left(\frac fg\right)(3)$.','$-2$',Rational(tf[3],tg[3]))
P('Use the graphs in Example 11. Find $(f+g)(4)$ and $(g-f)(2)$.','6 and $-1$',at(F+G,4)==6 and at(G-F,2)==-1)
P('Income is $R(x)=25x$ and cost is $C(x)=10x+300$. Find the profit function, and the $x$ where profit is 0.','$P(x)=15x-300$; $x=20$',25*20==10*20+300)
M('$f(x)=x^2-3x$ and $g(x)=5-x$. Find $(f+g)(-2)$.','17',['5','13','$-3$'],at(x**2-3*x+5-x,-2))
M('$f(x)=x^2+2x$ and $g(x)=x^2-2x+1$. Find $(f-g)(x)$.','$4x-1$',['$1$','$-1$','$4x+1$'],x**2+2*x-(x**2-2*x+1))
M(r'$f(x)=x+1$ and $g(x)=x^2-1$. For which $x$ is $\left(\frac fg\right)(x)$ undefined?','$1$ and $-1$',['$1$ only','$-1$ only','$0$ only'],{1,-1})
M('$f(3)=8$, $g(3)=-2$. Find $(fg)(3)-(f+g)(3)$.','$-22$',['$-10$','$-26$','22'],8*-2-(8-2))
M(r'$f(x)=\dfrac{1}{x}$ and $g(x)=\sqrt{x+4}$. What is the domain of $f+g$?',r'$[-4,0)\cup(0,\infty)$',[r'$[-4,\infty)$',r'$(0,\infty)$',r'$(-4,\infty)$'],'hand')
M('$(f+g)(x)=x^2+7x-2$ and $f(x)=x^2+3$. Find $g(x)$.','$7x-5$',['$7x+1$','$2x^2+7x+1$','$7x-6$'],x**2+7*x-2-x**2-3)
M(r'$f(x)=2x$ and $\left(\frac fg\right)(x)=\dfrac{2}{x-1}$ for $x\neq0,1$. Find $g(x)$.','$x^2-x$',['$x-1$','$2x-2$','$x^2-1$'],2*x/(2/(x-1)))
M('The graph of $f$ is above the graph of $g$ for $x>4$. Which is true for $x>4$?','$(f-g)(x)>0$',['$(f+g)(x)>0$','$(fg)(x)>0$',r'$(f-g)(x)<0$'],'hand')
finish('exams/algebra/08-03.tex',18)
