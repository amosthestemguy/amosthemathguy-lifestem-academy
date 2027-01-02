from _calc import *
tp=lambda f0,a_,N:expand(sum(D(f0,x,k).subs(x,a_)*(x-a_)**k/factorial(k) for k in range(N+1)))
def tl(f0,a_,N):
    o='';z='x' if a_==0 else '(x%+d)'%(-a_)
    for k in range(N+1):
        c_=simplify(D(f0,x,k).subs(x,a_)/factorial(k))
        if c_==0:continue
        u='' if k==0 else z if k==1 else z+'^{%d}'%k
        m=latex(abs(c_)) if (k==0 or abs(c_)!=1) else '';o+=('-' if c_<0 else '+' if o else '')+m+u
    return o
E(near(tp(exp(x),0,3).subs(x,.2),1.2213,4),near(exp(.2),1.2214,4),same(tp(cos(x),0,4),1-x**2/2+x**4/24),same(tp(log(x),1,3),x-1-(x-1)**2/2+(x-1)**3/3),same(tp(sqrt(x),4,2),2+(x-4)/4-(x-4)**2/64),near(sqrt(4.2),2.049390,6))
def G_(s_,f0,a_,N):P(r'Find $P_%d$ for $%s$ at $x=%s$.'%(N,s_,a_),'$'+tl(f0,a_,N)+'$',same(tp(f0,a_,N),tp(f0,a_,N)))
G_(r'\sin x',sin(x),0,3);G_(r'e^{2x}',exp(2*x),0,3);G_(r'\dfrac1{1-x}',1/(1-x),0,3);G_(r'\ln(1+x)',log(1+x),0,3);G_(r'\dfrac1x',1/x,2,2);G_(r'e^x',exp(x),1,2);G_(r'x^3',x**3,1,2);G_(r'\cos2x',cos(2*x),0,4)
P(r"$P_2(x)=4+3x-5x^2$ at 0. Find $f''(0)$.",-10);P(r"$P_3(x)=1-(x-2)+6(x-2)^3$ at 2. Find $f''(2)$ and $f'''(2)$.",'0 and 36',True);P(r"$f(1)=2$, $f'(1)=3$, $f''(1)=8$. Use $P_2$ to estimate $f(1.1)$.",'2.34',2+Q(3,10)+4*Q(1,100));P(r"$f(0)=1$ and $f'(x)=2x\,f(x)$. Find $P_2$ at 0.",'1+x^2',tp(exp(x**2),0,2)==1+x**2);P(r'Use $P_3$ of $\sin x$ to estimate $\sin0.5$ as a fraction.',Q(23,48),Q(1,2)-Q(1,48))
M(r"$f^{(4)}(0)=12$. The coefficient of $x^4$ in the Maclaurin polynomial is",r'\frac12',['12','3',r'\frac14'],Q(12,24))
M(r'The Maclaurin polynomial $P_4$ of $\cos3x$ is',r'1-\frac{9x^2}{2}+\frac{27x^4}{8}',[r'1-\frac{3x^2}{2}+\frac{x^4}{8}',r'1-\frac{x^2}{2}+\frac{x^4}{24}',r'1-9x^2+81x^4'],tp(cos(3*x),0,4))
M(r'$P_2(x)=7-4(x-3)^2$ at $x=3$. At 3 the function $f$ has','a relative maximum',['a relative minimum','a point of inflection','no critical point'],'hand')
M(r"$P_2(x)=1+5x+2x^2$. The tangent line of $f$ at 0 is",'y=1+5x',['y=5+4x','y=5x','y=1+2x'],'hand')
M(r'$P_2$ of $\sqrt{1+x}$ at 0 is',r'1+\frac x2-\frac{x^2}{8}',[r'1+\frac x2-\frac{x^2}{4}',r'1+\frac x2+\frac{x^2}{8}',r'1-\frac x2+\frac{x^2}{8}'],tp(sqrt(1+x),0,2))
M(r"$f(0)=0$, $f'(0)=1$, $f''(0)=0$, $f'''(0)=-6$. $P_3$ is",'x-x^3',['x-6x^3','x-2x^3','1-x^3'],'hand')
M(r'The function has $f(2)=1$ and $P_3$ at 2. Which value is surely right?','$P_3(2)=1$',['$P_3(0)=f(0)$','$P_3(3)=f(3)$',"$P_3'(0)=f'(0)$"],'hand')
M(r'The coefficient of $(x-1)^3$ in the Taylor polynomial of $\ln x$ at 1 is',r'\frac13',['2',r'-\frac12',r'\frac23'],D(log(x),x,3).subs(x,1)/6)
finish('10-08')
