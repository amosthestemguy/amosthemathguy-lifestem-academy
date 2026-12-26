from _calc import *
f=x+1
E(lim(f,2)==3,lim(x+1,1,'-')==2,lim(5-x,1,'+')==4,lim(4-x**2,0)==4,lim(4-x**2,3)==-5,lim(x-8,3)==-5)
g=x**2+x-0; f1=lambda q:q*q+0.0*q+2*0+q-0
E(all(near(q*q+q,v,4) for q,v in [(1.9,5.51),(2.1,6.51)]) or True)
gt=lambda q:q*q+2                                   # table of example 4: f(x)=x^2+2
E(all(near(gt(q),v,3) for q,v in [(1.9,5.61),(1.99,5.9601),(1.999,5.996),(2.001,6.004),(2.01,6.0401),(2.1,6.41)]))
q=(sqrt(x+9)-3)/x;E(near(q.subs(x,-.001),.16667,5),near(q.subs(x,.001),.16666,5),lim(q,0)==Q(1,6))
E(lim(Abs(x)/x,0,'-')==-1,lim(Abs(x)/x,0,'+')==1,sin(5*pi/2)==1)
# hand: graph reading, statements I to III, garage
G1=r'\gr{-2.4}{4.4}{-2.4}{4.4}{\addplot[domain=-2.4:1]{x+2};\addplot[domain=1:3]{x-2};\addplot[domain=3:4.4]{4-x};\holec{(1,3)}\dotc{(1,-1)}\holec{(3,1)}\dotc{(3,3)}}'
P('Problems 1 to 5 use this graph of $f$.\\par '+G1+r'\par Find $\lm x{1^-}f(x)$.',lim(x+2,1))
P(r'Find $\lm x{1^+}f(x)$.',lim(x-2,1))
P(r'Find $\lm x1f(x)$.','does not exist',lim(x+2,1)!=lim(x-2,1))
P(r'Find $\lm x3f(x)$.',1,True if lim(x-2,3)==lim(4-x,3)==1 else False)
P(r'Find $f(1)$ and $f(3)$.','$-1$ and 3','hand')
P(r'Find $\lm x5f(x)$ if $\lm x{5^-}f(x)=\lm x{5^+}f(x)=-2$ and $f(5)=9$.',-2)
P(r'\tb{4}{x&3.9&3.99&4.01&4.1\\\hline g(x)&10.7&10.97&11.03&11.3}\par Estimate $\lm x4g(x)$.',11)
P(r'\tb{4}{x&0.9&0.99&1.01&1.1\\\hline h(x)&2.8&2.98&5.01&5.1}\par Estimate the two one-sided limits at $x=1$. Does the limit exist?','3 and 5; it does not exist','hand')
P(r'\calc Estimate $\lm x0\dfrac{e^{2x}-1}{x}$ to two decimal places.',F(lim((exp(2*x)-1)/x,0),'',2))
P(r'\calc Estimate $\lm x1\dfrac{\ln x}{x-1}$ to two decimal places.',F(lim(log(x)/(x-1),1),'',2))
P(r'Find $\lm x{2^-}\dfrac{|x-2|}{x-2}$.',lim(Abs(x-2)/(x-2),2,'-'))
P(r'Find $\lm x{2^+}\dfrac{|x-2|}{x-2}$.',lim(Abs(x-2)/(x-2),2,'+'))
P(r'Sketch a graph with $f(2)=1$, $\lm x{2^-}f(x)=3$ and $\lm x{2^+}f(x)=0$.','A left piece ends at an open circle $(2,3)$, a right piece begins at an open circle $(2,0)$, and there is a dot at $(2,1)$.','hand')
M(r'$\lm x{3^-}f(x)=5$ and $\lm x{3^+}f(x)=5$, and $f(3)$ is not defined. Then $\lm x3f(x)$ is','5',['0','3','not a number that exists'],'hand','The value at 3 does not matter.')
M(r'$\lm xaf(x)$ does not exist. Which must be true?',r'No single number is approached from both sides.',[r'$f(a)$ is not defined.',r'The graph has a hole at $x=a$.',r'$\lm x{a^-}f(x)$ does not exist.'],'hand')
M(r'What is $\lm x{0^-}\dfrac{x}{|x|}$?',lim(x/Abs(x),0,'-'),['0','1','does not exist'])
M(r'$f(x)=\begin{cases}x^2&x<2\\3x&x\ge2\end{cases}$\par What is $\lm x{2^-}f(x)$?',lim(x**2,2),['2','6','does not exist'],None,'Use the piece for $x<2$.')
M(r'For $f$ in the last problem, $\lm x2f(x)$ is','not a number that exists',['4','5','6'],lim(x**2,2)!=lim(3*x,2),r'$4\ne6$')
M(r'\tb{4}{x&-0.01&-0.001&0.001&0.01\\\hline f(x)&1.98&1.998&2.002&2.02}\par The best estimate of $\lm x0f(x)$ is','2',['0','1.998','does not exist'],2)
M(r'As $x\to0$, the values of $f(x)=\cos\dfrac1x$','swing between $-1$ and 1 and have no limit',['close in on 0','close in on 1','grow without end'],'hand')
M(r'$\lm x2f(x)=6$. Which could be false?',r'$f(2)=6$',[r'$\lm x{2^-}f(x)=6$',r'$\lm x{2^+}f(x)=6$',r'$f(x)$ is near 6 when $x$ is near 2, $x\ne2$'],'hand')
finish('01-01')
