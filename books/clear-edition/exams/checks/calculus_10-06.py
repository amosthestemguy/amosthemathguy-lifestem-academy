from _calc import *
n=symbols('n')
def L_(s_):
    f0=eval(s_,{**globals(),'n':n_});return limit(simplify(gammasimp(combsimp(f0.subs(n_,n_+1)/f0))),n_,oo)
E(L_('n/3**n')==Q(1,3),L_('5**n/factorial(n)')==0,L_('factorial(n)/100**n')==oo,L_('2**n*n**2/3**n')==Q(2,3),near((1000/1001.)**1000,1/2.71828,3),su(n/2**n)==2)
def G_(s_,e_,L,c_):
    v=L_(e_);P(r'Use the Ratio Test: $\sm %s$\tall'%s_,'$L=%s$, %s'%(lt(L),{True:'converges',False:'diverges',None:'no answer'}[c_]),v==L and (c_ is None or (v<1)==c_) and (v!=1 or c_ is None))
G_(r'\dfrac{n^2}{2^n}','n**2/2**n',Q(1,2),True);G_(r'\dfrac{3^n}{n!}','3**n/factorial(n)',0,True);G_(r'\dfrac{4^n}{n^3}','4**n/n**3',4,False);G_(r'\dfrac{n!}{2^n}','factorial(n)/2**n',oo,False);G_(r'\dfrac{n^5}{n!}','n**5/factorial(n)',0,True);G_(r'\dfrac{n+1}{n^3}','(n+1)/n**3',1,None);G_(r'\dfrac{7^n}{5^n\,n}','7**n/(5**n*n)',Q(7,5),False);G_(r'\dfrac{n!}{(2n)!}','factorial(n)/factorial(2*n)',0,True);G_(r'\dfrac{(n!)^2}{(2n)!}','factorial(n)**2/factorial(2*n)',Q(1,4),True);G_(r'\dfrac{(-1)^n10^n}{n!}','10**n/factorial(n)',0,True)
P(r'Simplify $\dfrac{(n+2)!}{n!}$.\tall','(n+2)(n+1)','hand');P(r'Simplify $\dfrac{(2n+2)!}{(2n)!}$.\tall','(2n+2)(2n+1)','hand');P(r'For which $x>0$ does the Ratio Test give convergence of $\sm n\,x^n$?\tall','0<x<1','hand')
M(r'For $\sm\dfrac{2^n}{n!}$ the limit $L$ is\tall',0,['2','1',r'\infty'],L_('2**n/factorial(n)'))
M(r'For which series does the Ratio Test say nothing?',r'\sm\frac{n}{n^3+1}',[r'\sm\frac{n}{3^n}',r'\sm\frac{3^n}{n!}',r'\sm\frac{n!}{3^n}'],L_('n/(n**3+1)')==1)
M(r'$\lm{n}{\infty}\left|\dfrac{a_{n+1}}{a_n}\right|=\dfrac32$. Then $\sm a_n$\tall','diverges',['converges','converges to $\\frac32$','can converge or diverge'],'hand')
M(r'$\dfrac{(n+1)!}{n!}=$\tall','n+1',['n','1','(n+1)!'],'hand')
M(r'$\sm\dfrac{n\,k^n}{6^n}$, $k>0$, converges for\tall','k<6',['k>6',r'k\le6','all $k$'],'hand')
M(r'Which series diverges?',r'\sm\frac{n!}{5^n}',[r'\sm\frac{5^n}{n!}',r'\sm\frac{n}{5^n}',r'\sm\frac{1}{5^n}'],L_('factorial(n)/5**n')==oo)
M(r'$a_{n+1}=\dfrac{2n+1}{5n+3}\,a_n$ and $a_1=1$. Then $\sm a_n$\tall','converges, $L=\\frac25$',['diverges, $L=\\frac52$','converges, $L=\\frac13$','the Ratio Test says nothing'],'hand')
M(r'$\dfrac{a_{n+1}}{a_n}$ for $a_n=\dfrac{e^n}{n^2}$ is\tall',r'\frac{e\,n^2}{(n+1)^2}',[r'\frac{e(n+1)^2}{n^2}',r'\frac{n^2}{(n+1)^2}',r'\frac{e\,n}{n+1}'],'hand')
finish('10-06')
