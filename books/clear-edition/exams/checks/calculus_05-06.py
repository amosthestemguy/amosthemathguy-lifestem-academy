from _calc import *
g=x**3/3-x;E(D(g,x)==x**2-1,D(g,x,2)==2*x,D(3*x**2-x**3,x).subs(x,2)==0,D(3*x**2-x**3,x,2).subs(x,1)==0)
G1=r"\gr[ylabel={$f'$},xtick={1,2,4,6},ytick={-3,2}]{-.6}{6.9}{-4}{3.2}{\addplot coordinates{(0,2)(1,2)(2,0)(4,-3)(6,0)};\dotc{(0,2)(1,2)(2,0)(4,-3)(6,0)}}"
P(r"Problems 1 to 6 use this graph of $f'$ on $[0,6]$.\par "+G1+r'\par Where is $f$ increasing?','$0<x<2$','hand')
P(r'Where does $f$ have a relative maximum? Why?',"$x=2$; $f'$ changes from positive to negative",'hand');P(r"Find $f''(5)$.",Q(3,2));P(r'Where is $f$ concave down?','$1<x<4$','hand');P(r'Where does $f$ have a point of inflection?','$x=4$','hand');P(r'Which is larger, $f(2)$ or $f(6)$?','$f(2)$','hand')
G2=r"\gr[ylabel={$f$},xtick={-2,1,3},ytick=\empty]{-3.4}{4}{-2.7}{3.2}{\addplot[domain=-3.4:4]{(x^3/3-x^2/2-2*x+.5)/1.8*(1)};}"
P(r"$f'$ is a line that crosses the $x$-axis at 4 from below to above. What is $f$ at $x=4$?",'a relative minimum','hand')
P(r"$f'$ is a parabola that opens downward, with zeros at 1 and 5. Where does $f$ have a relative minimum? A point of inflection?",'relative minimum at $x=1$; point of inflection at $x=3$','hand')
P(r"$f''$ is positive on $(-\infty,2)$ and negative on $(2,\infty)$. Where is $f'$ greatest?",'at $x=2$','hand')
P(r"$f$ has a horizontal tangent at $x=1$ and does not change direction there. What does the graph of $f'$ do at $x=1$?",'touches the $x$-axis and does not cross it','hand')
P(r"$f(x)=e^x$. How do the graphs of $f$, $f'$ and $f''$ compare?",'all three are the same graph','hand')
P(r"$f$ is an even polynomial, such as $x^4-x^2$. What symmetry does $f'$ have?",'odd: symmetric about the origin',D(x**4-x**2,x)==4*x**3-2*x)
P(r"$f'(x)=|x|-2$. Where does $f$ have a relative maximum and a relative minimum?",'max at $x=-2$, min at $x=2$','hand')
M(r"The graph of $f'$ has a relative maximum at $x=3$. The graph of $f$ has at $x=3$",'a point of inflection',['a relative maximum','a relative minimum','a zero'],'hand')
M(r"$f$ is a line with slope $-2$. The graph of $f'$ is",'the horizontal line $y=-2$',['a line with slope $-2$','the $x$-axis','the vertical line $x=-2$'],'hand')
G3=lambda s_:r"\gr[ylabel={$%s$},xtick={-1,2},ytick=\empty]{-2.9}{3.9}{-2.9}{3.2}{\addplot[domain=-2.9:3.9]{(x+1)*(x-2)/1.6};\dotc{(-1,0)(2,0)}}"%s_
M(r"The graph shows $f'$.\par "+G3("f'")+r'\par $f$ is decreasing on','$(-1,2)$',[r'$(-\infty,-1)$',r'$\left(-\infty,\frac12\right)$',r'$(2,\infty)$'],'hand')
M(r"Suppose the graph in the last problem is $f''$. Then $f$ is concave down on",'$(-1,2)$',[r'$(-\infty,-1)$',r'$\left(\frac12,\infty\right)$',r'$\left(-\infty,\frac12\right)$'],'hand')
M(r"$f'$ is positive and decreasing on $(0,5)$. Which values are possible for $f(1)$, $f(2)$, $f(3)$?",'2, 6, 8',['2, 6, 10','2, 4, 8','8, 6, 2'],'hand')
M(r"Three graphs are $A$, $B$, $C$. $A$ is 0 where $B$ has extrema. $C$ is 0 where $A$ has extrema. Then $f$, $f'$, $f''$ are",'first $B$, then $A$, then $C$',['first $A$, then $B$, then $C$','first $C$, then $A$, then $B$','first $B$, then $C$, then $A$'],'hand')
M(r"$f'(x)>0$ for $x\ne2$ and $f'(2)=0$. At $x=2$, $f$ has",'a horizontal tangent and no extremum',['a relative maximum','a relative minimum','a cusp'],'hand')
M(r"$g'$ is the graph of $y=\sin x$ on $(0,2\pi)$. $g$ has a relative maximum at",r'x=\pi',[r'x=\frac\pi2',r'x=\frac{3\pi}{2}','no $x$'],'hand')
finish('05-06')
