from _calc import *
co=lambda f0,k:simplify(limit(D(f0,x,k),x,0)/factorial(k))
def sr(f0,*cs):
    "cs: (power, coefficient) of the first nonzero terms"
    s_=series(f0,x,0,cs[-1][0]+1).removeO();return same(s_,sum(c_*x**k for k,c_ in cs))
E(sr(exp(-x**2),(0,1),(2,-1),(4,Q(1,2)),(6,-Q(1,6))),1-Q(1,3)+Q(1,10)-Q(1,42)==Q(26,35),near(Q(26,35),.743),near(NI(exp(-x**2),0,1),Q(26,35)+Q(1,216)*Q(9,10),2),limit((1-cos(x))/x**2,x,0)==Q(1,2),sr(log(1+x),(1,1),(2,-Q(1,2)),(3,Q(1,3))),near(.008/6,.0013,4))
def G_(s_,f0,ans,*cs):P(r'Find the first three nonzero terms: $%s$'%s_,ans,sr(f0,*cs))
G_(r'\cos2x',cos(2*x),r'1-2x^2+\frac23x^4',(0,1),(2,-2),(4,Q(2,3)));G_(r'e^{3x}',exp(3*x),r'1+3x+\frac92x^2',(0,1),(1,3),(2,Q(9,2)));G_(r'x\,e^{x}',x*exp(x),r'x+x^2+\frac{x^3}{2}',(1,1),(2,1),(3,Q(1,2)));G_(r'\sin(x^2)',sin(x**2),r'x^2-\frac{x^6}{6}+\frac{x^{10}}{120}',(2,1),(6,-Q(1,6)),(10,Q(1,120)));G_(r'\ln(1-x)',log(1-x),r'-x-\frac{x^2}{2}-\frac{x^3}{3}',(1,-1),(2,-Q(1,2)),(3,-Q(1,3)));G_(r'\frac{x}{1+x^2}',x/(1+x**2),'x-x^3+x^5',(1,1),(3,-1),(5,1))
P(r'Write $\dfrac{1}{1-x^3}$ as a power series.\tall',r'\sm[0]x^{3n}','hand');P(r'Write $\dfrac{2}{1-5x}$ as a power series. Give the radius.\tall',r'$\sm[0]2\cdot5^nx^n$, $R=\frac15$','hand')
P(r'Use a series: $\lm{x}{0}\dfrac{\sin x-x}{x^3}$.\tall',-Q(1,6),limit((sin(x)-x)/x**3,x,0));P(r'Use a series: $\lm{x}{0}\dfrac{e^x-1-x}{x^2}$.\tall',Q(1,2),limit((exp(x)-1-x)/x**2,x,0));P(r'Estimate $\dint_0^1\sin(x^2)\,dx$ with two terms.\tall',Q(13,42),Q(1,3)-Q(1,42));P(r"$f(x)=\sm[0]\dfrac{x^{n+1}}{n+1}$. Write $f'(x)$ as a rational function.\tall",r'\frac{1}{1-x}','hand');P(r'Differentiate the series of $\sin x$ term by term. Which function do you get?',r'\cos x',D(sin(x),x))
M(r'The Maclaurin series of $e^{x^3}$ is',r'\sm[0]\frac{x^{3n}}{n!}',[r'\sm[0]\frac{x^{n+3}}{n!}',r'\sm[0]\frac{x^{3n}}{(3n)!}',r'\sm[0]\frac{3x^n}{n!}'],'hand')
M(r'The coefficient of $x^4$ in the series of $x\sin x$ is',r'-\frac16',[r'\frac{1}{24}',r'-\frac{1}{24}',r'\frac16'],co(x*sin(x),4))
M(r'$\dint_0^x\dfrac{dt}{1+t^3}$ has the series\tall',r'x-\frac{x^4}{4}+\frac{x^7}{7}-\cdots',[r'x+\frac{x^4}{4}+\frac{x^7}{7}+\cdots',r'1-x^3+x^6-\cdots',r'x-\frac{x^3}{3}+\frac{x^5}{5}-\cdots'],'hand')
M(r'$\sm nx^{n-1}$ for $|x|<1$ is\tall',r'\frac{1}{(1-x)^2}',[r'\frac{1}{1-x}',r'\frac{x}{(1-x)^2}',r'-\ln(1-x)'],same(D(1/(1-x),x),1/(1-x)**2))
M(r'A power series has $R=6$. The series of its derivative has\tall','R=6',['R=5','R=7','R=\\infty'],'hand')
M(r'The interval of the series of $\dfrac{1}{1+9x^2}$ at 0 is\tall',r'-\frac13<x<\frac13',['-3<x<3',r'-\frac19<x<\frac19','-1<x<1'],'hand')
M(r'$f(x)=\cos(x^2)$. Then $f^{(4)}(0)$ is',-12,['1',r'-\frac12','-24'],factorial(4)*co(cos(x**2),4))
M(r'$\lm{x}{0}\dfrac{1-\cos(x^2)}{x^4}=$\tall',Q(1,2),['0','1',r'\frac{1}{24}'],limit((1-cos(x**2))/x**4,x,0))
finish('10-12')
