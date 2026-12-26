from _epb import *
base('08',globals())
T('8.10',r'The length of $y=x^3$ from $x=0$ to $x=2$ is',r'\dint_0^2\sqrt{1+9x^4}\,dx',[r'\dint_0^2\sqrt{1+x^6}\,dx',r'\dint_0^2\sqrt{1+3x^2}\,dx',r'\dint_0^2(1+9x^4)\,dx'],'hand');swap(9)
T('8.10',r"$f'(x)=\sqrt{4x^2+4x}$ for $x\ge0$. The length of the graph of $f$ from $x=0$ to $x=3$ is",12,['9','6','21'],J(2*x+1,0,3));swap(17)
T('8.10',r'\calc The length of $y=e^{-x}$ from $x=0$ to $x=2$ is about',F(NI(sqrt(1+exp(-2*x)),0,2),'',3),['0.865','2.180','2.865'],NI(sqrt(1+exp(-2*x)),0,2));swap(19)
ep('08',K('No calculator for questions 1 to 18. Use a graphing calculator for 19 and 20, and for the second written question.'),None,out='99b')
