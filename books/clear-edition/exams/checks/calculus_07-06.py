from _calc import *
def eu(f0,x0,y0,h_,n_):
    x_,y_=S(x0),S(y0)
    for _ in range(n_):y_=y_+S(h_)*sympify(f0).subs({x:x_,y:y_},simultaneous=True);x_+=S(h_)
    return y_
def S(q):return Rational(str(q))
E(eu(x+y,0,1,.5,2)==S(2.5),eu(2*x,1,1,.5,2)==S(3.5),eu(x*y,2,3,-.1,2)==S(1.944),eu(-(y-20)/5,0,70,1,2)==52)
def G_(s_,f0,x0,y0,h_,n_):
    v=eu(f0,x0,y0,h_,n_);P(r"$y'=%s$, $y(%s)=%s$. Estimate $y(%s)$ with %s steps of size %s."%(s_,x0,y0,str(float(S(x0)+n_*S(h_))).rstrip('0').rstrip('.'),{2:'two',3:'three'}[n_],h_),'$'+str(float(v)).rstrip('0').rstrip('.')+'$',v)
G_('x-y',x-y,0,2,.5,2);G_('y',y,0,1,.1,2);G_('xy',x*y,1,2,.5,2);G_('x^2',x**2,0,0,1,3);G_('2y-x',2*y-x,1,1,.2,2);G_('y^2',y**2,0,1,.1,2);G_('4-y',4-y,0,0,.5,3);G_('x+2',x+2,1,3,.5,2)
P(r"$f(1)=4$, $f'(1)=2$ and $f'(1.5)=3$. Estimate $f(2)$ with two steps.",'6.5',4+1+S(1.5));P(r"$y'=2y$, $y(0)=1$. Compare Euler with two steps of size 0.5 and the exact value of $y(1)$.",'4 and $e^2\\approx7.389$',eu(2*y,0,1,.5,2)==4)
P(r"The solution is concave down. Is the estimate of Euler's method too high or too low?",'too high','hand');P(r"$y'=6-y$, $y(0)=2$. One step of size $h$ gives $y(h)\approx3$. Find $h$.",Q(1,4),Q(1,4));P(r"How many steps of size 0.2 lead from $x=1$ to $x=2$?",5)
M(r"$y'=x+2y$, $y(0)=1$. Two steps of size 0.5 give $y(1)\approx$",'4.25',['4','3','4.5'],eu(x+2*y,0,1,.5,2))
M(r"The first step of Euler's method is the same as",'the tangent line approximation',['the trapezoidal sum','the exact solution','the secant line'],'hand')
M(r"$y'=y-1$, $y(0)=3$, one step of size 0.1. Then $y(0.1)\approx$",'3.2',['3.3','3.02','2.8'],eu(y-1,0,3,.1,1))
M(r"To get a better estimate, use",'more and smaller steps',['fewer and larger steps','a different first point','the second derivative as the slope'],'hand')
M(r"$y'=3$ and $y(0)=1$. Euler's method with any step gives for $y(2)$",'7, the exact value',['7, but the exact value is larger','4','a value that depends on the step'],eu(3,0,1,1,2)==7)
M(r"$y'=\dfrac{x}{y}$, $y(1)=2$. Two steps of size 1 give $y(3)\approx$\tall",'3.3',['3','3.5','4'],eu(x/y,1,2,1,2))
M(r"$\dfrac{dP}{dt}=0.1P$, $P(0)=100$. Two steps of size 1 give $P(2)\approx$\tall",121,['120','122.14','110'],121)
M(r"$y'=y$, $y(0)=1$. Euler's method gives a value for $y(1)$ that is",'less than $e$',['greater than $e$','equal to $e$','equal to 0'],'hand')
finish('07-06')
