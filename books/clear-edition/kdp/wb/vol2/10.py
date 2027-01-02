from api import *
def rd(v,shown,d): return near(v,shown,.5*10**-d)
ln=math.log

T('10-079',split=3)
R(r'In $y=ab^x$ the $y$-intercept is $(0,a)$. The base $b$ decides: $b>1$ is growth, $0<b<1$ is decay. Each step of 1 to the right multiplies $y$ by $b$.')
F(r'For $f(x)=5\cdot 2^x$, find $f(3)$ and $f(-1)$.', [
 (r'f(3)=5\cdot 2^{3}=5\cdot\blk', r'Put 3 in the exponent. Power first.'),
 (r'f(3)=\blk', r'Then multiply by 5.'),
 (r'f(-1)=5\cdot 2^{-1}=5\cdot\dfrac{1}{\blk}', r'A negative exponent means a reciprocal.'),
 (r'f(-1)=\blk', r'Multiply.')], ['8','40','2',r'$\frac52$'])
P(r'$f(x)=3^x$. Find $f(4)$.', r'81', 3**4==81)
P(r'$f(x)=2^x$. Find $f(-4)$.', r'$\frac{1}{16}$', Q(2)**-4==Q(1,16))
P(r'$f(x)=2\cdot 5^x$. Find $f(0)$ and $f(2)$.', r'2 and 50', (2*5**0,2*5**2)==(2,50))
P(r'$g(x)=12\left(\dfrac12\right)^x$. Find $g(2)$ and $g(-1)$.', r'3 and 24', (12*Q(1,2)**2,12*Q(1,2)**-1)==(3,24))
P(r'Growth or decay? Give the $y$-intercept: \; $y=9(0.7)^x$', r'decay; $(0,9)$', 0<0.7<1 and 9*0.7**0==9)
P(r'Growth or decay? Give the $y$-intercept: \; $y=5\cdot 2^{-x}$', r'decay ($b=\frac12$); $(0,5)$', Q(2)**-1==Q(1,2) and 5*2**0==5)
P(r'Give the asymptote and the $y$-intercept of $y=3^x-6$.', r'$y=-6$; $(0,-5)$', 3**0-6==-5 and near(3.0**-40-6,-6))
P(r'The graph of $y=ab^x$ passes through $(0,4)$ and $(3,32)$. Find $a$ and $b$.', r'$a=4$, $b=2$', 4*2**0==4 and 4*2**3==32)
P(r'The graph of $y=ab^x$ passes through $(1,12)$ and $(3,108)$. Find $a$ and $b$.', r'$a=4$, $b=3$', 4*3==12 and 4*3**3==108)
P(r'Find $y$ for $x=-1,0,1,2$. Then graph $y=2^x-2$. Draw the asymptote as a dashed line.\par\centering\grid[.36]{5}', r'$y=-\frac32,-1,0,2$; asymptote $y=-2$', [Q(2)**k-2 for k in(-1,0,1,2)]==[Q(-3,2),-1,0,2])
M(r'For $f(x)=2\cdot 3^x$, a student writes $f(2)=6^2=36$. What went wrong? Write the correct answer.', r'The 2 is not part of the base. Do the power first: $2\cdot 3^2=2\cdot 9=18$', 2*3**2==18 and 6**2!=18)
W(r'In an old story about chess, a king puts 1 grain of rice on square 1, 2 on square 2, 4 on square 3, and so on. The number doubles each time. How many grains go on square 11?', r'$2^{10}=1{,}024$ grains', 2**(11-1)==1024)
W(r'One sheet of window film lets 0.8 of the light through. Write a rule for the part of the light that gets through $x$ sheets. Find it for 3 sheets.', r'$y=(0.8)^x$; 0.512 of the light', Q(8,10)**3==Q(512,1000))
X(r'$f(x)=4\cdot 2^x$. Find $f(3)$.', r'32', 4*2**3==32)
X(r'Growth or decay: $y=3(0.9)^x$', r'decay', 0<0.9<1)
X(r'Give the $y$-intercept of $y=6\cdot 5^x$.', r'$(0,6)$', 6*5**0==6)

T('10-080',split=3)
R(r'Growth: $A=P(1+r)^t$. \; Decay: $A=P(1-r)^t$. \; Half-life $h$: $A=P\left(\frac12\right)^{t/h}$. \; Doubling time $d$: $A=P\cdot 2^{t/d}$.')
F(r'A \$20,000 car loses 12\% of its value each year. Find its value after 3 years.', [
 (r'1-0.12=\blk', r'Decay factor: this part is left each year.'),
 (r'A=20{,}000(\blk)^3', r'$t=3$. Multiply by the factor 3 times.'),
 (r'A\approx\$\,\blkl', r'Power first, then multiply. Round to the cent.')], ['0.88','0.88',r'\$13,629.44'])
P(r'Write the growth factor for a 7\% increase.', r'1.07', near(1+7/100,1.07))
P(r'Write the decay factor for a 22\% decrease.', r'0.78', near(1-22/100,0.78))
P(r'Give the rate. Growth or decay? \; $y=150(1.045)^t$', r'4.5\% growth', near(1.045-1,.045))
P(r'Give the rate. Growth or decay? \; $y=60(0.71)^t$', r'29\% decay', near(1-.71,.29))
P(r'\$700 grows 3\% each year. Find its value after 4 years, to the cent.', r'\$787.86', rd(700*1.03**4,787.86,2))
P(r'A village of 4,000 people loses 2\% of its people each year. Find the population after 10 years.', r'about 3,268 people', rd(4000*.98**10,3268,0))
P(r'A 160 mg dose has a half-life of 3 hours. How much is left after 12 hours?', r'10 mg', 160*Q(1,2)**(12//3)==10)
P(r'A culture of 25 cells doubles every 5 hours. Find the number after 20 hours.', r'400 cells', 25*2**(20//5)==400)
P(r'A 96 g sample has a half-life of 4 years. How long until 3 g is left?', r'20 years', 96*Q(1,2)**(20//4)==3)
P(r'A town grows from 2,500 to 3,025 people in 2 years. Find the yearly growth rate.', r'10\%', 2500*Q(11,10)**2==3025)
M(r'A \$600 bike loses 25\% of its value each year. For its value after 2 years, a student writes $600(0.25)^2=\$37.50$. What went wrong? Write the correct answer.', r'0.25 is the part that is lost. The part that is left is $1-0.25=0.75$. $600(0.75)^2=\$337.50$', 600*Q(3,4)**2==Q(675,2) and 600*Q(1,4)**2==Q(75,2))
W(r'A cup of coffee has 160 mg of caffeine. The half-life of caffeine in the body is about 5 hours. About how much is left after 15 hours?', r'20 mg', 160*Q(1,2)**(15//5)==20)
W(r'An \$800 phone is worth \$392 after 2 years. Find the yearly rate of decrease.', r'$(1-r)^2=0.49$; 30\%', 800*Q(7,10)**2==392)
X(r'Write the decay factor for an 8\% decrease.', r'0.92', near(1-.08,.92))
X(r'\$500 grows 10\% each year. Find its value after 2 years.', r'\$605', 500*Q(11,10)**2==605)
X(r'An 80 mg dose has a half-life of 2 hours. How much is left after 6 hours?', r'10 mg', 80*Q(1,2)**3==10)

T('10-081',split=3)
R(r'$e\approx 2.71828$ is a number. It follows the same exponent rules as any base. Continuous growth: $A=Pe^{rt}$. For continuous decay, $r$ is negative.')
F(r'\$3,000 is invested at 5\% compounded continuously. Find the value after 4 years.', [
 (r'A=3{,}000e^{0.05(4)}', r'$P=3{,}000$, $r=0.05$, $t=4$'),
 (r'A=3{,}000e^{k},\quad k=\blk', r'Multiply the exponent first.'),
 (r'A\approx 3{,}000(\blkl)', r'Use the $e^x$ key. Write 5 decimals.'),
 (r'A\approx\$\,\blkl', r'Round to the cent.')], ['0.2','1.22140',r'\$3,664.21'])
P(r'Evaluate $e^4$ to 3 decimals.', r'54.598', rd(exp(4),54.598,3))
P(r'Evaluate $e^{-0.5}$ to 4 decimals.', r'0.6065', rd(exp(-.5),.6065,4))
P(r'$f(x)=8e^x$. Find $f(0)$ and $f(2)$. Round to 3 decimals.', r'8 and 59.112', 8*exp(0)==8 and rd(8*exp(2),59.112,3))
P(r'$f(x)=50e^{-0.2x}$. Find $f(5)$ to 3 decimals.', r'18.394', rd(50*exp(-.2*5),18.394,3))
P(r'Simplify $\dfrac{e^7\cdot e^3}{e^4}$.', r'$e^6$', near(exp(7)*exp(3)/exp(4),exp(6)))
P(r'Simplify $\dfrac{(e^3)^4}{e^5}$.', r'$e^7$', near(exp(3)**4/exp(5),exp(7)))
P(r'Growth or decay? Give the $y$-intercept: \; $y=6e^{-2x}$', r'decay; $(0,6)$', 6*exp(0)==6 and 6*exp(-2)<6)
P(r'Give the asymptote and the $y$-intercept of $y=4e^x-7$.', r'$y=-7$; $(0,-3)$', 4*exp(0)-7==-3 and near(4*exp(-40)-7,-7))
P(r'A culture of 400 bacteria grows continuously at 25\% per hour. Find the number after 6 hours.', r'about 1,793 bacteria', rd(400*exp(.25*6),1793,0))
P(r'Find $y$ to 1 decimal for $x=-1,0,1,2$. Then graph $y=e^x-2$ and its asymptote.\par\centering\grid[.33]{6}', r'$y=-1.6,-1,0.7,5.4$; asymptote $y=-2$', all(rd(exp(k)-2,v,1) for k,v in((-1,-1.6),(0,-1),(1,.7),(2,5.4))))
M(r'A student writes $100e^{-2}=-100e^2\approx -738.9$. What went wrong? Write the correct answer to 2 decimals.', r'A negative exponent means a reciprocal, not a negative number. $\frac{100}{e^2}\approx 13.53$', rd(100*exp(-2),13.53,2) and rd(-100*exp(2),-738.9,1))
W(r'Tea cools so that $T=72+118e^{-0.06t}$ (${}^\circ$F, $t$ in minutes). Find $T$ at the start and after 10 minutes. Round to 1 decimal.', r'$190\,{}^\circ$F and $136.8\,{}^\circ$F', 72+118==190 and rd(72+118*exp(-.6),136.8,1))
W(r'Air pressure is about $P=101.3e^{-0.12h}$ (kilopascals, $h$ in kilometers above the sea). Find the pressure on a mountain 5 km high. Round to 1 decimal.', r'55.6 kilopascals', rd(101.3*exp(-.12*5),55.6,1))
X(r'Evaluate $e^0+4$.', r'5', exp(0)+4==5)
X(r'Simplify $\dfrac{e^8}{e^5}$.', r'$e^3$', near(exp(8)/exp(5),exp(3)))
X(r'Give the asymptote of $y=e^x+9$.', r'$y=9$', near(exp(-40)+9,9))

T('10-082',cols=3,split=2)
R(r'To find $\log_b x$, ask: \textbf{$b$ to what power gives $x$?} \; $\log x$ has base 10. $\ln x$ has base $e$. The number $x$ must be positive.')
F(r'Evaluate $\log_4\dfrac{1}{64}$.', [
 (r'4^{n}=64,\quad n=\blk', r'First use the 64.'),
 (r'4^{m}=\vcenter{\vskip3pt\hbox{$\dfrac{1}{64}$}\vskip3pt},\quad m=\blk', r'A reciprocal needs a negative exponent.'),
 (r'\log_4\vcenter{\vskip3pt\hbox{$\dfrac{1}{64}$}\vskip3pt}=\blk', r'The logarithm is the exponent.')], ['3',r'$-3$',r'$-3$'])
P(r'Evaluate $\log_3 27$.', r'3', 3**3==27)
P(r'Evaluate $\log_2 128$.', r'7', 2**7==128)
P(r'Evaluate $\log_6 6$ and $\log_6 1$.', r'1 and 0', (6**1,6**0)==(6,1))
P(r'Evaluate $\log_3\dfrac{1}{81}$.', r'$-4$', Q(3)**-4==Q(1,81))
P(r'Evaluate $\log_{64}8$.', r'$\frac12$', sqrt(64)==8)
P(r'Evaluate $\log_8 32$.', r'$\frac53$', sp.root(8,3)**5==32)
P(r'Evaluate $\log 10{,}000$.', r'4', 10**4==10000)
P(r'Evaluate $\log 0.1$.', r'$-1$', Q(10)**-1==Q(1,10))
P(r'Evaluate $\ln e^{-4}$.', r'$-4$', near(ln(exp(-4)),-4))
P(r'Evaluate $\ln\sqrt[3]{e}$.', r'$\frac13$', near(ln(exp(1)**(1/3)),1/3))
P(r'Is $\log_4(-16)$ defined? Why?', r'no; a power of 4 is never negative', all(4.0**k>0 for k in range(-9,9)))
P(r'Between which two whole numbers is $\log_2 40$?', r'5 and 6', 2**5<40<2**6)
M(r'A student writes $\log_5 25=5$, because $5\cdot 5=25$. What went wrong? Write the correct answer.', r'Ask for the power of 5, not the number that multiplies 5. $5^2=25$, so $\log_5 25=2$', 5**2==25)
W(r'DNA is written with 4 letters: A, C, G, T. A strip of $n$ letters can be written in $4^n$ ways. How many letters are needed for 1,024 different strips? Write a logarithm and find it.', r'$\log_4 1{,}024=5$ letters', 4**5==1024)
W(r'John Napier published the first table of logarithms in 1614. Henry Briggs then made tables with base 10. Between which two whole numbers is $\log 2{,}000$?', r'3 and 4', 10**3<2000<10**4)
X(r'Evaluate $\log_2 64$.', r'6', 2**6==64)
X(r'Evaluate $\log 100$.', r'2', 10**2==100)
X(r'Evaluate $\log_5\dfrac15$.', r'$-1$', Q(5)**-1==Q(1,5))

T('10-083',split=3)
R(r'$b^y=x$ and $\log_b x=y$ say the same thing. The base stays the base. The logarithm equals the exponent.')
F(r'Solve $\log_4 x=\dfrac52$.', [
 (r'\blk^{\;5/2}=x', r'Write in exponential form. The base stays the base.'),
 (r'x=\left(\sqrt{\blk}\right)^5', r'The power $\frac12$ is a square root.'),
 (r'x=(\blk)^5', r'Square root first.'),
 (r'x=\blk', r'Then the 5th power.')], ['4','4','2','32'])
P(r'Write $2^7=128$ in logarithmic form.', r'$\log_2 128=7$', 2**7==128)
P(r'Write $10^{-3}=0.001$ in logarithmic form.', r'$\log 0.001=-3$', Q(10)**-3==Q(1,1000))
P(r'Write $e^x=15$ in logarithmic form.', r'$\ln 15=x$', near(exp(ln(15)),15))
P(r'Write $\log_7 49=2$ in exponential form.', r'$7^2=49$', 7**2==49)
P(r'Write $\log_{81}9=\dfrac12$ in exponential form.', r'$81^{1/2}=9$', sqrt(81)==9)
P(r'Write $\ln y=4$ in exponential form.', r'$e^4=y$', near(ln(exp(4)),4))
P(r'Solve $\log_3 x=4$.', r'$x=81$', 3**4==81)
P(r'Solve $\log_2 x=-5$.', r'$x=\frac{1}{32}$', Q(2)**-5==Q(1,32))
P(r'Solve $\log_{25}x=\dfrac32$.', r'$x=125$', sp.sqrt(25)**3==125)
P(r'Solve $\log_x 1{,}000=3$.', r'$x=10$', 10**3==1000)
P(r'Solve $\log_x 4=\dfrac23$.', r'$x=8$', sp.root(8,3)**2==4)
P(r'Solve $\log_{16}32=y$.', r'$y=\frac54$', solve(Eq(4*x,5),x)==[Rational(5,4)] and 2**4==16 and 2**5==32)
M(r'To solve $\log_2 x=10$, a student writes $10^2=x$, so $x=100$. What went wrong? Write the correct answer.', r'The base is 2 and the exponent is 10. The student traded them. $x=2^{10}=1{,}024$', 2**10==1024)
W(r'Loudness in decibels is $L=10\log R$. $R$ tells how many times as strong the sound is as the faintest sound we hear. A vacuum cleaner is 70 decibels. Find $R$.', r'$\log R=7$, so $R=10^7=10{,}000{,}000$', 10*log10(10**7)==70)
W(r'One cell splits into 2, then 4, then 8. After $n$ rounds there are $N$ cells, and $\log_2 N=n$. Find $N$ after 12 rounds.', r'$N=2^{12}=4{,}096$ cells', 2**12==4096)
X(r'Write $6^2=36$ in logarithmic form.', r'$\log_6 36=2$', 6**2==36)
X(r'Solve $\log_2 x=5$.', r'$x=32$', 2**5==32)
X(r'Solve $\log_x 25=2$.', r'$x=5$', 5**2==25)

T('10-084',split=3)
R(r'Add logarithms: multiply inside. Subtract: divide inside. An exponent comes to the front. \; Change of base: $\log_b M=\frac{\ln M}{\ln b}$.')
F(r'Expand $\log_2\dfrac{16x^3}{y}$.', [
 (r'\log_2(16x^3)-\log_2\blk', r'Quotient rule: subtract.'),
 (r'\log_2 16+\log_2\blk-\log_2 y', r'Product rule: add.'),
 (r'\blk+\blk\log_2 x-\log_2 y', r'Evaluate $\log_2 16$. Power rule: the exponent comes to the front.')], ['$y$','$x^3$','4','3'])
ev=lambda b,M: ln(M)/ln(b)
P(r'Evaluate $\log_6 4+\log_6 9$.', r'2', 4*9==6**2)
P(r'Evaluate $\log_5 75-\log_5 3$.', r'2', Q(75,3)==5**2)
P(r'Evaluate $\log_2 8^5$.', r'15', 8**5==2**15)
P(r'Evaluate $3\log 2+\log 125$.', r'3', 2**3*125==10**3)
P(r'Expand $\log_3\dfrac{x^4y}{z^2}$.', r'$4\log_3 x+\log_3 y-2\log_3 z$', near(ev(3,2.5**4*7/1.7**2),4*ev(3,2.5)+ev(3,7)-2*ev(3,1.7)))
P(r'Expand $\ln\dfrac{\sqrt[3]{x}}{y^2}$.', r'$\frac13\ln x-2\ln y$', near(ln(5**(1/3)/3**2),ln(5)/3-2*ln(3)))
P(r'Write as one logarithm: \; $3\log x+\log y-2\log z$', r'$\log\frac{x^3y}{z^2}$', near(3*log10(5)+log10(7)-2*log10(3),log10(5**3*7/3**2)))
P(r'Write as one logarithm: \; $\ln 40-3\ln 2$', r'$\ln 5$', Q(40,2**3)==5)
P(r'Given $\log 2\approx 0.301$ and $\log 3\approx 0.477$, estimate $\log 24$.', r'1.380', 2**3*3==24 and near(3*.301+.477,1.380))
P(r'Evaluate $\log_4 75$ to 3 decimals.', r'3.114', rd(ln(75)/ln(4),3.114,3))
M(r'A student writes $\log_2(8+8)=\log_2 8+\log_2 8=6$. What went wrong? Write the correct answer.', r'There is no rule for the logarithm of a sum. Add first: $\log_2 16=4$', 2**4==8+8 and 3+3==6)
W(r'Before calculators, people multiplied by adding logarithms. $\log 3.2\approx 0.505$ and $\log 2.5\approx 0.398$. Add them. Your answer is the logarithm of what product?', r'0.903; $3.2\times 2.5=8$, and $\log 8\approx 0.903$', near(.505+.398,.903) and rd(log10(3.2*2.5),.903,3) and near(3.2*2.5,8))
W(r'A sound that is $k$ times as strong is $10\log k$ decibels louder. A drill makes a sound 500 times as strong as a fan. How many decibels louder is it? Round to the nearest whole number.', r'$10\log 500\approx 27$ decibels', rd(10*log10(500),27,0))
X(r'Evaluate $\log_3 6+\log_3 1.5$.', r'2', 6*Q(3,2)==3**2)
X(r'Evaluate $\log_7 7^8$.', r'8', near(ev(7,7**8),8))
X(r'Write as one logarithm: $\ln 5+\ln 9$', r'$\ln 45$', near(ln(5)+ln(9),ln(45)))

T('10-085',split=3)
R(r'$y=\log_b x$ is the inverse of $y=b^x$: swap $x$ and $y$. Domain: argument $>0$. Asymptote: argument $=0$. $x$-intercept of $y=\log_b(\ldots)$: argument $=1$.')
F(r'Find the domain, the asymptote and the $x$-intercept of $y=\log_2(x-6)$.', [
 (r'x-6>0,\quad x>\blk', r'Domain: the argument must be positive.'),
 (r'x=\blk', r'Asymptote: the argument is 0.'),
 (r'x-6=\blk', r'$x$-intercept: $\log_2 1=0$.'),
 (r'x=\blk\,,\quad(\blk\;,0)', r'Add 6. Write the point.')], ['6','6','1','7','7'])
P(r'Find the domain and the asymptote of $y=\log_5(x+2)$.', r'$x>-2$; $x=-2$', solve(x+2,x)==[-2])
P(r'Find the domain and the asymptote of $y=\ln(10-x)$.', r'$x<10$; $x=10$', solve(10-x,x)==[10] and 10-9>0)
P(r'Find the domain and the asymptote of $y=\log(3x-12)$.', r'$x>4$; $x=4$', solve(3*x-12,x)==[4] and 3*5-12>0)
P(r'The point $(3,125)$ is on $y=5^x$. Which point is on $y=\log_5 x$?', r'$(125,3)$', 5**3==125)
P(r'Write the inverse of $y=8^x$.', r'$y=\log_8 x$', near(ev(8,8**2.5),2.5))
P(r'Does $y=\log_{0.4}x$ rise or fall?', r'falls', ln(3)/ln(.4)<ln(2)/ln(.4))
P(r'Find the $x$-intercept of $y=\log_6(x+9)$.', r'$(-8,0)$', -8+9==1)
P(r'Find the $x$-intercept of $y=\log_2 x-5$.', r'$(32,0)$', 2**5==32)
P(r'Find the $y$-intercept of $y=\log_5(x+25)$.', r'$(0,2)$', 5**2==0+25)
P(r'Find $y$ for $x=0,1,3,7$. Then graph $y=\log_2(x+1)$ and its asymptote.\par\centering\grid[.28]{8}', r'$y=0,1,2,3$; asymptote $x=-1$', [2**k-1 for k in range(4)]==[0,1,3,7] and solve(x+1,x)==[-1])
M(r'A student says the domain of $y=\ln(7-x)$ is $x>7$. What went wrong? Write the correct answer.', r'The whole argument must be positive: $7-x>0$, so $x<7$. (For $x=8$ the argument is $-1$.)', 7-8==-1 and 7-6>0 and solve(7-x,x)==[7])
W(r'After $t$ days, students remember $M=80-20\log(t+1)$ percent of a lesson. Find $M$ when $t=0$ and when $t=9$.', r'80 percent and 60 percent', 80-20*log10(1)==80 and 80-20*log10(10)==60)
W(r'In a tennis event, half of the players go out in each round. With $x$ players there are $y=\log_2 x$ rounds. How many rounds for 64 players? For 128 players?', r'6 rounds; 7 rounds', 2**6==64 and 2**7==128)
X(r'Give the domain of $y=\log_3(x-8)$.', r'$x>8$', solve(x-8,x)==[8])
X(r'Find the $x$-intercept of $y=\ln(x-2)$.', r'$(3,0)$', ln(3-2)==0)
X(r'$(2,49)$ is on $y=7^x$. Which point is on $y=\log_7 x$?', r'$(49,2)$', 7**2==49)

T('10-086',split=3)
R(r'Same base: set the exponents equal. Different bases: get the power alone, take $\ln$ of both sides, and bring the exponent to the front.')
F(r'Solve $3\cdot 2^x=75$. Round to 3 decimals.', [
 (r'2^x=\blk', r'Divide by 3. Get the power alone.'),
 (r'\blk\ln 2=\ln 25', r'Take $\ln$ of both sides. The exponent comes to the front.'),
 (r'x=\dfrac{\ln 25}{\ln\blk}', r'Divide.'),
 (r'x\approx\blk', r'Use the $\ln$ key.')], ['25','$x$','2','4.644'])
P(r'Solve $3^x=243$.', r'$x=5$', 3**5==243)
P(r'Solve $5^x=\dfrac{1}{125}$.', r'$x=-3$', Q(5)**-3==Q(1,125))
P(r'Solve $2^{x-3}=16$.', r'$x=7$', 2**(7-3)==16)
P(r'Solve $25^x=125$.', r'$x=\frac32$', sp.sqrt(25)**3==125)
P(r'Solve $27^x=9^{x+1}$.', r'$x=2$', 27**2==9**3)
P(r'Solve $6^x=80$. Round to 3 decimals.', r'$x\approx 2.446$', rd(ln(80)/ln(6),2.446,3))
P(r'Solve $2e^x=30$. Round to 3 decimals.', r'$x=\ln 15\approx 2.708$', rd(ln(30/2),2.708,3))
P(r'Solve $4^{x-1}+6=20$. Round to 3 decimals.', r'$x\approx 2.904$', rd(1+ln(20-6)/ln(4),2.904,3))
P(r'Solve $2^x=3^{x-1}$. Round to 3 decimals.', r'$x\approx 2.710$', rd(ln(3)/(ln(3)-ln(2)),2.710,3) and near(2**2.7095113,3**1.7095113,1e-4))
P(r'Solve $e^{2x}-7e^x+10=0$.', r'$x=\ln 2$ or $x=\ln 5$', solve(x**2-7*x+10)==[2,5])
M(r'To solve $4\cdot 5^x=100$, a student writes $20^x=100$. What went wrong? Write the correct answer.', r'The 4 has no exponent. Divide by 4 first: $5^x=25$, so $x=2$', 4*5**2==100)
W(r'A town of 9,000 people grows 4\% each year. After how many years does it have 15,000 people? Round to 1 decimal.', r'$9{,}000(1.04)^t=15{,}000$; about 13.0 years', rd(ln(15000/9000)/ln(1.04),13.0,1))
W(r'Bacteria on food double every 20 minutes, so $N=100\cdot 2^{t/20}$. After how many minutes are there 6,400?', r'$2^{t/20}=2^6$; 120 minutes', 100*2**(120//20)==6400)
X(r'Solve $2^x=1{,}024$.', r'$x=10$', 2**10==1024)
X(r'Solve $7^{x-1}=49$.', r'$x=3$', 7**(3-1)==49)
X(r'Solve $e^x=9$. Round to 3 decimals.', r'$x\approx 2.197$', rd(ln(9),2.197,3))

T('10-087',split=3)
R(r'(1) Write one logarithm. \; (2) Change to exponential form. \; (3) Check: every argument must be positive in the original equation.')
F(r'Solve $\log_2 x+\log_2(x+6)=4$.', [
 (r'x(x+6)=2^4=\blk', r'Product rule, then exponential form.'),
 (r'x^2+6x-\blk=0', r'Get 0 on one side.'),
 (r'(x+8)(x-\blk)=0', r'Factor.'),
 (r'x=\blk', r'Check: $\log_2(-8)$ is undefined. Drop $-8$.')], ['16','16','2','2'])
P(r'Solve $\log_3 x=5$.', r'$x=243$', 3**5==243)
P(r'Solve $\log_2(x+7)=5$.', r'$x=25$', 25+7==2**5)
P(r'Solve $\log(4x)=2$.', r'$x=25$', 4*25==10**2)
P(r'Solve $\ln(x+5)=0$.', r'$x=-4$', ln(-4+5)==0)
P(r'Solve $2+3\ln x=11$. Round to 3 decimals.', r'$x=e^3\approx 20.086$', rd(exp((11-2)/3),20.086,3))
P(r'Solve $\log_6(5x)=\log_6(2x+12)$.', r'$x=4$', 5*4==2*4+12>0)
P(r'Solve $\log(x-6)=\log(3x-10)$.', r'no solution ($x=2$ gives $\log(-4)$)', solve(Eq(x-6,3*x-10))==[2] and 2-6==-4)
P(r'Solve $\log_3 x+\log_3(x-6)=3$.', r'$x=9$', solve(x*(x-6)-27)==[-3,9])
P(r'Solve $\log_5(x+8)-\log_5 x=1$.', r'$x=2$', Q(2+8,2)==5)
P(r'Solve $\log_2(x+1)+\log_2(x+3)=3$.', r'$x=1$', solve((x+1)*(x+3)-8)==[-5,1] and -5+1<0)
M(r'For $\log_4 x+\log_4(x-6)=2$, a student finds $(x-8)(x+2)=0$ and writes $x=8$ or $x=-2$. What went wrong? Write the correct answer.', r'The student did not check. $\log_4(-2)$ is undefined, so $-2$ is extraneous. $x=8$', solve(x*(x-6)-16)==[-2,8])
W(r'A rocket gains a speed of $v=3\ln m$ kilometers per second. $m$ is the full mass divided by the empty mass. What $m$ gives a speed of 9 km per second? Round to 1 decimal.', r'$m=e^3\approx 20.1$', rd(exp(9/3),20.1,1))
W(r'After $t$ months, a class scores $S=85-12\ln(t+1)$ on a review test. When is the score 61? Round to 1 decimal.', r'$\ln(t+1)=2$; about 6.4 months', rd(exp((85-61)/12)-1,6.4,1))
X(r'Solve $\log_4 x=3$.', r'$x=64$', 4**3==64)
X(r'Solve $\log_2(3x)=\log_2(x+8)$.', r'$x=4$', 3*4==4+8)
X(r'Solve $\log_5(x-2)=2$.', r'$x=27$', 27-2==5**2)

T('10-088',split=3)
R(r'$n$ times a year: $A=P\left(1+\frac rn\right)^{nt}$. \; Continuously: $A=Pe^{rt}$. \; Half-life: $A=P\left(\frac12\right)^{t/h}$. \; $\text{pH}=-\log[\text{H}^+]$.')
F(r'\$1,500 is invested at 8\% compounded quarterly. Find the value after 5 years.', [
 (r'0.08\div\blk=\blk', r'Rate for each quarter: $\frac rn$'),
 (r'4(5)=\blk', r'Number of quarters: $nt$'),
 (r'A=1{,}500(1.02)^{20}\approx\$\,\blkl', r'Power first, then multiply. Round to the cent.')], ['4','0.02','20',r'\$2,228.92'])
P(r'\$2,000 at 3\% compounded monthly for 4 years. Find the value.', r'\$2,254.66', rd(2000*(1+.03/12)**48,2254.66,2))
P(r'\$5,000 at 6\% compounded continuously for 7 years. Find the value.', r'\$7,609.81', rd(5000*exp(.42),7609.81,2))
P(r'How long does any amount take to double at 7\% compounded continuously? Round to 2 decimals.', r'9.90 years', rd(ln(2)/.07,9.90,2))
P(r'How long does \$4,000 take to reach \$7,000 at 6\% compounded monthly? Round to 2 decimals.', r'9.35 years', rd(ln(7/4)/(12*ln(1.005)),9.35,2))
P(r'\$2,000 grows to \$3,000 in 8 years, compounded continuously. Find the rate to the nearest 0.01\%.', r'5.07\%', rd(100*ln(1.5)/8,5.07,2))
P(r'A 48 g sample has a half-life of 6 days. How much is left after 30 days?', r'1.5 g', 48*Q(1,2)**(30//6)==Q(3,2))
P(r'A wooden bowl has 45\% of its carbon-14 left. The half-life is 5,730 years. Find its age to the nearest year.', r'about 6,601 years', rd(5730*ln(.45)/ln(.5),6601,0))
P(r'An 80 mg sample decays to 25 mg in 9 days. Find the half-life to 2 decimals.', r'5.36 days', rd(9*ln(.5)/ln(25/80),5.36,2))
P(r'Find the pH when $[\text{H}^+]=6.3\times 10^{-3}$ M. Round to 1 decimal. Acidic or basic?', r'2.2; acidic', rd(-log10(6.3e-3),2.2,1))
P(r'A solution has pH 4.7. Find $[\text{H}^+]$.', r'$10^{-4.7}\approx 2.00\times10^{-5}$ M', rd(10**-4.7*1e5,2.00,2))
M(r'\$1,000 is invested at 12\% compounded monthly for 2 years. A student writes $1{,}000(1.01)^2=\$1{,}020.10$. What went wrong? Write the correct answer.', r'The exponent must count months: $12(2)=24$. $1{,}000(1.01)^{24}\approx\$1{,}269.73$', rd(1000*1.01**24,1269.73,2) and rd(1000*1.01**2,1020.10,2))
W(r'Stomach acid has pH 1.5. Tomato juice has pH 4.5. How many times as much $[\text{H}^+]$ does stomach acid have?', r'$10^{-1.5}\div 10^{-4.5}=10^3=1{,}000$ times', near(10**-1.5/10**-4.5,1000,1e-6))
W(r'Hospitals use technetium-99m for scans. Its half-life is about 6 hours. What percent is left after 24 hours?', r'$\left(\frac12\right)^4=6.25\%$', 100*Q(1,2)**(24//6)==Q(25,4))
X(r'\$100 at 10\% compounded yearly. Find the value after 2 years.', r'\$121', 100*Q(11,10)**2==121)
X(r'Find the pH when $[\text{H}^+]=10^{-6}$ M.', r'6', near(-log10(1e-6),6))
X(r'A 40 g sample has a half-life of 3 days. How much is left after 9 days?', r'5 g', 40*Q(1,2)**3==5)
