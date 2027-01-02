from api import *
rt=lambda e: set(solve(e,x))
sq=sp.sqrt
eq=lambda u,v: simplify(u-v)==0

T('02-01',split=3)
R(r'Write every number as a power of the \textbf{same} prime. If $a^m=a^n$, then $m=n$. \; Multiply: add the indices. Divide: subtract. Power of a power: multiply.')
F(r'Solve $8^{x-1}=4^{x+1}$.', [
 (r'2^{3(x-1)}=2^{2(x+1)}', r'$8=2^3$ and $4=2^2$'),
 (r'\blk(x-1)=\blk(x+1)', r'Equal bases mean equal indices.'),
 (r'3x-\blk=2x+\blk', r'Expand both brackets.'),
 (r'x=\blk', r'Check: $8^4=4{,}096$ and $4^6=4{,}096$')], ['3','2','3','2','5'])
P(r'Find the value of $49^{\frac32}$.', r'343', S(49)**Rational(3,2)==343)
P(r'Find the value of $\left(\dfrac{25}{36}\right)^{-\frac12}$.', r'$\dfrac65$', Rational(25,36)**Rational(-1,2)==Rational(6,5))
P(r'Simplify $\dfrac{8^{n+1}\times 2^n}{16^n}$.', r'8', all(Q(8**(k+1)*2**k,16**k)==8 for k in (1,2,5)))
P(r'Solve $3^{2x-1}=27$.', r'$x=2$', 3**(2*2-1)==27)
P(r'Solve $16^x=8$.', r'$x=\dfrac34$', S(16)**Rational(3,4)==8)
P(r'Solve $4^{x+1}=\dfrac18$.', r'$x=-\dfrac52$', S(4)**(Rational(-5,2)+1)==Rational(1,8))
P(r'Solve $2^{x+2}-2^x=24$.', r'$x=3$', [k for k in range(-9,9) if 2**(k+2)-2.0**k==24]==[3])
P(r'Solve $2^{2x}-6\times 2^x+8=0$. Put $y=2^x$.', r'$x=1$ or $x=2$', rt(x**2-6*x+8)=={2,4} and (2**1,2**2)==(2,4))
P(r'(WAEC style) Solve $3^{x+y}=81$ and $2^{x-y}=4$.', r'$x=3$, $y=1$', (3**(3+1),2**(3-1))==(81,4))
P(r'(JAMB style) If $9^x\times 3^{x-1}=243$, find $x$.\wbopts{1}{2}{3}{$\frac53$}', r'B, 2', 9**2*3**(2-1)==243)
M(r'Halima solved $2^x+2^x=16$ like this: \; $4^x=16$, so $x=2$. What went wrong? Write the correct answer.', r'$2^x+2^x$ is $2\times 2^x$, not $4^x$. $2^{x+1}=2^4$, so $x=3$', 2**3+2**3==16)
W(r'A patient has 400 mg of a medicine in the blood. The amount halves every 6 hours. After how many hours is it 25 mg?', r'$\left(\frac12\right)^n=\frac{1}{16}$, $n=4$; 24 hours', 400*Q(1,2)**4==25 and 4*6==24)
W(r'A school video has 50 views on the first day. The number of views becomes 4 times as big every day. After how many days does it have 12,800 views?', r'$4^t=256$; 4 days', 50*4**4==12800)
X(r'Find the value of $27^{\frac43}$.', r'81', S(27)**Rational(4,3)==81)
X(r'Solve $2^{x+3}=64$.', r'$x=3$', 2**(3+3)==64)
X(r'Solve $9^x=\frac13$.', r'$x=-\frac12$', S(9)**Rational(-1,2)==Rational(1,3))

T('02-02',split=3)
R(r'$\log_ax=y$ means $a^y=x$. \; Add logs: multiply the numbers. Subtract logs: divide. \; $\log_ax^n=n\log_ax$. \; Change of base: $\log_ab=\dfrac{\log b}{\log a}$.')
F(r'Solve $\log_2x+\log_2(x+2)=3$.', [
 (r'\log_2x(x+2)=3', r'Make one logarithm.'),
 (r'x^2+2x=2^3=\blk', r'Change to index form.'),
 (r'(x+\blk)(x-\blk)=0', r'Make one side 0. Then factorise.'),
 (r'x=\blk', r'There is no logarithm of a negative number.')], ['8','4','2','2'])
P(r'Find $\log_2128$.', r'7', sp.log(128,2)==7)
P(r'Find $\log_{27}3$.', r'$\dfrac13$', S(27)**Rational(1,3)==3)
P(r'Simplify $\log_612+\log_63$.', r'2', 6**2==12*3)
P(r'Simplify $\log_345-\log_35$.', r'2', 3**2==Q(45,5))
P(r'Simplify $2\log_{10}5+\log_{10}4$.', r'2', 10**2==5**2*4)
P(r'Simplify $\dfrac{\log 125}{\log 25}$.', r'$\dfrac32$', 25**3==125**2)
P(r'Find $\log_320$ to 2 decimal places. ($\log 20=1.3010$, $\log 3=0.4771$)', r'2.73', round(1.3010/0.4771,2)==2.73==round(log(20,3),2))
P(r'Solve $\log_4(x+3)=2$.', r'$x=13$', 13+3==4**2)
P(r'(WAEC style) Solve $\log(x+3)+\log x=1$.', r'$x=2$', [k for k in rt(x*(x+3)-10) if k>0]==[2])
P(r'(JAMB style) If $\log_a2=p$ and $\log_a5=q$, find $\log_a50$.\wbopts{$2pq$}{$pq^2$}{$p+2q$}{$2p+q$}', r'C, $p+2q$', near(log(50,7),log(2,7)+2*log(5,7)))
M(r'Tolu wrote $\log_28+\log_28=\log_216=4$. What went wrong? Write the correct answer.', r'To add logs, multiply the numbers. $\log_264=6$', near(log(8,2)+log(8,2),6) and 2**6==8*8)
W(r'The loudness of a sound is $10\log R$ decibels. $R$ tells how many times stronger it is than the softest sound that we can hear. Find the loudness when $R=10^6$. Find $R$ for 90 decibels.', r'60 decibels; $R=10^9$', near(10*log10(10**6),60) and near(10*log10(10**9),90))
W(r'In 1614 John Napier of Scotland published the first book of logarithms. They turn multiplying into adding. Use $10^{0.4771}\approx 3$ and $10^{0.6990}\approx 5$. Which power of 10 is about 15?', r'$10^{1.1761}$', near(0.4771+0.6990,1.1761) and near(log10(15),1.1761,1e-4))
X(r'Find $\log_3\frac{1}{27}$.', r'$-3$', Q(3)**-3==Q(1,27))
X(r'Simplify $\log_550-\log_52$.', r'2', 5**2==Q(50,2))
X(r'Solve $\log_x36=2$.', r'$x=6$', [k for k in rt(x**2-36) if k>0]==[6])

LG={1.84:.2648,2.46:.3909,3.15:.4983,5.28:.7226,6.07:.7832,7.62:.8820}
assert all(round(log10(k),4)==v for k,v in LG.items())
sf=lambda v,n=4: float(f'{v:.{n-1}e}')
def lg(v):
    e=math.floor(log10(v)); return e+LG[round(v/10.0**e,2)]
def al(l,true,ans): return sf(10**l)==ans==sf(true)
T('02-03',split=3)
R(r'\textbf{Multiply:} add the logs. \textbf{Divide:} subtract. \textbf{Power:} multiply the log. \textbf{Root:} divide the log. Then find the antilog. Use these values on this sheet:\par\smallskip{\centering\small\renewcommand{\arraystretch}{1.15}\begin{tabular}{l|cccccc}$x$&1.84&2.46&3.15&5.28&6.07&7.62\\\hline $\log x$&.2648&.3909&.4983&.7226&.7832&.8820\end{tabular}\par}')
F(r'Use logarithms to work out $52.8\times 3.15$.', [
 (r'1.7226+\blk=\blk', r'Multiply: add the logs.'),
 (r'\text{antilog }0.2209=1.663', r'Look up the mantissa only.'),
 (r'1.663\times 10^2=\blk', r'The characteristic is \blk.')], ['0.4983','2.2209','166.3','2'])
assert al(lg(52.8)+lg(3.15),52.8*3.15,166.3) and sf(10**.2209)==1.663
P(r'Write down $\log 246$ and $\log 0.00315$.', r'2.3909; $\bar3.4983$', near(lg(246),2.3909) and near(lg(.00315),-3+.4983))
P(r'Given $\log 2=0.3010$ and $\log 3=0.4771$, find $\log 24$.', r'1.3801', near(3*.3010+.4771,1.3801) and 2**3*3==24)
P(r'Work out $24.6\times 6.07$.', r'149.3', al(lg(24.6)+lg(6.07),24.6*6.07,149.3))
P(r'Work out $762\div 31.5$.', r'24.19', al(lg(762)-lg(31.5),762/31.5,24.19))
P(r'Work out $\sqrt{52.8}$.', r'7.266', al(lg(52.8)/2,sqrt(52.8),7.266))
P(r'Work out $0.0607\times 18.4$.', r'1.117', al(lg(.0607)+lg(18.4),.0607*18.4,1.117))
P(r'(NECO style) Work out $\sqrt[3]{0.0246}$.', r'0.2908', al(lg(.0246)/3,.0246**(1/3),.2908))
P(r'(WAEC style) Work out $\dfrac{52.8\times 31.5}{24.6}$.', r'67.61', al(lg(52.8)+lg(31.5)-lg(24.6),52.8*31.5/24.6,67.61))
P(r'$\log N=\bar2.7832$. Write down $N$.', r'0.0607', near(lg(.0607),-2+.7832))
P(r'(JAMB style) How many digits has $2^{60}$? \mbox{($\log 2=0.3010$)}\wbopts{18}{19}{20}{60}', r'B, 19', len(str(2**60))==19 and int(60*.3010)+1==19)
M(r'Kunle added $\bar2.7+\bar1.6$ and wrote $\bar3.3$. What went wrong? Write the correct answer.', r'$0.7+0.6=1.3$. The 1 must be carried: $-2-1+1=-2$, so $\bar2.3$', near((-2+.7)+(-1+.6),-2+.3))
W(r'A rectangular plot of land is 24.6 m by 18.4 m. Use logarithms to find its area to 4 significant figures.', r'452.6 m$^2$', al(lg(24.6)+lg(18.4),24.6*18.4,452.6))
W(r'In 1617 Henry Briggs published a table of logarithms to base ten. In base ten, $\log 7=0.8451$. Use this to find $\log 70$ and $\log 4{,}900$.', r'1.8451; 3.6902', near(1+.8451,1.8451) and near(2+2*.8451,3.6902) and 7**2*100==4900)
X(r'Write down the characteristic of $\log 0.0045$.', r'$\bar3$', math.floor(log10(.0045))==-3)
X(r'Given $\log 2=0.3010$, find $\log 8$.', r'0.9030', near(3*.3010,.9030))
X(r'How many digits has $2^{20}$? ($\log 2=0.3010$)', r'7', len(str(2**20))==7 and int(20*.3010)+1==7)

T('02-04',split=3)
R(r'$\sqrt{ab}=\sqrt a\times\sqrt b$. Take out the largest perfect square. Add only like surds. To rationalise, multiply top and bottom by $\sqrt b$, or by the conjugate of the bottom.')
F(r'Rationalise the denominator of $\dfrac{4}{\sqrt5-1}$.', [
 (r'\rule[-14pt]{0pt}{36pt}\dfrac{4(\sqrt5+\blk)}{(\sqrt5-1)(\sqrt5+1)}', r'Multiply top and bottom by the conjugate.'),
 (r'\rule[-17pt]{0pt}{38pt}=\dfrac{4(\sqrt5+1)}{5-\blk}', r'$(\sqrt5)^2-1^2$'),
 (r'=\sqrt5+\blk', r'Cancel the 4.')], ['1','1','1'])
assert eq(4/(sq(5)-1),sq(5)+1)
P(r'Which of these is irrational? \; $\sqrt{36}$, \; $\sqrt{15}$, \; $\sqrt[3]{8}$, \; $0.666\ldots$', r'$\sqrt{15}$', sq(15).is_rational is False and sq(36)==6 and S(8)**Rational(1,3)==2)
P(r'Simplify $\sqrt{72}$.', r'$6\sqrt2$', eq(sq(72),6*sq(2)))
P(r'Simplify $3\sqrt{50}$.', r'$15\sqrt2$', eq(3*sq(50),15*sq(2)))
P(r'Simplify $\sqrt{27}+\sqrt{75}$.', r'$8\sqrt3$', eq(sq(27)+sq(75),8*sq(3)))
P(r'Simplify $\sqrt{125}-\sqrt{45}+\sqrt{20}$.', r'$4\sqrt5$', eq(sq(125)-sq(45)+sq(20),4*sq(5)))
P(r'Simplify $\sqrt6\times\sqrt{21}$.', r'$3\sqrt{14}$', eq(sq(6)*sq(21),3*sq(14)))
P(r'Expand $(3+\sqrt5)(2-\sqrt5)$.', r'$1-\sqrt5$', eq(expand((3+sq(5))*(2-sq(5))),1-sq(5)))
P(r'Rationalise the denominator of $\dfrac{18}{\sqrt3}$.', r'$6\sqrt3$', eq(18/sq(3),6*sq(3)))
P(r'(WAEC style) Write $\dfrac{2+\sqrt3}{2-\sqrt3}$ in the form $a+b\sqrt3$.', r'$7+4\sqrt3$', eq((2+sq(3))/(2-sq(3)),7+4*sq(3)))
P(r'(JAMB style) Simplify $\dfrac{\sqrt{98}-\sqrt{32}}{\sqrt2}$.\wbopts{$\sqrt{33}$}{3}{$3\sqrt2$}{11}', r'B, 3', eq((sq(98)-sq(32))/sq(2),3))
M(r'Yusuf wrote $\sqrt5+\sqrt5=\sqrt{10}$. What went wrong? Write the correct answer.', r'Add like surds as you add $x+x$. The number under the root stays: $2\sqrt5$', eq(sq(5)+sq(5),2*sq(5)) and sq(20)!=sq(10))
W(r'A square farm plot has an area of 200 m$^2$. Find its side in surd form. Then find the exact length of a straight path from corner to corner.', r'side $10\sqrt2$ m; path 20 m', eq((10*sq(2))**2,200) and eq(sq(2*200),20))
W(r'A roof frame is an equilateral triangle with sides of 6 m. Find its height in surd form.', r'$3\sqrt3$ m', eq(sq(6**2-3**2),3*sq(3)))
X(r'Simplify $\sqrt{48}$.', r'$4\sqrt3$', eq(sq(48),4*sq(3)))
X(r'Rationalise the denominator of $\frac{10}{\sqrt5}$.', r'$2\sqrt5$', eq(10/sq(5),2*sq(5)))
X(r'Expand $(\sqrt6+1)(\sqrt6-1)$.', r'5', eq(expand((sq(6)+1)*(sq(6)-1)),5))
