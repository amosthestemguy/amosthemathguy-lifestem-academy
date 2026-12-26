from _alg import *
def kind(f):
    g=f.subs(x,-x);return 'even' if simplify(g-f)==0 else 'odd' if simplify(g+f)==0 else 'neither'
assert solve(x**2-2*x-8)==[-2,4] and solve(sqrt(x+9)-2)==[-5] and set(solve(x**3-9*x))=={0,3,-3} and [kind(u) for u in(x**2-3,x**3/2-x,x**2+2*x,x/(x**2+1),x**3+1)]==['even','odd','neither','odd','neither'] and 16-Rational(64,4)==0
def Q(q,f):P('Even, odd or neither? \\; $f(x)='+q+'$',kind(f),True)
P('Find the intercepts of $y=x^2-5x+6$.','$(2,0)$, $(3,0)$, $(0,6)$',set(solve(x**2-5*x+6))=={2,3})
P('Find the intercepts of $y=|x|-4$.','$(4,0)$, $(-4,0)$, $(0,-4)$',set(solve(Abs(Symbol('x',real=True))-4))=={4,-4})
P(r'Find the intercepts of $y=\sqrt{x+16}-3$.','$(-7,0)$, $(0,1)$',solve(sqrt(x+16)-3)==[-7])
P('Find the intercepts of $y=x^3-4x$.','$(0,0)$, $(2,0)$, $(-2,0)$',set(solve(x**3-4*x))=={0,2,-2})
Q('x^4+3x^2',x**4+3*x**2);Q('2x^3-5x',2*x**3-5*x);Q('x^2-4x+1',x**2-4*x+1);Q('7',Integer(7));Q('|x|-2',Abs(x)-2)
Q(r'\dfrac{1}{x^3}',1/x**3);Q('(x-3)^2',(x-3)**2)
P('Find the symmetry of the graph of $x=y^2+1$.','$x$-axis','hand')
P('Find the symmetry of the graph of $xy=6$.','origin','hand')
P('$f$ is even and $f(5)=12$. Find $f(-5)$.','12','hand')
P('$g$ is odd and $g(-2)=9$. Find $g(2)$.','$-9$','hand')
M('Which function is odd?','$x^5-x$',['$x^5-1$','$x^4-x^2$','$x^2+x$'],lambda s:kind(val(s))=='odd')
M('Which function is even?','$x^4-6$',['$x^3$','$(x+1)^2$','$x^4-x$'],lambda s:kind(val(s))=='even')
M('Which is an $x$-intercept of $y=2x^2+x-6$?','$(-2,0)$',['$(2,0)$','$(0,-6)$','$(-\\frac32,0)$'],lambda s:val(s)[1]==0 and 2*val(s)[0]**2+val(s)[0]-6==0)
M('$(-3,8)$ is on the graph of an odd function. Which point must be on it?','$(3,-8)$',['$(3,8)$','$(-3,-8)$','$(8,-3)$'],'hand')
M('The graph of $x^2+y^2=9$ is symmetric about','both axes and the origin',['the $x$-axis only','the $y$-axis only','the origin only'],'hand')
M('$f$ and $g$ are both odd. Then $fg$ is','even',['odd','neither','always 0'],kind(x*x**3)=='even',r'$(-f)(-g)=fg$')
M('What is the $y$-intercept of $y=\\dfrac{x-6}{x+2}$?','$(0,-3)$',['$(6,0)$','$(0,6)$','$(0,-2)$'],(0,-3))
M('For which value of $k$ is $f(x)=x^2+(k-5)x+1$ even?','5',['0','$-5$','1'],5)
finish('exams/algebra/09-01.tex',19)
