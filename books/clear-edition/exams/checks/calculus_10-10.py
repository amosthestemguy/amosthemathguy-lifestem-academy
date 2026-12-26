from _calc import *
n=symbols('n')
def Rr(c0,s=1):
    "radius from c_n (string), power s*n"
    f0=sympify(eval(c0,{**globals(),'n':n_}));L=limit(simplify(gammasimp(combsimp(f0.subs(n_,n_+1)/f0))),n_,oo);return oo if L==0 else 0 if L==oo else root(1/L,s)
E(Rr('1/(n*3**n)')==3,Rr('1/factorial(n)')==oo,Rr('factorial(n)')==0,Rr('1/n**2')==1,Rr('1/4**n',2)==2)
def G_(s_,c0,ans,s=1,st=1):P(r'Find the radius: $\sm%s{}%s$\tall'%('' if st else '[0]',s_),ans,Rr(c0,s)==sympify(ans) if not isinstance(ans,str) else Rr(c0,s)==oo)
G_(r'\dfrac{x^n}{5^n}','1/5**n',5);G_(r'n\,x^n','n',1);G_(r'\dfrac{(x-1)^n}{n\,2^n}','1/(n*2**n)',2);G_(r'\dfrac{2^nx^n}{n^3}','2**n/n**3',Q(1,2));G_(r'\dfrac{x^{2n}}{(2n)!}','1/factorial(2*n)',r'\infty',2);G_(r'\dfrac{x^{2n}}{9^n}','1/9**n',3,2)
I_=r'Find the interval of convergence: $\sm%s$\tall'
P(I_%r'\dfrac{x^n}{n}','-1\\le x<1',Rr('1/n')==1);P(I_%r'\dfrac{(x-4)^n}{n^2}','3\\le x\\le5',Rr('1/n**2')==1);P(I_%r'\dfrac{(x+2)^n}{3^n}','-5<x<1',Rr('1/3**n')==3);P(I_%r'\dfrac{(-1)^nx^n}{\sqrt n}','-1<x\\le1',Rr('1/sqrt(n)')==1);P(I_%r'\dfrac{(x-1)^n}{n\,4^n}','-3\\le x<5',Rr('1/(n*4**n)')==4)
P(r'$\sm[0]c_nx^n$ converges at $x=-5$. Does it converge at $x=3$?\tall','yes','hand');P(r'$\sm[0]c_n(x-1)^n$ has $R=4$. Where does it surely converge?\tall','-3<x<5','hand')
M(r'The interval of $\sm[0]\left(\dfrac{x-3}{2}\right)^n$ is\tall','1<x<5',['1\\le x\\le5','-2<x<2','2<x<4'],'hand')
M(r'The interval of $\sm\dfrac{(-1)^n(x-1)^n}{n}$ is\tall','0<x\\le2',['0\\le x<2','0<x<2','-1<x\\le1'],Rr('1/n')==1)
M(r'The radius of $\sm\dfrac{n\,x^n}{7^n}$ is\tall',7,[r'\frac17','1',r'\infty'],Rr('n/7**n'))
M(r'$\sm[0]c_n(x-2)^n$ converges at $x=6$. It must converge at\tall','x=-1',['x=-2','x=-3','x=7'],'hand')
M(r'Which can \emph{not} be an interval of convergence?','x>0',['-1<x<1','all real numbers','only $x=2$'],'hand')
M(r'At an end point of the interval the Ratio Test','gives $L=1$ and says nothing',['shows convergence','shows divergence','gives $L=0$'],'hand')
M(r'The radius of $\sm\dfrac{(3x)^n}{n}$ is\tall',Q(1,3),['3','1',r'\frac19'],Rr('3**n/n'))
M(r'The interval of $\sm\dfrac{x^n}{n\sqrt n}$ is\tall','-1\\le x\\le1',['-1<x<1','-1\\le x<1','-1<x\\le1'],'hand')
finish('10-10')
