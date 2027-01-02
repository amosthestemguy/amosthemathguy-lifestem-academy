from _calc import *
n=symbols('n');a=lambda f0:limit(sympify(f0).subs(n,x),x,oo)
E(not con(1/sqrt(n)),con(n**-2),a(n**2/(3*n**2+1))==Q(1,3),con(sqrt(n)/n**3),near(log(2),.69,2))
def G_(s_,f0,sg=1):
    c_=con(f0);z=a(f0)==0
    P(r'Absolutely, conditionally or divergent? $\sm %s$\tall'%s_,'converges absolutely' if c_ else 'converges conditionally' if z else 'diverges',True)
G_(r'\dfrac{(-1)^n}{n}',1/n);G_(r'\dfrac{(-1)^n}{n^3}',n**-3);G_(r'\dfrac{(-1)^nn}{n+1}',n/(n+1));G_(r'\dfrac{(-1)^n}{2^n}',2**-n);G_(r'\dfrac{(-1)^n}{\sqrt[3]{n}}',n**-Q(1,3));G_(r'\dfrac{(-1)^nn}{n^2+4}',n/(n**2+4))
P(r'Absolutely, conditionally or divergent? $\sm\dfrac{(-3)^n}{n!}$\tall','converges absolutely',True);P(r'Absolutely, conditionally or divergent? $\sm\dfrac{\cos n}{n^4}$\tall','converges absolutely',True)
def H_(s_,t_,c_,ok):P(r'Name a test and the result: $\sm %s$\tall'%s_,t_+', '+('converges' if c_ else 'diverges'),ok==c_)
H_(r'\dfrac{2^n}{7^n}','geometric',True,con((Q(2,7))**n));H_(r'\dfrac{n!}{8^n}','Ratio Test',False,False);H_(r'\dfrac{4n^2}{n^3+1}','Limit Comparison Test',False,con(4*n**2/(n**3+1)));H_(r'\left(1-\dfrac1n\right)^n','$n$th Term Test',False,a((1-1/n)**n)==0);H_(r'\dfrac{e^{1/n}}{n^2}','Integral or Comparison Test',True,True)
M(r'Which series converges conditionally?',r'\sm\frac{(-1)^n}{n+3}',[r'\sm\frac{(-1)^n}{n^2+3}',r'\sm\frac{(-1)^nn}{n+3}',r'\sm\frac{(-1)^n}{3^n}'],not con(1/(n+3)))
M(r'$\sm|a_n|$ converges. Then $\sm a_n$\tall','converges',['diverges','can converge or diverge','converges conditionally'],'hand')
M(r'$\sm a_n$ converges and $\sm|a_n|$ diverges. Then the $a_n$\tall','have infinitely many positive and infinitely many negative terms',['are all positive','do not go to 0','decrease'],'hand')
M(r'The best test for $\sm\dfrac{n\,3^n}{n!}$ is\tall','the Ratio Test',['the Integral Test','the $n$th Term Test','the $p$-series rule'],'hand')
M(r'$\sm\dfrac{(-1)^n}{n^{2k}}$ converges absolutely for\tall',r'k>\frac12',['k>0','k>1',r'k\ge\frac12'],'hand')
M(r'Which series converges absolutely?',r'\sm\frac{(-1)^n}{n\sqrt n}',[r'\sm\frac{(-1)^n}{\sqrt n}',r'\sm\frac{(-1)^n}{n}',r'\sm(-1)^n'],con(n**-Q(3,2)))
M(r'$\sm\dfrac{(-1)^n\ln n}{n}$\tall','converges conditionally',['converges absolutely','diverges','converges to 0'],'hand')
M(r'$0\le a_n$ and $\sm a_n$ converges. Then $\sm(-1)^na_n$\tall','converges absolutely',['converges conditionally','diverges','can converge or diverge'],'hand')
finish('10-07')
