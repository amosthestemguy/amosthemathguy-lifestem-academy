from api import *
def ap(a,d,n): return a+(n-1)*d
def aps(a,d,n): return sum(a+i*d for i in range(n))
def gp(a,r,n): return a*Q(r)**(n-1)
def gps(a,r,n): return sum(a*Q(r)**i for i in range(n))

T('06-01',split=3)
R(r'Write the formula with a constant $k$. Put in the known values to find $k$. Write the formula again, then use it. Partial variation has two parts, so find \textbf{two} constants: $y=a+bx$.')
F(r'$z$ varies jointly as $x$ and $y$. $z=36$ when $x=3$ and $y=4$. Find $z$ when $x=5$ and $y=6$.', [
 (r'36=k\times 3\times\blk', r'Put the first set of values in $z=kxy$.'),
 (r'k=\blk', r'Divide 36 by 12.'),
 (r'z=\blk\,xy', r'Write the formula with its number.'),
 (r'z=3\times 5\times 6=\blk', r'Put in the new values.')], ['4','3','3','90'])
P(r'$z$ varies jointly as $x$ and $y$. $z=40$ when $x=4$ and $y=5$. Find the formula.', r'$z=2xy$', Q(40,4*5)==2)
P(r'With $z=5xy$, find $x$ when $z=90$ and $y=6$.', r'$x=3$', solve(5*x*6-90)==[3])
P(r'$V$ varies jointly as $h$ and the square of $r$. $V=48$ when $h=3$ and $r=2$. Find $V$ when $h=2$ and $r=5$.', r'200', Q(48,3*2**2)*2*5**2==200)
P(r'$y$ varies directly as $x$ and inversely as $z$. $y=6$ when $x=9$ and $z=3$. Find $y$ when $x=20$ and $z=8$.', r'5', Q(6*3,9)*20/8==5)
P(r'$x$ varies directly as $y$ and inversely as the square of $z$. $x=2$ when $y=9$ and $z=3$. Find $x$ when $y=50$ and $z=5$.', r'4', Q(2*9,9)*50/25==4)
P(r'(JAMB style) $P$ varies directly as $Q$ and inversely as the square root of $R$. $P=6$ when $Q=4$ and $R=4$. Find $P$ when $Q=12$ and $R=9$.\wbopts{4}{9}{12}{36}', r'C (12)', Q(6*2,4)*12/3==12)
P(r'$y$ is partly constant and partly varies as $x$. $y=10$ when $x=2$, and $y=22$ when $x=6$. Find the formula.', r'$y=4+3x$', solve([a_+2*b_-10,a_+6*b_-22])=={a_:4,b_:3})
P(r'$y$ is partly constant and partly varies as $x$. $y=13$ when $x=3$, and $y=25$ when $x=9$. Find $y$ when $x=20$.', r'47', (a_+20*b_).subs(solve([a_+3*b_-13,a_+9*b_-25]))==47)
P(r'$y$ is the sum of two parts. One varies as $x$ and the other varies inversely as $x$. $y=11$ when $x=1$, and $y=10$ when $x=2$. Find $y$ when $x=4$.', r'14', (4*a_+b_/4).subs(solve([a_+b_-11,2*a_+b_/2-10]))==14)
P(r'(WAEC style) The cost of sewing uniforms is partly constant and partly varies as the number of uniforms. 15 uniforms cost \naira 52,500 and 40 uniforms cost \naira 115,000. (a)~Find the constant part. (b)~How many uniforms cost \naira 202,500?', r'(a) \naira 15,000; (b) 75', solve([a_+15*b_-52500,a_+40*b_-115000,a_+n_*b_-202500],[a_,b_,n_],dict=True)==[{a_:15000,b_:2500,n_:75}])
M(r'$y$ is partly constant and partly varies as $x$. $y=8$ when $x=2$, and $y=14$ when $x=5$. Kemi wrote $y=kx$, so $8=2k$ and $k=4$. Then $y=40$ when $x=10$. What went wrong? Find the correct $y$ when $x=10$.', r'Kemi left out the constant part. Use $y=a+bx$: $b=2$, $a=4$, so $y=24$.', (a_+10*b_).subs(solve([a_+2*b_-8,a_+5*b_-14]))==24)
W(r'The resistance of a heater wire varies directly as its length and inversely as the square of its thickness. A wire 5 m long and 0.5 mm thick has a resistance of 28 ohms. Find the resistance of a wire 8 m long and 1 mm thick.', r'11.2 ohms ($k=1.4$)', Q(28)*Q(1,4)/5*8/1==Q(112,10))
W(r'The charge for hiring a generator is partly fixed and partly varies as the time. It is \naira 27,000 for 3 hours and \naira 52,000 for 8 hours. Find the charge for 12 hours.', r'\naira 72,000 (\naira 12,000 fixed, \naira 5,000 an hour)', (a_+12*b_).subs(solve([a_+3*b_-27000,a_+8*b_-52000]))==72000)
X(r'$z=kxy$, and $z=42$ when $x=2$ and $y=7$. Find $k$.', r'$k=3$', Q(42,14)==3)
X(r'$y=\dfrac{5x}{z}$. Find $y$ when $x=12$ and $z=10$.', r'$y=6$', Q(5*12,10)==6)
X(r'$y=a+bx$. $y=5$ when $x=1$; $y=9$ when $x=3$. Find $a$, $b$.', r'$a=3$, $b=2$', solve([a_+b_-5,a_+3*b_-9])=={a_:3,b_:2})

T('06-02',split=3)
R(r'First term $a$, common difference $d$. \; $T_n=a+(n-1)d$. \; $S_n=\dfrac{n}{2}\left[2a+(n-1)d\right]$ \; or \; $S_n=\dfrac{n}{2}(a+l)$, where $l$ is the last term.')
F(r'Find the 12th term of $6, 11, 16, \ldots$', [
 (r'a=6,\quad d=\blk', r'Second term take away first term'),
 (r'T_{12}=6+\blk\times 5', r'Count the steps from term 1 to term 12.'),
 (r'=6+\blk', r'Multiply before you add.'),
 (r'=\blk', r'')], ['5','11','55','61'])
P(r'Find the 11th term of $4, 10, 16, \ldots$', r'64', ap(4,10-4,11)==64)
P(r'Find the 16th term of $45, 42, 39, \ldots$', r'0', ap(45,42-45,16)==0)
P(r'Find a formula for the $n$th term of $9, 13, 17, \ldots$', r'$4n+5$', [4*n+5 for n in (1,2,3)]==[9,13,17])
P(r'Which term of $8, 15, 22, \ldots$ is 141?', r'the 20th', solve(8+7*(n_-1)-141)==[20])
P(r'(JAMB style) The 5th term of an AP is 19 and the 11th term is 43. Find the common difference.\wbopts{3}{4}{6}{24}', r'B (4)', solve([a_+4*b_-19,a_+10*b_-43])[b_]==4)
P(r'Find $x$ if $9$, $x$ and $31$ are consecutive terms of an AP.', r'20', solve(x-9-(31-x))==[20])
P(r'$k+2$, $3k$ and $4k+1$ are consecutive terms of an AP. Find $k$.', r'$k=3$', solve(3*x-(x+2)-(4*x+1-3*x))==[3])
P(r'Find the sum of the first 12 terms of $3, 9, 15, \ldots$', r'432', aps(3,6,12)==432)
P(r'How many terms of $5, 7, 9, \ldots$ add up to 140?', r'10', aps(5,2,10)==140)
P(r'(WAEC style) The 7th term of an AP is 26 and the sum of its first 7 terms is 119. Find the first term, the common difference and the sum of the first 20 terms.', r'$a=8$, $d=3$, $S_{20}=730$', ap(8,3,7)==26 and aps(8,3,7)==119 and aps(8,3,20)==730)
M(r'Bola found the 10th term of $7, 12, 17, \ldots$ like this: \; $T_{10}=7+10\times 5=57$. What went wrong? Write the correct answer.', r'From term 1 to term 10 there are 9 steps, not 10. $T_{10}=7+9\times 5=52$', ap(7,5,10)==52)
W(r'A runner trains 3 km in week 1. Each week the distance is 1.5 km more than the week before. Find the distance in week 9 and the total for the 9 weeks.', r'15 km; 81 km', ap(3,Q(3,2),9)==15 and aps(3,Q(3,2),9)==81)
W(r'Pipes are stacked in rows. The bottom row has 18 pipes. Each row has 1 pipe fewer than the row below. The top row has 6 pipes. How many rows are there, and how many pipes?', r'13 rows; 156 pipes', len(range(6,19))==13 and sum(range(6,19))==156)
X(r'Find the 8th term of the AP $5, 9, 13, \ldots$', r'33', ap(5,4,8)==33)
X(r'Find the sum $1+2+3+\cdots+20$.', r'210', sum(range(21))==210)
X(r'$6$, $x$, $20$ are consecutive terms of an AP. Find $x$.', r'13', Q(6+20,2)==13)

T('06-03',split=3)
R(r'First term $a$, common ratio $r$ (any term $\div$ the term before it). \; $T_n=ar^{n-1}$. \; For three consecutive terms $p$, $x$, $q$ of a GP: $x^2=pq$.')
F(r'Find the 6th term of $6, 12, 24, \ldots$', [
 (r'r=\dfrac{12}{6}=\blk', r'Second term divided by first term'),
 (r'T_6=6\times 2^{\blk}', r'Count the steps from term 1 to term 6.'),
 (r'=6\times\blk', r'Do the power first.'),
 (r'=\blk', r'')], ['2','5','32','192'])
P(r'Find the 5th term of $2, 8, 32, \ldots$', r'512', gp(2,4,5)==512)
P(r'Find the 6th term of $96, 48, 24, \ldots$', r'3', gp(96,Q(48,96),6)==3)
P(r'Find the 6th term of $2, -4, 8, \ldots$', r'$-64$', gp(2,-2,6)==-64)
P(r'Find a formula for the $n$th term of $4, 20, 100, \ldots$', r'$4\times 5^{n-1}$', [4*5**(n-1) for n in (1,2,3)]==[4,20,100])
P(r'Say whether each is an AP, a GP or neither: (a)~$2, 10, 50$, \ (b)~$2, 10, 18$, \ (c)~$2, 10, 20$.', r'(a) GP; (b) AP; (c) neither', 10*10==2*50 and 2*10==2+18 and 2*10!=2+20 and 100!=40)
P(r'Which term of $5, 15, 45, \ldots$ is 1,215?', r'the 6th', gp(5,3,6)==1215)
P(r'The 2nd term of a GP is 10 and the 5th term is 80. Find $a$ and $r$.', r'$a=5$, $r=2$', gp(5,2,2)==10 and gp(5,2,5)==80)
P(r'(JAMB style) Find the positive geometric mean of 8 and 18.\wbopts{10}{12}{13}{144}', r'B (12)', sqrt(8*18)==12)
P(r'$x-4$, $x$ and $x+6$ are consecutive terms of a GP. Find $x$.', r'$x=12$', solve(x**2-(x-4)*(x+6))==[12])
P(r'(WAEC style) The 3rd term of a GP is 36 and the 6th term is 972. Find the common ratio, the first term and the 7th term.', r'$r=3$, $a=4$, $T_7=2{,}916$', gp(4,3,3)==36 and gp(4,3,6)==972 and gp(4,3,7)==2916)
M(r'Musa found the 4th term of $5, 10, 20, \ldots$ like this: \; $T_4=(5\times 2)^3=10^3=1{,}000$. What went wrong? Write the correct answer.', r'Only $r$ has the power, not $a$. $T_4=5\times 2^3=40$', gp(5,2,4)==40)
W(r'The number of bacteria in warm food can double every 20 minutes. Some rice has 500 bacteria at noon. How many are there at 2 p.m.?', r'32,000 (6 doublings)', 500*2**(120//20)==32000)
W(r'A motorcycle costs \naira 1,500,000. It loses 10\% of its value each year. Find its value after 3 years.', r'\naira 1,093,500', 1500000*Q(9,10)**3==1093500)
X(r'Find the 5th term of the GP $3, 12, 48, \ldots$', r'768', gp(3,4,5)==768)
X(r'Find the common ratio of the GP $54, 18, 6, \ldots$', r'$\dfrac{1}{3}$', Q(18,54)==Q(6,18)==Q(1,3))
X(r'$3$, $x$, $27$ are consecutive terms of a GP, $x>0$. Find $x$.', r'9', sqrt(81)==9 and 3*27==81)

T('06-04',split=3)
R(r'$r>1$: $S_n=\dfrac{a(r^n-1)}{r-1}$. \quad $r<1$: $S_n=\dfrac{a(1-r^n)}{1-r}$. \quad Without end, only when $-1<r<1$: $S_\infty=\dfrac{a}{1-r}$.')
F(r'Find the sum of the first 5 terms of $3, 12, 48, \ldots$', [
 (r'a=3,\quad r=\blk', r'$12\div 3$'),
 (r'S_5=\dfrac{3(4^5-1)}{4-1}', r'$r$ is more than 1, so use the first formula.'),
 (r'4^5=\blk', r'Do the power first.'),
 (r'S_5=\dfrac{3\times 1{,}023}{3}=\blk', r'Take away 1. Then multiply and divide.')], ['4','1,024','1,023'])
P(r'Find the sum of the first 6 terms of $1, 3, 9, \ldots$', r'364', gps(1,3,6)==364)
P(r'Find the sum of the first 5 terms of $162, 54, 18, \ldots$', r'242', gps(162,Q(1,3),5)==242)
P(r'Find the sum of the first 4 terms of $3, -6, 12, \ldots$', r'$-15$', gps(3,-2,4)==-15)
P(r'How many terms of $4, 8, 16, \ldots$ add up to 508?', r'7', gps(4,2,7)==508)
P(r'Find the sum to infinity of $20, 5, \dfrac{5}{4}, \ldots$', r'$\dfrac{80}{3}$', 20/(1-Q(5,20))==Q(80,3))
P(r'Find the sum to infinity of $24, -12, 6, \ldots$', r'16', 24/(1-Q(-12,24))==16)
P(r'(JAMB style) The sum to infinity of a GP is 45 and the first term is 15. Find the common ratio.\wbopts{$\frac{1}{3}$}{$\frac{1}{2}$}{$\frac{2}{3}$}{$3$}', r'C ($\frac{2}{3}$)', 15/(1-Q(2,3))==45)
P(r'Write $0.555\ldots$ as a fraction.', r'$\dfrac{5}{9}$', Q(5,10)/(1-Q(1,10))==Q(5,9))
P(r'Write $0.272727\ldots$ as a fraction.', r'$\dfrac{3}{11}$', Q(27,100)/(1-Q(1,100))==Q(3,11))
P(r'(WAEC style) The 2nd term of a GP is 9 and its sum to infinity is 36. Find the common ratio, the first term and the sum of the first 4 terms.', r'$r=\frac{1}{2}$, $a=18$, $S_4=\frac{135}{4}$', solve(36*(1-x)*x-9)==[Rational(1,2)] and 36*Q(1,2)==18 and gps(18,Q(1,2),4)==Q(135,4))
M(r'Ada found the sum to infinity of $2, 4, 8, \ldots$ like this: \; $S_\infty=\dfrac{2}{1-2}=-2$. What went wrong? What is the correct answer?', r'$r=2$ is not between $-1$ and 1, so the formula cannot be used. There is no sum to infinity.', not -1<Q(4,2)<1)
W(r'A ball is dropped from 10 m. Each bounce is $\dfrac{3}{5}$ as high as the one before. How far does it travel before it stops?', r'40 m', 10+2*(6/(1-Q(3,5)))==40)
W(r'More than 2,200 years ago, Archimedes used the sum $1+\dfrac{1}{4}+\dfrac{1}{16}+\dfrac{1}{64}+\cdots$ to find an area under a curve. Find this sum.', r'$\dfrac{4}{3}$', 1/(1-Q(1,4))==Q(4,3))
X(r'Find the sum of the first 5 terms of the GP $2, 4, 8, \ldots$', r'62', gps(2,2,5)==62)
X(r'Find the sum to infinity of $9, 3, 1, \ldots$', r'$\dfrac{27}{2}$', 9/(1-Q(1,3))==Q(27,2))
X(r'Write $0.888\ldots$ as a fraction.', r'$\dfrac{8}{9}$', Q(8,10)/(1-Q(1,10))==Q(8,9))
