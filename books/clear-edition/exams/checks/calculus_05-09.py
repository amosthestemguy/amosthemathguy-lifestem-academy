from _calc import *
def dy(Fx):return simplify(-D(Fx,x)/D(Fx,y))
def d2(Fx,p):
    g=dy(Fx);return simplify((D(g,x)+D(g,y)*g).subs({x:p[0],y:p[1]}))
C1=x**2+x*y+y**2-12
def pts(Fx,h=1):
    n_,d_=fraction(together(dy(Fx)));s_=solve([n_ if h else d_,Fx],[x,y],dict=True);return {(u[x],u[y]) for u in s_ if u[x].is_real and u[y].is_real and (d_ if h else n_).subs(u)!=0}
E(pts(C1)=={(2,-4),(-2,4)},pts(C1,0)=={(-4,2),(4,-2)},pts(y**2-x**3+3*x-3)>={(1,1),(1,-1)},d2(C1,(-2,4))==-Q(1,3),d2(y**2-x**2-4,(0,2))==Q(1,2),pts(x**3+y**3-8)=={(0,2)},pts(y**2+2*y-x**2+4*x-8,0)==set(),same(dy(y**2+2*y-x**2+4*x-8),(x-2)/(y+1)),pts(x**2+4*y**2-16)=={(0,2),(0,-2)})
def G_(s_,Fx,h,ans):P('Find all points of $%s$ with a %s tangent.'%(s_,'horizontal' if h else 'vertical'),ans,pts(Fx,h)==set(eval('['+ans.replace('$','').replace(' and ',',')+']')))
G_('x^2+y^2=25',x**2+y**2-25,1,'$(0,5)$ and $(0,-5)$');G_('x^2+y^2=25',x**2+y**2-25,0,'$(5,0)$ and $(-5,0)$')
G_('x^2+y^2-6x+4y=12',x**2+y**2-6*x+4*y-12,1,'$(3,3)$ and $(3,-7)$');G_('x^2-xy+y^2=3',x**2-x*y+y**2-3,1,'$(1,2)$ and $(-1,-2)$');G_('x^2-xy+y^2=3',x**2-x*y+y**2-3,0,'$(2,1)$ and $(-2,-1)$');G_('y^2-4y=x',y**2-4*y-x,0,'$(-4,2)$');G_('9x^2+y^2=36',9*x**2+y**2-36,0,'$(2,0)$ and $(-2,0)$')
P(r'Find $\dydx$ for $x^2+xy=5$ and show that no point has a horizontal tangent.',r'$-\frac{2x+y}{x}$; $y=-2x$ gives $-x^2=5$, no solution',pts(x**2+x*y-5)==set());P(r'For $x^2+y^2=25$, find $\dfrac{d^2y}{dx^2}$ at $(0,5)$.\tall','-\\frac15',d2(x**2+y**2-25,(0,5)));P(r'Is $(0,5)$ on $x^2+y^2=25$ a relative maximum or minimum of $y$?','relative maximum: slope 0 and concave down','hand')
P(r'Find the tangent line to $x^2-xy+y^2=3$ at $(1,-1)$.','y=x-2',dy(x**2-x*y+y**2-3).subs({x:1,y:-1})==1);P(r'$\dydx=\dfrac{x-3}{y}$ and the curve goes through $(3,-2)$. Is that point a relative maximum or minimum of $y$?\tall',r'maximum: $\frac{d^2y}{dx^2}=\frac1y=-\frac12$','hand')
P(r'Find $k$ so that $x^2+ky^2=12$ has a slope of $-1$ at $(3,1)$.',3,'hand')
M(r'$\dydx=\dfrac{3x^2-y}{x-2y}$. Vertical tangents need\tall','$x=2y$ and $3x^2\\ne y$',['$3x^2=y$ and $x\\ne2y$','$x=2y$ only, on or off the curve','$x=0$'],'hand')
M(r'Which point of $x^2+4y^2=8$ has a vertical tangent?',r'\left(2\sqrt2,0\right)',[r'\left(0,\sqrt2\right)','(2,1)','(8,0)'],pts(x**2+4*y**2-8,0)=={(2*sqrt(2),0),(-2*sqrt(2),0)})
M(r'At a point $\dydx=0$ and $\dfrac{d^2y}{dx^2}=4$. The curve has there\tall','a relative minimum',['a relative maximum','a point of inflection','a vertical tangent'],'hand')
M(r'For $y^2=x$, the slope at $(4,-2)$ is','-\\frac14',['\\frac14','-4','-\\frac12'],dy(y**2-x).subs({x:4,y:-2}))
M(r'$xy=4$. Its horizontal tangents are at','no point',['$(0,4)$','$(2,2)$','$(4,1)$'],pts(x*y-4)==set())
M(r'$\dydx=-\dfrac{x}{y}$. Then $\dfrac{d^2y}{dx^2}$ is\tall',r'-\frac{x^2+y^2}{y^3}',['-\\frac1y',r'\frac{x^2-y^2}{y^3}',r'-\frac{x^2+y^2}{y^2}'],simplify(D(-x/y,x)+D(-x/y,y)*(-x/y)))
M(r'The curve $x^2+y^2=2x$ has horizontal tangents at','$(1,1)$ and $(1,-1)$',['$(0,0)$ and $(2,0)$','$(1,0)$ only','$(0,1)$ and $(0,-1)$'],pts(x**2+y**2-2*x)=={(1,1),(1,-1)})
M(r'To find the points where $\dydx=0$, you must','use the top of $\\dydx$ and the equation of the curve',['use only the top of $\\dydx$','use the bottom of $\\dydx$','put $y=0$ in the curve'],'hand')
finish('05-09')
