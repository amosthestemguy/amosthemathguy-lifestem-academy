from _calc import *
import mpmath
def f(q):return 2*q if q<=2 else (8-2*q if q<=4 else 4-q)
def g(q):return float(mpmath.quad(f,[0,2,4,q] if q>4 else ([0,2,q] if q>2 else [0,q]))) if q else 0
E(g(2)==4,g(4)==8,near(g(7),3.5),near(g(-2),4),f(6)==-2,near(NI(cos(t**2),0,2),.461),near(sqrt(pi/2),1.253),near(2+NI(cos(t**2),0,sqrt(pi/2)),2.977))
G1=r"\gr[xlabel={$t$},ylabel={$f$},xtick={1,3,5,6},ytick={-2,2}]{-.6}{6.9}{-3}{3}{\addplot coordinates{(0,2)(1,2)(3,-2)(5,-2)(6,0)};\dotc{(0,2)(1,2)(3,-2)(5,-2)(6,0)}}"
P(r"Problems 1 to 8 use $g(x)=\dint_0^xf(t)\,dt$ and this graph of $f$.\par "+G1+r"\par Find $g(2)$.",3);P(r'Find $g(3)$.',2);P(r'Find $g(6)$.',2-4-1);P(r"Find $g'(1)$ and $g'(4)$.",'2 and $-2$','hand');P(r"Find $g''(2)$.",-2);P(r'Where does $g$ have a relative maximum? Why?',"$x=2$; $g'=f$ changes from positive to negative",'hand');P(r'What is the absolute minimum of $g$ on $[0,6]$?','$-3$ at $x=6$','hand');P(r'Where is $g$ concave up?','$5<x<6$','hand')
P(r'$g(x)=\dint_0^x(t^2-9)\,dt$. Where does $g$ have a relative minimum?\tall','x=3',9-9==0)
P(r'$g(x)=\dint_0^xte^{-t}\,dt$. Where is $g$ concave down?\tall','$x>1$',True)
P(r"$g(x)=5+\dint_2^xf(t)\,dt$, $f(2)=3$, $f'(2)=-4$. Find $g(2)$, $g'(2)$, $g''(2)$.\tall",'5, 3 and $-4$','hand')
P(r"$h(x)=\dint_0^{3x}f(t)\,dt$, $f(6)=4$. Find $h'(2)$.\tall",12)
P(r'\calc $g(x)=\dint_0^x\sin(t^2)\,dt$. Find the relative maximum of $g$ on $(0,2)$, to three decimal places.\tall',F(NI(sin(t**2),0,sqrt(pi)),'',3),near(sqrt(pi),1.772))
M(r"$g(x)=\dint_1^xf(t)\,dt$. $g$ is increasing where",'$f(x)>0$',["$f'(x)>0$",'$f$ is increasing','$x>1$'],'hand')
M(r"$g(x)=\dint_0^xf(t)\,dt$. The graph of $g$ has a point of inflection where $f$",'has a relative extremum',['is 0','is not 0','changes sign'],'hand')
M(r"$g(x)=\dint_4^xf(t)\,dt$. Which is always true?\tall",'$g(4)=0$',['$g(0)=0$','$g(4)=f(4)$',"$g'(4)=0$"],'hand')
G2=r"\gr[xlabel={$t$},ylabel={$f$},xtick={2,4},ytick={3}]{-.6}{4.9}{-1.2}{4}{\under{0:2}{1.5*x}\under{2:4}{3}\addplot coordinates{(0,0)(2,3)(4,3)};}"
M(r"$g(x)=\dint_0^xf(t)\,dt$.\par "+G2+r"\par $g(4)$ is",9,['3','6','12'],3+6)
M(r'For the last graph, $\dint_4^2f(t)\,dt$ is\tall',-6,['6','3','-3'],-6)
M(r"$g(x)=\dint_0^x(4-t)\,dt$ on $[0,6]$. The greatest value of $g$ is",8,['4','6','12'],Int(4-t,(t,0,4)).doit())
M(r"$f$ is positive and decreasing for all $t$, $g(x)=\dint_0^xf(t)\,dt$. Then $g(-1)$ is\tall",'negative',['positive','0','equal to $g(1)$'],'hand')
M(r"$g(x)=\dint_0^xf(t)\,dt$ and $g(2)=5$, $g(6)=1$. Then $\dint_2^6f(t)\,dt$ is\tall",-4,['4','6','-6'],1-5)
finish('06-06')
