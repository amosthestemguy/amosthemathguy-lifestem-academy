from _calc import *
def ex(f,a_,b_,*c):
    v=[(f.subs(x,q),q) for q in (a_,b_)+c];E(all(simplify(D(f,x).subs(x,q))==0 for q in c));k_=sorted(v,key=lambda q:float(q[0]));return k_[-1][0],k_[0][0]
E(ex(x**3-3*x+2,0,3,1)==(20,0),ex(x**4-8*x**2+3,-1,3,0,2)==(12,-13),ex(x-2*sin(x),0,pi,pi/3)==(pi,pi/3-sqrt(3)),near(pi/3-sqrt(3),-.685),(x*log(x)).subs(x,1/e)==-1/e)
q=sqrt(x)*cos(x)+x;a1,a2=rt(D(q,x),1.3),rt(D(q,x),2.7);E(near(a1,1.316),near(a2,2.682),near(q.subs(x,a1),1.605),near(q.subs(x,a2),1.214),near(q.subs(x,3),1.285),ex(x**3-9*x**2+24*x+10,0,5,2,4)==(30,10),ex(8+3*cos(pi*x/6),0,9,6)==(11,5))
def c_(q,f,a_,b_,*c):
    u,v=ex(f,a_,b_,*c);P(f'Find the absolute maximum and minimum of $f(x)={q}$ on $[{lt(sympify(a_))},{lt(sympify(b_))}]$.',f'max ${lt(u)}$, min ${lt(v)}$',True)
c_('x^2-4x+1',x**2-4*x+1,0,5,2);c_('x^3-12x',x**3-12*x,-3,3,-2,2);c_('2x^3-3x^2',2*x**3-3*x**2,-1,2,0,1);c_('x^4-2x^2',x**4-2*x**2,0,2,1);c_(r'x+\dfrac{9}{x}',x+9/x,1,4,3);c_('xe^{-x}',x*exp(-x),0,2,1);c_(r'\sin x+\cos x',sin(x)+cos(x),0,pi,pi/4);c_(r'\dfrac{x}{x^2+4}',x/(x**2+4),0,4,2);c_('6-2x',6-2*x,-1,5)
P(r'Find the absolute maximum and minimum of $f(x)=|x-2|$ on $[0,5]$.','max 3, min 0','hand')
P(r'Find the absolute minimum of $f(x)=x^2+\dfrac{16}{x}$ for $x>0$.',12,(x**2+16/x).subs(x,2))
P(r'\calc Find the absolute maximum of $f(x)=x^2\cos x$ on $[0,1.5]$ to three decimal places.',F((x**2*cos(x)).subs(x,rt(D(x**2*cos(x),x),1.1)),'',3))
P(r"$f'(x)>0$ on $(0,2)$, $f'(x)<0$ on $(2,7)$, $f$ is continuous on $[0,7]$. Where is the absolute maximum?",'at $x=2$','hand')
M(r'The absolute maximum of $f(x)=x^3-6x^2+5$ on $[-1,5]$ is',5,['0','-2','-27'],ex(x**3-6*x**2+5,-1,5,0,4)[0])
M(r'The absolute minimum of $f(x)=x^2-2\ln x$ for $x>0$ is',1,['0','2',r'1-2\ln2'],(x**2-2*log(x)).subs(x,1))
M(r'On $[0,2\pi]$ the absolute minimum of $f(x)=x+\cos x$ is',1,['0',r'\frac\pi2','-1'],ex(x+cos(x),0,2*pi,pi/2)[1])
M(r'To find the absolute maximum of a continuous $f$ on $[a,b]$, compare','the values of $f$ at critical points and end points',["the values of $f'$ at critical points",'the values of $f$ at critical points only',"the values of $f''$ at end points"],'hand')
M(r'$f$ is continuous on $[1,6]$ and decreasing on $(1,6)$. Its absolute maximum is','$f(1)$',['$f(6)$','$f(3.5)$','not possible to find'],'hand')
M(r'A particle has $v(t)=t^2-6t+10$ on $[0,4]$. Its greatest velocity is',10,['1','2','5'],ex(x**2-6*x+10,0,4,3)[0])
M(r'The absolute minimum of $f(x)=\sqrt[3]{x^2}$ on $[-8,1]$ is at',"x=0",['x=-8','x=1','no $x$'],'hand')
M(r"$f(0)=5$, and $f'$ is negative on $(0,3)$ and positive on $(3,4)$, with $f(4)=2$. The absolute maximum of $f$ on $[0,4]$ is",5,['2','3','4'],5)
finish('05-04')
