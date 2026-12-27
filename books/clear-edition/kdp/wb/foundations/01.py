from api import *

T('01-07')
R(r'Get $x$ alone. Undo $\times$ with $\div$. Undo $\div$ with $\times$. Do it to \textbf{both sides}.')
F(r'Solve: \; $7x=91$', [
 (r'\dfrac{7x}{\blk}=\dfrac{91}{\blk}', r'Divide both sides by the coefficient.'),
 (r'x=\blk', r'Work out $91\div 7$.'),
 (r'7(\blk)=91', r'Check: put your answer in place of $x$.')], ['7','7','13','13'])
P(r'$8x=72$', r'$x=9$', 8*9==72)
P(r'$6n=84$', r'$n=14$', 6*14==84)
P(r'$14y=126$', r'$y=9$', 14*9==126)
P(r'$175=7k$', r'$k=25$', 7*25==175)
P(r'$\dfrac{n}{5}=12$', r'$n=60$', Q(60,5)==12)
P(r'$\dfrac{t}{9}=8$', r'$t=72$', Q(72,9)==8)
P(r'$11=\dfrac{p}{13}$', r'$p=143$', Q(143,13)==11)
P(r'$\dfrac{w}{24}=0$', r'$w=0$', Q(0,24)==0)
P(r'$5x=6\times 35$', r'$x=42$', 5*42==6*35)
P(r'$\dfrac{h}{4}=60-23$', r'$h=148$', Q(148,4)==60-23)
M(r'Tobi solved $\dfrac{x}{6}=18$ like this: \; $18\div 6=3$, so $x=3$. What went wrong? Write the correct answer.', r'$x$ is divided by 6, so multiply by 6, not divide. $x=108$', Q(108,6)==18 and Q(3,6)!=18)
W(r'A phone battery gains 3 percent every minute. How many minutes does it take to gain 48 percent? Write an equation and solve it.', r'$3m=48$; 16 minutes', 3*16==48)
W(r'Eight friends share the cost of a bus. Each one pays \ifng{\naira 1,250}{\$12.50}. Write an equation and find the full cost.', r'\ifng{$\dfrac{c}{8}=1{,}250$; \naira 10,000}{$\dfrac{c}{8}=12.50$; \$100}', 8*1250==10000 and 8*Q(25,2)==100)
X(r'Solve $12x=156$.', r'$x=13$', 12*13==156)
X(r'Solve $\dfrac{n}{7}=15$.', r'$n=105$', Q(105,7)==15)
X(r'Solve $9m=50+31$.', r'$m=9$', 9*9==50+31)
