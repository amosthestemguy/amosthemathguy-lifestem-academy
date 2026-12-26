from _calc import *
inv=lambda f,b_,a_:(E(f.subs(x,a_)==b_),1/D(f,x).subs(x,a_))[1]
E(inv(x**3+x,2,1)==Q(1,4),inv(x**2+1,10,3)==Q(1,6),D(sqrt(x-1),x).subs(x,10)==Q(1,6),inv(2*x+cos(x),1,0)==Q(1,2),D(x**2/4+2,x).subs(x,2)==1,Q(3,2)*12==18)
v=lambda q,f,b_,a_,dom='':P(f"$f(x)={q}${dom}. Find $(f^{{-1}})'({b_})$.",inv(f,b_,a_))
v('x^3+2x',x**3+2*x,3,1);v('x^5+x-1',x**5+x-1,-1,0);v('x^3+4x+1',x**3+4*x+1,-4,-1);v('x^2-3',x**2-3,6,3,' for $x\\ge0$');v('e^x+x',exp(x)+x,1,0);v(r'3x-\sin x',3*x-sin(x),0,0);v(r'\ln x+x',log(x)+x,1,1);v(r'\sqrt{x+7}',sqrt(x+7),4,9)
Tb=r'\tb{4}{x&0&2&5&9\\\hline f(x)&-1&5&9&12\\f^{\prime}(x)&3&\frac12&\frac14&2}'
P('Problems 9 to 11 use this table.\\par '+Tb+r"\par Find $(f^{-1})'(5)$.",2);P(r"Find $(f^{-1})'(9)$.",4)
P(r"Find the tangent line to $y=f^{-1}(x)$ at $x=-1$.",r'$y=\frac13(x+1)$',(x+1)/3)
P(r"$f(1)=6$, $f'(1)=5$, $g=f^{-1}$. Find $g(6)$ and $g'(6)$.",r'1 and $\frac15$',True)
P(r"Why does $f(x)=e^x+x^3$ have an inverse?",r"$f'(x)=e^x+3x^2>0$, so $f$ is increasing",'hand')
M(r"$f(3)=7$, $f'(3)=2$, $f(7)=1$, $f'(7)=4$. Then $(f^{-1})'(7)$ is",Q(1,2),['\\frac14','2','-\\frac12'])
M(r"$f(x)=x^3+3x-2$. Then $(f^{-1})'(2)$ is",inv(x**3+3*x-2,2,1),['\\frac{1}{15}','6','\\frac13'])
M(r"$g=f^{-1}$, $g(4)=1$, $g'(4)=\frac13$. Then $f'(1)$ is",3,['\\frac13','4','-3'],3)
M(r"The point $(2,9)$ is on $f$ and $f'(2)=12$. The slope of $f^{-1}$ at $(9,2)$ is",Q(1,12),['12','-\\frac{1}{12}','\\frac19'])
M(r"$f(x)=x^2-4x$ for $x\ge2$. Then $(f^{-1})'(5)$ is",inv(x**2-4*x,5,5),['\\frac14','6','\\frac{1}{10}'])
M(r"$f^{-1}$ and $\dfrac1f$ are",'usually different functions',['always the same function','the same when $f>0$','both equal to $-f$'],'hand')
M(r"$h(x)=x\,f^{-1}(x)$, $f(2)=3$, $f'(2)=6$. Then $h'(3)$ is",2+3*Q(1,6),['\\frac12','\\frac16','20'])
M(r"$f(x)=\tan x$ for $-\frac\pi2<x<\frac\pi2$. Then $(f^{-1})'(1)$ is",Q(1,2),['1','2',r'\sqrt2'],1/sec(pi/4)**2)
finish('03-04')
