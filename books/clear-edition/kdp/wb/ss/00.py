from api import *
import datetime
rt=lambda e: set(solve(e,x))
same=lambda u,v: expand(u-v)==0
rad=lambda d: d*pi/180
def primes(n): return [k for k in range(2,n+1) if all(k%j for j in range(2,k))]

T('00-00',split=3)
R(r'The place of a digit gives its value. Dividing undoes multiplying: \; quotient $\times$ divisor $+$ remainder $=$ dividend. The remainder is smaller than the divisor.')
F(r'Find $75\div 6$. Then check.', [
 (r'6\times\blk=72', r'The greatest multiple of 6 that is not more than 75'),
 (r'75-72=\blk', r'This is the remainder.'),
 (r'75\div 6=\blk\text{ remainder }\blk', r'Write both parts.'),
 (r'12\times\blk+3=75', r'Check: quotient $\times$ divisor $+$ remainder')], ['12','3','12','3','6'])
P(r'Write $<$ or $>$: \; $3{,}086\;\blank\;3{,}860$', r'$<$', 3086<3860)
P(r'Count in 50s. Write the next three numbers: \; 650, 700, 750, \ldots', r'800, 850, 900', [750+50*k for k in (1,2,3)]==[800,850,900])
P(r'Which numbers are odd? \; 46, 73, 90, 118, 125, 507', r'73, 125, 507', [k for k in (46,73,90,118,125,507) if k%2]==[73,125,507])
P(r'Fill the box: \; $23=9+\square$', r'14', 23-9==14)
P(r'Fill the box: \; $7\times\square=56$', r'8', 56/7==8)
P(r'Find $67\div 8$ and its remainder.', r'8 remainder 3', divmod(67,8)==(8,3))
P(r'Find $\frac25$ of 45.', r'18', Q(2,5)*45==18)
P(r'How many days is it from May 6 to June 3?', r'28 days', (datetime.date(2025,6,3)-datetime.date(2025,5,6)).days==28)
P(r'Ada buys a ruler for \naira 350 and a pen for \naira 180. Ada pays with a \naira 1,000 note. How much change does Ada get?', r'\naira 470', 1000-350-180==470)
P(r'(JAMB style) A number divided by 9 gives 7 remainder 5. Find the number.\wbopts{58}{63}{68}{75}', r'C, 68', divmod(68,9)==(7,5))
M(r'Bola wrote $50\div 7=6$ remainder 8. What went wrong? Write the correct answer.', r'The remainder 8 is bigger than the divisor 7, so one more 7 fits. $50\div 7=7$ remainder 1', divmod(50,7)==(7,1))
W(r'A class of 53 students goes to a museum by taxi. Each taxi takes 4 students. How many taxis are needed?', r'14 taxis ($53\div 4=13$ remainder 1)', math.ceil(53/4)==14)
W(r'A patient takes a tablet every 6 hours. The first one is at 8:00 a.m. At what time is the third tablet?', r'8:00 p.m.', 8+2*6==12+8)
X(r'Find $83\div 9$ and its remainder.', r'9 remainder 2', divmod(83,9)==(9,2))
X(r'Find $\frac34$ of 36.', r'27', Q(3,4)*36==27)
X(r'Which is greater: 4,091 or 4,901?', r'4,901', max(4091,4901)==4901)

T('00-01',split=3)
R(r'\textbf{HCF:} multiply the primes that are shared. \textbf{LCM:} multiply the highest power of each prime. Order: brackets, exponents, $\times$ and $\div$, then $+$ and $-$.')
F(r'Find the LCM of 18 and 24.', [
 (r'18=2\times 3\times\blk', r'Factor 18 into primes.'),
 (r'24=2\times 2\times 2\times\blk', r'Factor 24 into primes.'),
 (r'\text{LCM}=2^3\times 3^2', r'The highest power of each prime'),
 (r'=8\times\blk=\blk', r'Multiply.')], ['3','3','9','72'])
P(r'Work out $6{,}204-2{,}867$.', r'3,337', 6204-2867==3337)
P(r'Work out $347\times 26$.', r'9,022', 347*26==9022)
P(r'Write 84 as a product of prime numbers.', r'$2^2\times 3\times 7$', sp.factorint(84)=={2:2,3:1,7:1})
P(r'Find the HCF of 56 and 84.', r'28', gcd(56,84)==28)
P(r'Evaluate $40-3(2+5)+2^3$.', r'27', 40-3*(2+5)+2**3==27)
P(r'Solve $17+n=52$.', r'$n=35$', solve(17+n_-52)==[35])
P(r'Find the mean and the median of 6, 15, 9, 20, 10.', r'mean 12, median 10', statistics.mean([6,15,9,20,10])==12 and statistics.median([6,15,9,20,10])==10)
P(r'Write MCMLX as a number.', r'1,960', 1000+900+50+10==1960)
P(r'Work out $\sqrt{196}+\sqrt[3]{64}$.', r'18', math.isqrt(196)+4==18 and 14**2==196 and 4**3==64)
P(r'(JAMB style) Which number divides 4,725 exactly?\wbopts{9}{4}{6}{10}', r'A, 9', [k for k in (9,4,6,10) if 4725%k==0]==[9])
M(r'Chidi worked out $20-4\times 3$ like this: \; $16\times 3=48$. What went wrong? Write the correct answer.', r'Multiply before you subtract. $20-12=8$', 20-4*3==8)
W(r'Two buses leave a park together at 7:00. One leaves every 12 minutes. The other leaves every 15 minutes. When do they next leave together?', r'8:00 (LCM 60 minutes)', math.lcm(12,15)==60)
W(r'48 tins of milk and 60 packs of sugar go into the greatest possible number of identical food boxes. How many boxes are there? What is in each?', r'12 boxes; 4 tins and 5 packs', gcd(48,60)==12 and (48//12,60//12)==(4,5))
X(r'Find the LCM of 12 and 20.', r'60', math.lcm(12,20)==60)
X(r'Evaluate $6+4\times(9-5)$.', r'22', 6+4*(9-5)==22)
X(r'Round 48,372 to the nearest thousand.', r'48,000', round(48372,-3)==48000)

T('00-02',split=3)
R(r'\textbf{Add:} same signs, add and keep the sign; different signs, subtract and use the sign of the greater absolute value. \textbf{Multiply or divide:} same signs give $+$, different signs give $-$.')
F(r'Evaluate $-4-(-9)+3(-2)^2$.', [
 (r'(-2)^2=\blk', r'The exponent first'),
 (r'3\times 4=\blk', r'Then multiply.'),
 (r'-4-(-9)=-4+\blk=\blk', r'Change $-$ to $+$ and use the opposite.'),
 (r'5+12=\blk', r'Add.')], ['4','12','9','5','17'])
P(r'Write $<$ or $>$: \; $-15\;\blank\;{-}9$', r'$<$', -15<-9)
P(r'Add $-18+11$.', r'$-7$', -18+11==-7)
P(r'Add $-26+(-17)$.', r'$-43$', -26+(-17)==-43)
P(r'Subtract $14-(-25)$.', r'39', 14-(-25)==39)
P(r'Subtract $-31-(-12)$.', r'$-19$', -31+12==-19)
P(r'Multiply $(-9)(-7)$.', r'63', (-9)*(-7)==63)
P(r'Divide $-84\div 12$.', r'$-7$', Q(-84,12)==-7)
P(r'Evaluate $-5^2+2(-3)^3$.', r'$-79$', -(5**2)+2*(-3)**3==-79)
P(r'Solve $-4x+5=33$.', r'$x=-7$', solve(-4*x+5-33)==[-7])
P(r'(JAMB style) Evaluate $\lvert 4-11\rvert-\lvert -6\rvert$.\wbopts{13}{1}{$-13$}{$-1$}', r'B, 1', abs(4-11)-abs(-6)==1)
M(r'Ngozi wrote $-7-(-3)=-10$. What went wrong? Write the correct answer.', r'Subtracting $-3$ is adding 3. $-7+3=-4$', -7-(-3)==-4)
W(r'A freezer in a laboratory is at $-18\,^\circ$C. The temperature rises by 5 degrees. Then it falls by 9 degrees. What is it now?', r'$-22\,^\circ$C', -18+5-9==-22)
W(r'A diver is 12 m below the surface. The diver goes down 7 m more, then up 10 m. Use integers to find the new position.', r'$-12-7+10=-9$; 9 m below the surface', -12-7+10==-9)
X(r'Find $-15+8$.', r'$-7$', -15+8==-7)
X(r'Find $(-6)(-8)$.', r'48', (-6)*(-8)==48)
X(r'Solve $3x-4=-19$.', r'$x=-5$', solve(3*x-4+19)==[-5])

T('00-03',split=3)
R(r'To solve: remove brackets, combine like terms, move the variable to one side, then undo in reverse order (SADMEP). Multiply or divide an inequality by a negative number: turn the sign around.')
F(r'Solve $4-3(x-2)=2x-5$.', [
 (r'4-3x+\blk=2x-5', r'Distribute $-3$. \; $(-3)(-2)$ is positive.'),
 (r'\blk-3x=2x-5', r'Combine $4+6$.'),
 (r'15=\blk x', r'Add $3x$ and add 5 to both sides.'),
 (r'x=\blk', r'Divide.')], ['6','10','5','3'])
P(r'Write as an expression: 6 less than twice $n$.', r'$2n-6$', all((2*n_-6).subs(n_,k)==k*2-6 for k in (3,10)))
P(r'Evaluate $3a^2-b$ when $a=4$ and $b=10$.', r'38', 3*4**2-10==38)
P(r'Simplify $9x-4+2x+11$.', r'$11x+7$', same(9*x-4+2*x+11,11*x+7))
P(r'Simplify $4(2m+3)-5(m-1)$.', r'$3m+17$', same(4*(2*x+3)-5*(x-1),3*x+17))
P(r'Solve $7x-9=3x+19$.', r'$x=7$', solve(7*x-9-3*x-19)==[7])
P(r'Solve $\dfrac{x+1}{4}=\dfrac{x-2}{3}$.', r'$x=11$', Q(11+1,4)==Q(11-2,3))
P(r'Solve $5-2x>11$.', r'$x<-3$', all((5-2*Q(k,4)>11)==(Q(k,4)<-3) for k in range(-40,40)))
P(r'Make $h$ the subject of $A=\frac12bh$.', r'$h=\dfrac{2A}{b}$', simplify(b_*(2*a_/b_)/2-a_)==0)
P(r'Find the $n$th term of 7, 10, 13, 16, \ldots\ Then find the 20th term.', r'$3n+4$; 64', [3*k+4 for k in (1,2,3,4)]==[7,10,13,16] and 3*20+4==64)
P(r'(WAEC style) Three consecutive even numbers add up to 78. Find them.', r'24, 26, 28', solve(x+(x+2)+(x+4)-78)==[24])
M(r'Emeka solved $-2x<8$ like this: \; divide by $-2$, so $x<-4$. What went wrong? Write the correct answer.', r'Dividing by a negative number turns the sign around. $x>-4$', all((-2*Q(k,4)<8)==(Q(k,4)>-4) for k in range(-40,40)))
W(r'A phone plan costs \naira 1,500 a month and \naira 250 for each gigabyte of data. Kemi paid \naira 4,000 this month. How many gigabytes did Kemi use?', r'$1{,}500+250g=4{,}000$; 10 gigabytes', solve(1500+250*x-4000)==[10])
W(r'(JAMB style) The ages of a mother and son add up to 52 years. The mother is 3 times as old as the son. How old is the son?\wbopts{12}{13}{17}{39}', r'B, 13', solve(x+3*x-52)==[13])
X(r'Solve $6x+5=2x+29$.', r'$x=6$', solve(6*x+5-2*x-29)==[6])
X(r'Simplify $3(y-4)+2y$.', r'$5y-12$', same(3*(y-4)+2*y,5*y-12))
X(r'Make $t$ the subject of $v=u+at$.', r'$t=\dfrac{v-u}{a}$', simplify(b_+a_*((c_-b_)/a_)-c_)==0)

T('00-04',split=3)
R(r'\textbf{Multiply:} cancel, then multiply across. \textbf{Divide:} keep, change, flip. \textbf{Add or subtract:} use the LCD. Change mixed numbers to improper fractions before you multiply or divide.')
F(r'Divide $3\dfrac34\div 2\dfrac12$.', [
 (r'\rule[-17pt]{0pt}{41pt}\dfrac{\blk}{4}\div\dfrac{\blk}{2}', r'Change to improper fractions.'),
 (r'\rule[-17pt]{0pt}{41pt}=\dfrac{15}{4}\times\dfrac{2}{\blk}', r'Keep, change, flip.'),
 (r'\rule[-17pt]{0pt}{41pt}=\dfrac{30}{\blk}=\dfrac32', r'Multiply across. Then simplify.'),
 (r'\rule[-17pt]{0pt}{41pt}=1\dfrac{1}{\blk}', r'Write it as a mixed number.')], ['15','5','5','20','2'])
P(r'Write $\dfrac{45}{60}$ in lowest terms.', r'$\dfrac34$', Q(45,60)==Q(3,4))
P(r'Multiply $\dfrac{7}{10}\times\dfrac{15}{28}$.', r'$\dfrac38$', Q(7,10)*Q(15,28)==Q(3,8))
P(r'Divide $\dfrac{5}{12}\div\dfrac{15}{16}$.', r'$\dfrac49$', Q(5,12)/Q(15,16)==Q(4,9))
P(r'Add $\dfrac56+\dfrac38$.', r'$1\dfrac{5}{24}$', Q(5,6)+Q(3,8)==1+Q(5,24))
P(r'Subtract $4\dfrac16-1\dfrac34$.', r'$2\dfrac{5}{12}$', 4+Q(1,6)-1-Q(3,4)==2+Q(5,12))
P(r'Multiply $1\dfrac35\times 3\dfrac34$.', r'6', (1+Q(3,5))*(3+Q(3,4))==6)
P(r'Evaluate $\dfrac34-\dfrac12\times\dfrac56$.', r'$\dfrac13$', Q(3,4)-Q(1,2)*Q(5,6)==Q(1,3))
P(r'Solve $\dfrac34x-5=7$.', r'$x=16$', Q(3,4)*16-5==7)
P(r'Simplify $\dfrac{\frac12+\frac13}{1\frac14}$.', r'$\dfrac23$', (Q(1,2)+Q(1,3))/Q(5,4)==Q(2,3))
P(r'(JAMB style) Which fraction is the greatest?\wbopts{$\dfrac58$}{$\dfrac23$}{$\dfrac35$}{$\dfrac{7}{12}$}', r'B, $\dfrac23$', max(Q(5,8),Q(2,3),Q(3,5),Q(7,12))==Q(2,3))
M(r'Seun wrote $\dfrac23+\dfrac14=\dfrac37$. What went wrong? Write the correct answer.', r'You cannot add the tops and the bottoms. Use the LCD, 12: $\frac{8}{12}+\frac{3}{12}=\frac{11}{12}$', Q(2,3)+Q(1,4)==Q(11,12))
W(r'(WAEC style) A farmer harvests 240 yams. $\frac38$ of them are sold. $\frac25$ of the remainder are kept for planting. How many yams are left?', r'90 yams', 240*(1-Q(3,8))*(1-Q(2,5))==90)
W(r'The ancient Egyptians wrote most fractions as a sum of fractions with 1 on top. They wrote one fraction as $\frac13+\frac1{15}$. Which fraction is it?', r'$\dfrac25$', Q(1,3)+Q(1,15)==Q(2,5))
X(r'Multiply $\frac35\times 2\frac12$.', r'$1\frac12$', Q(3,5)*Q(5,2)==Q(3,2))
X(r'Add $\frac34+\frac56$.', r'$1\frac{7}{12}$', Q(3,4)+Q(5,6)==1+Q(7,12))
X(r'Solve $\frac23x=18$.', r'$x=27$', Q(2,3)*27==18)

T('00-05',split=3)
R(r'\textbf{Add or subtract:} line up the points. \textbf{Multiply:} count the decimal places in both numbers. \textbf{Divide:} make the divisor a whole number first. \; Right triangle: $a^2+b^2=c^2$.')
F(r'The legs of a right triangle are 1.5 m and 2 m. Find the hypotenuse.', [
 (r'c^2=1.5^2+2^2', r'The hypotenuse is $c$.'),
 (r'c^2=\blk+\blk', r'Square each leg.'),
 (r'c^2=\blk', r'Add.'),
 (r'c=\blk\text{ m}', r'Find the square root.')], ['2.25','4','6.25','2.5'])
P(r'Write 0.35 as a fraction in lowest terms.', r'$\dfrac{7}{20}$', Q('0.35')==Q(7,20))
P(r'Subtract $7.2-3.85$.', r'3.35', Q('7.2')-Q('3.85')==Q('3.35'))
P(r'Multiply $0.24\times 1.5$.', r'0.36', Q('0.24')*Q('1.5')==Q('0.36'))
P(r'Divide $4.32\div 0.18$.', r'24', Q('4.32')/Q('0.18')==24)
P(r'Write $\dfrac58$ as a decimal.', r'0.625', Q(5,8)==Q('0.625'))
P(r'Solve $0.6x-1.5=2.1$.', r'$x=6$', Q('0.6')*6-Q('1.5')==Q('2.1'))
P(r'Round 0.05276 to 2 significant figures.', r'0.053', round(0.05276,3)==0.053)
P(r'The hypotenuse of a right triangle is 26 cm. One leg is 10 cm. Find the other leg.', r'24 cm', 26**2-10**2==24**2)
P(r'Which of these is irrational? \; $\sqrt{64}$, \; $\sqrt{48}$, \; $0.131313\ldots$', r'$\sqrt{48}$', sp.sqrt(48).is_rational is False and sp.sqrt(64)==8)
P(r'(JAMB style) Evaluate $\dfrac{0.036\times 0.5}{0.09}$.\wbopts{0.02}{2}{0.2}{20}', r'C, 0.2', Q('0.036')*Q('0.5')/Q('0.09')==Q('0.2'))
M(r'Tunde wrote $0.3\times 0.2=0.6$. What went wrong? Write the correct answer.', r'There are 2 decimal places in all: 1 in each number. $0.3\times 0.2=0.06$', Q('0.3')*Q('0.2')==Q('0.06'))
W(r'An electrician cuts 7.5 m of wire into pieces of 0.25 m. How many pieces are there?', r'30 pieces', Q('7.5')/Q('0.25')==30)
W(r'A ladder 6.5 m long leans on a wall. Its foot is 2.5 m from the wall. How high up the wall does it reach?', r'6 m', Q('6.5')**2-Q('2.5')**2==36)
X(r'Divide $0.75\div 0.05$.', r'15', Q('0.75')/Q('0.05')==15)
X(r'Round 3.0482 to 3 significant figures.', r'3.05', round(3.0482,2)==3.05)
X(r'A right triangle has legs 8 cm and 15 cm. Find the hypotenuse.', r'17 cm', 8**2+15**2==17**2)

T('00-06',split=3)
R(r'\textbf{Direct:} $y=kx$. \textbf{Inverse:} $y=\dfrac kx$. Find $k$ first. Then use it. \; \textbf{To share in a ratio:} add the parts, find one part, multiply.')
F(r'$y$ varies inversely as $x$. $y=8$ when $x=3$. Find $y$ when $x=4$.', [
 (r'y=\dfrac kx', r'Write the rule.'),
 (r'k=8\times\blk=\blk', r'Multiply the pair that you know.'),
 (r'\rule[-17pt]{0pt}{41pt}y=\dfrac{\blk}{4}', r'Use the rule with your $k$.'),
 (r'y=\blk', r'Divide.')], ['3','24','24','6'])
P(r'Share \naira 5,400 in the ratio $2:3:4$.', r'\naira 1,200, \naira 1,800, \naira 2,400', [Q(5400,9)*k for k in (2,3,4)]==[1200,1800,2400])
P(r'Solve $\dfrac{6}{x}=\dfrac{15}{35}$.', r'$x=14$', Q(6,14)==Q(15,35))
P(r'Change 72 km/h to metres per second.', r'20 m/s', Q(72*1000,3600)==20)
P(r'4 equal pipes fill a tank in 15 hours. How long do 6 of these pipes take?', r'10 hours', Q(4*15,6)==10)
P(r'A car goes 150 km in 1 hour 40 minutes. Find its speed in km/h.', r'90 km/h', 150/(1+Q(40,60))==90)
P(r'A map has a scale of $1:25{,}000$. Two schools are 8 cm apart on it. How far apart are they in km?', r'2 km', Q(8*25000,100000)==2)
P(r'Change \naira 88,000 to dollars. Use 1 dollar $=$ \naira 1,600.', r'\$55', Q(88000,1600)==55)
P(r'$y$ varies directly as the square of $x$. $y=45$ when $x=3$. Find $y$ when $x=5$.', r'125', Q(45,9)*25==125)
P(r'(WAEC style) $P$ varies jointly as $Q$ and $R$. $P=36$ when $Q=3$ and $R=4$. Find $P$ when $Q=5$ and $R=6$.', r'90', Q(36,12)*30==90)
P(r'(JAMB style) A cost is partly constant and partly varies as the number of guests. It is \naira 900 for 10 guests and \naira 1,500 for 25 guests. Find the cost for 40 guests.\wbopts{\naira 1,600}{\naira 2,100}{\naira 2,400}{\naira 3,600}', r'B, \naira 2,100', 900+Q(1500-900,25-10)*30==2100)
M(r'6 workers build a wall in 10 days. Sade says that 12 workers take 20 days. What went wrong? Write the correct answer.', r'More workers take less time: it is inverse, not direct. $6\times 10\div 12=5$ days', Q(6*10,12)==5)
W(r'A medicine is given at 15 mg for each kilogram of body mass. The syrup has 120 mg in every 5 mL. A child has a mass of 16 kg. How many mg does the child need? How many mL is that?', r'240 mg; 10 mL', 15*16==240 and Q(240,120)*5==10)
W(r'Concrete is mixed with cement, sand and gravel in the ratio $1:2:4$. A builder makes 35 head pans of mix. How many head pans of sand are used?', r'10 head pans', Q(35,7)*2==10)
X(r'Share 96 in the ratio $5:3$.', r'60 and 36', (Q(96,8)*5,Q(96,8)*3)==(60,36))
X(r'$y=\frac kx$ and $y=10$ when $x=6$. Find $y$ when $x=4$.', r'15', Q(10*6,4)==15)
X(r'Change 54 km/h to metres per second.', r'15 m/s', Q(54000,3600)==15)

T('00-07',split=3)
R(r'$\text{Part}=\text{percent}\times\text{whole}$. \; $\text{Percent change}=\dfrac{\text{change}}{\text{original}}\times 100\%$. \; Simple interest: $I=Prt$. \; Compound: $A=P(1+r)^t$.')
F(r'A price falls from \naira 800 to \naira 680. Find the percent decrease.', [
 (r'800-680=\blk', r'Find the change.'),
 (r'\rule[-17pt]{0pt}{41pt}\dfrac{120}{\blk}=\blk', r'Divide by the \textbf{original} price.'),
 (r'0.15\times 100\%=\blk\%', r'Write it as a percent.')], ['120','800','0.15','15'])
P(r'Write 0.085 as a percent.', r'8.5\%', Q('0.085')*100==Q('8.5'))
P(r'What is 35\% of 240?', r'84', Q(35,100)*240==84)
P(r'18 is what percent of 72?', r'25\%', Q(18,72)*100==25)
P(r'A shirt costs \naira 6,500. It is 20\% off. Find the sale price.', r'\naira 5,200', Q(80,100)*6500==5200)
P(r'A trader buys a bag for \naira 4,000 and sells it for \naira 4,600. Find the percent profit.', r'15\%', Q(600,4000)*100==15)
P(r'Find the simple interest on \naira 50,000 for 3 years at 6\% a year.', r'\naira 9,000', 50000*Q(6,100)*3==9000)
P(r'\naira 200,000 is saved at 10\% compounded annually. Find the amount after 2 years.', r'\naira 242,000', 200000*Q(11,10)**2==242000)
P(r'A machine costs \naira 500,000. It loses 20\% of its value each year. Find its value after 2 years.', r'\naira 320,000', 500000*Q(8,10)**2==320000)
P(r'An electricity reading goes from 6,250 to 6,410. One unit costs \naira 70. The fixed charge is \naira 800. Find the bill.', r'\naira 12,000', (6410-6250)*70+800==12000)
P(r'(JAMB style) A radio is sold for \naira 8,400 at a profit of 20\%. Find the cost price.\wbopts{\naira 6,720}{\naira 7,000}{\naira 8,200}{\naira 10,080}', r'B, \naira 7,000', 8400/Q(12,10)==7000)
M(r'A price of \naira 1,000 goes up by 10\%. Then it goes down by 10\%. Kemi says it is \naira 1,000 again. What went wrong? Write the correct price.', r'The second 10\% is taken from \naira 1,100, not \naira 1,000. $1{,}100-110=\naira 990$', 1000*Q(11,10)*Q(9,10)==990)
W(r'A water pump costs \naira 24,000 before VAT. Use a VAT rate of 7.5\%. Find the VAT and the total.', r'VAT \naira 1,800; total \naira 25,800', 24000*Q(75,1000)==1800 and 24000+1800==25800)
W(r'(WAEC style) A laptop costs \naira 180,000 in cash. On credit it costs a deposit of \naira 30,000 and 10 installments of \naira 17,500. How much more does credit cost?', r'\naira 25,000 more', 30000+10*17500-180000==25000)
X(r'Find 12.5\% of 640.', r'80', Q(125,1000)*640==80)
X(r'Increase 300 by 45\%.', r'435', Q(145,100)*300==435)
X(r'Find the simple interest on \naira 8,000 for 2 years at 5\%.', r'\naira 800', 8000*Q(5,100)*2==800)

T('00-08',split=2)
R(r'In $(x,y)$, go right or left first, then up or down. To draw a line, plot three points. On a travel graph, $\text{speed}=\dfrac{\text{distance}}{\text{time}}$, and a flat part means that the bus stopped.')
F(r'Where does the line $y=4x-8$ cross each axis?', [
 (r'\blk=4x-8', r'On the $x$-axis, $y$ is 0.'),
 (r'x=\blk', r'So it crosses the $x$-axis at $(2,0)$.'),
 (r'y=4(\blk)-8=\blk', r'On the $y$-axis, $x$ is 0. It crosses at $(0,-8)$.')], ['0','2','0','$-8$'])
P(r'Plot $A(-3,2)$, $B(2,2)$ and $C(2,-4)$. Join them. Find the area of the triangle.\par\centering\grid[.44]{5}', r'15 square units', Q(1,2)*(2+3)*(2+4)==15)
P(r'Find $y=2x-1$ for $x=-1$, 0, 1, 2. Then draw the line.\par\centering\grid[.44]{5}', r'$y=-3$, $-1$, 1, 3', [2*k-1 for k in (-1,0,1,2)]==[-3,-1,1,3])
P(r'Start at $(-2,5)$. Move 4 right and 7 down. Where are you?', r'$(2,-2)$', (-2+4,5-7)==(2,-2))
P(r'Which of $(2,4)$, $(-1,-5)$ and $(4,9)$ are on the line $y=3x-2$?', r'$(2,4)$ and $(-1,-5)$', [p for p in ((2,4),(-1,-5),(4,9)) if p[1]==3*p[0]-2]==[(2,4),(-1,-5)])
P(r'Where does $y=5x+15$ cross the $x$-axis?', r'$(-3,0)$', solve(5*x+15)==[-3])
P(r'Use $F=1.8C+32$. Change $25\,^\circ$C to degrees Fahrenheit.', r'$77\,^\circ$F', Q('1.8')*25+32==77)
P(r'The graph shows a trip by bus. Find the speed on the way out. How long does the bus stop?\par\centering\begin{tikzpicture}[x=1cm,y=.045cm,font=\scriptsize]\draw[black!30,thin] (0,0) grid[xstep=.5,ystep=10] (5,70);\draw[->,>=Stealth] (0,0)--(5.3,0) node[right]{hours};\draw[->,>=Stealth] (0,0)--(0,76) node[above]{km};\foreach\i in{1,2,3,4,5}\node[below] at(\i,0){\i};\foreach\i in{20,40,60}\node[left] at(0,\i){\i};\draw[very thick] (0,0)--(2,60)--(3,60)--(4.5,0);\end{tikzpicture}', r'30 km/h; 1 hour', Q(60,2)==30 and 3-2==1)
P(r'Use the graph in Problem 7. Find the speed on the way back.', r'40 km/h', 60/(Q(9,2)-3)==40)
P(r'Is $(3,-1)$ in the region $x+2y\ge 4$? Show how you know.', r'No: $3-2=1$, and 1 is less than 4', not (3+2*(-1)>=4))
P(r'(JAMB style) The line $y=2x+k$ passes through $(3,1)$. Find $k$.\wbopts{$-5$}{$-2$}{5}{7}', r'A, $-5$', 1-2*3==-5)
M(r'To plot $(-4,3)$, Zainab goes 3 left and 4 up. What went wrong? Say where to go.', r'$x$ comes first: go 4 left, then 3 up. Zainab plotted $(-3,4)$', 'hand: order of coordinates')
W(r'A tank holds 900 litres of water. It empties at 60 litres a minute. At which two points does the graph of litres against minutes meet the axes?', r'$(0,900)$ and $(15,0)$', Q(900,60)==15)
X(r'Where does $y=2x+6$ cross the $x$-axis?', r'$(-3,0)$', solve(2*x+6)==[-3])
X(r'$y=5-3x$. Find $y$ when $x=-2$.', r'11', 5-3*(-2)==11)
X(r'A bus goes 150 km in 2.5 hours. Find its speed.', r'60 km/h', 150/Q('2.5')==60)

T('00-09',split=3)
R(r'Same base: multiply, add the exponents; divide, subtract them. \; $a^0=1$, \; $a^{-n}=\dfrac1{a^n}$, \; $a^{\frac mn}=\left(\sqrt[n]{a}\right)^m$. \; $\log_aN=x$ means $a^x=N$.')
F(r'Find $81^{\frac34}$.', [
 (r'81^{\frac34}=\left(\sqrt[4]{81}\right)^3', r'The bottom, \blk, is the root. The top, 3, is the power.'),
 (r'\sqrt[4]{81}=\blk', r'$3\times 3\times 3\times 3=81$'),
 (r'3^3=\blk', r'Root first, then power')], ['4','3','27'])
P(r'Simplify $15a^5b^3\div 5a^2b$.', r'$3a^3b^2$', simplify(15*a_**5*b_**3/(5*a_**2*b_)-3*a_**3*b_**2)==0)
P(r'Find $5^{-2}\times 5^0$.', r'$\dfrac{1}{25}$', Q(5)**-2==Q(1,25))
P(r'Find $125^{\frac23}$.', r'25', S(125)**Rational(2,3)==25)
P(r'Write 0.00062 in standard form.', r'$6.2\times 10^{-4}$', Q('6.2')/10**4==Q('0.00062'))
P(r'Work out $(4\times 10^6)\times(3.5\times 10^{-2})$. Give standard form.', r'$1.4\times 10^5$', 4*10**6*Q('3.5')/100==140000)
P(r'Change 45 to base two.', r'$101101\inb{two}$', int('101101',2)==45)
P(r'Work out $1011\inb{two}+110\inb{two}$.', r'$10001\inb{two}$', int('1011',2)+int('110',2)==int('10001',2))
P(r'Find $\log_327+\log_216$.', r'7', sp.log(27,3)+sp.log(16,2)==7)
P(r'Solve $5^{x-1}=125$.', r'$x=4$', 5**(4-1)==125)
P(r'(JAMB style) $\log 2=0.3010$ and $\log 3=0.4771$. Find $\log 6$.\wbopts{0.1436}{0.1761}{0.7781}{1.4771}', r'C, 0.7781', near(0.3010+0.4771,0.7781))
M(r'Uche wrote $2^3\times 2^4=4^7$. What went wrong? Write the correct answer as one number.', r'Keep the base. Only add the exponents. $2^7=128$', 2**3*2**4==128)
W(r'Light goes $3\times 10^5$ km in 1 second. The Sun is $1.5\times 10^8$ km from the Earth. How many seconds does sunlight take to reach us?', r'500 seconds', Q(150000000,300000)==500)
W(r'A computer stores a letter with 8 switches. Each switch is on or off. How many different patterns are there?', r'$2^8=256$ patterns', 2**8==256)
X(r'Find $64^{\frac23}$.', r'16', S(64)**Rational(2,3)==16)
X(r'Write 5,070,000 in standard form.', r'$5.07\times 10^6$', Q('5.07')*10**6==5070000)
X(r'Change $11010\inb{two}$ to base ten.', r'26', int('11010',2)==26)

T('00-10',split=3)
R(r'\textbf{Factorise} $ax^2+bx+c$: find two numbers that multiply to $a\cdot c$ and add to $b$. \; $a^2-b^2=(a+b)(a-b)$. \; \textbf{Simultaneous equations:} opposite signs, add; same sign, subtract.')
F(r'Factorise $2x^2+7x+6$.', [
 (r'4\times\blk=12,\quad 4+\blk=7', r'$a\cdot c=12$ and $b=7$'),
 (r'=2x^2+4x+\blk x+6', r'Split the middle term.'),
 (r'=2x(x+2)+\blk(x+2)', r'Factor each pair.'),
 (r'=(x+2)(2x+\blk)', r'Take out $(x+2)$.')], ['3','3','3','3','3'])
P(r'Factorise $6ab-9a$.', r'$3a(2b-3)$', same(3*a_*(2*b_-3),6*a_*b_-9*a_))
P(r'Factorise $xy+5x+2y+10$.', r'$(y+5)(x+2)$', same((y+5)*(x+2),x*y+5*x+2*y+10))
P(r'Expand $(2x-3)(x+4)$.', r'$2x^2+5x-12$', same((2*x-3)*(x+4),2*x**2+5*x-12))
P(r'Factorise $x^2-3x-18$.', r'$(x-6)(x+3)$', same((x-6)*(x+3),x**2-3*x-18))
P(r'Factorise $49y^2-16$.', r'$(7y+4)(7y-4)$', same((7*y+4)*(7*y-4),49*y**2-16))
P(r'Write $\dfrac{3}{2x}+\dfrac{1}{3x}$ as one fraction.', r'$\dfrac{11}{6x}$', simplify(3/(2*x)+1/(3*x)-Rational(11,6)/x)==0)
P(r'Solve $x^2+3x=10$.', r'$x=2$ or $x=-5$', rt(x**2+3*x-10)=={2,-5})
P(r'Solve $2x+y=11$ and $x-y=4$.', r'$x=5$, $y=1$', solve([2*x+y-11,x-y-4],[x,y])=={x:5,y:1})
P(r'Solve $3x+2y=12$ and $5x-3y=1$.', r'$x=2$, $y=3$', solve([3*x+2*y-12,5*x-3*y-1],[x,y])=={x:2,y:3})
P(r'(JAMB style) Simplify $\dfrac{x^2-25}{x^2+5x}$.\wbopts{$\dfrac{x-5}{x}$}{$\dfrac{-5}{x}$}{$x-5$}{$\dfrac{x+5}{x}$}', r'A, $\dfrac{x-5}{x}$', simplify((x**2-25)/(x**2+5*x)-(x-5)/x)==0)
M(r'Fatima wrote $(x+5)^2=x^2+25$. What went wrong? Write the correct answer.', r'The middle terms $5x+5x$ are missing. $x^2+10x+25$', same((x+5)**2,x**2+10*x+25))
W(r'(WAEC style) 3 notebooks and 2 pens cost \naira 2,100. 1 notebook and 4 pens cost \naira 1,700. Find the cost of one notebook and of one pen.', r'notebook \naira 500, pen \naira 300', solve([3*x+2*y-2100,x+4*y-1700],[x,y])=={x:500,y:300})
W(r'A solar panel is 6 cm longer than it is wide. Its area is 160 cm$^2$. Write an equation and find its sides.', r'$w(w+6)=160$; 10 cm by 16 cm', rt(x*(x+6)-160)=={10,-16})
X(r'Factorise $x^2+9x+14$.', r'$(x+7)(x+2)$', same((x+7)*(x+2),x**2+9*x+14))
X(r'Solve $x^2-5x=0$.', r'$x=0$ or $x=5$', rt(x**2-5*x)=={0,5})
X(r'Solve $x+y=10$ and $x-y=4$.', r'$x=7$, $y=3$', solve([x+y-10,x-y-4],[x,y])=={x:7,y:3})

T('00-11',split=3)
R(r'Angles on a line: $180^\circ$. At a point: $360^\circ$. In a triangle: $180^\circ$. In a polygon with $n$ sides: $(n-2)\times 180^\circ$. \; Similar shapes: lengths $\times k$, areas $\times k^2$, volumes $\times k^3$.')
F(r'Find each interior angle of a regular octagon (8 sides).', [
 (r'(8-\blk)\times 180=\blk^\circ', r'The sum of the interior angles'),
 (r'1{,}080\div\blk=\blk^\circ', r'All the angles are equal.')], ['2','1,080','8','135'])
P(r'Find $x$.\par\centering\begin{tikzpicture}[font=\small]\draw[thick] (-2.6,0)--(2.6,0);\draw[thick] (0,0)--(60:2);\node at (125:.75) {$3x^\circ$};\node[anchor=west] at (.5,.35) {$(x+20)^\circ$};\fill (0,0) circle (1.3pt);\end{tikzpicture}', r'$x=40$', solve(3*x+x+20-180)==[40])
P(r'The two lines with arrows are parallel. Find $a$ and $b$.\par\centering\begin{tikzpicture}[font=\small,>=Stealth]\draw[thick] (-2.2,0)--(2.4,0);\draw[thick,->] (-2.2,0)--(-1.4,0);\draw[thick] (-2.2,1.5)--(2.4,1.5);\draw[thick,->] (-2.2,1.5)--(-1.4,1.5);\draw[thick] (65:-.75)--(65:2.45);\node at (.52,.24) {$65^\circ$};\node at (1.22,1.74) {$a$};\node at (1.12,1.24) {$b$};\end{tikzpicture}', r'$a=65^\circ$, $b=115^\circ$', 180-65==115)
P(r'The angles of a triangle are in the ratio $3:4:5$. Find them.', r'$45^\circ$, $60^\circ$, $75^\circ$', [180//12*k for k in (3,4,5)]==[45,60,75])
P(r'An isosceles triangle has a top angle of $40^\circ$. Find each base angle.', r'$70^\circ$', Q(180-40,2)==70)
P(r'Each exterior angle of a regular polygon is $24^\circ$. How many sides has it?', r'15', 360/24==15)
P(r'One angle of a parallelogram is $72^\circ$. Find the other three.', r'$108^\circ$, $72^\circ$, $108^\circ$', 180-72==108 and 2*(72+108)==360)
P(r'Use a ruler and compass. Construct an angle of $60^\circ$ at $A$. Then bisect it. What angle do you get?\par\vspace{58pt}\begin{tikzpicture}\draw[thick] (0,0)--(5,0);\fill (0,0) circle (1.6pt) node[below]{$A$};\end{tikzpicture}', r'$30^\circ$. All arcs should show.', 'hand: construction; half of 60 is 30')
P(r'Two triangles are similar. The sides of the small one are 6 cm and 8 cm. The matching sides of the big one are 9 cm and $x$ cm. Find $x$.', r'$x=12$', Q(9,6)*8==12)
P(r'(WAEC style) Two similar tins are 4 cm and 6 cm high. The small one holds 160 mL. How much does the big one hold?', r'540 mL', 160*Q(6,4)**3==540)
P(r'(JAMB style) The interior angles of a polygon add up to $1{,}260^\circ$. How many sides has it?\wbopts{7}{8}{9}{10}', r'C, 9', (9-2)*180==1260)
M(r'Sola says the angles of a pentagon add up to $5\times 180=900^\circ$. What went wrong? Write the correct answer.', r'5 sides make only $5-2=3$ triangles. $3\times 180=540^\circ$', (5-2)*180==540)
W(r'A pole 2 m high has a shadow 3 m long. At the same time a tree has a shadow 13.5 m long. How high is the tree?', r'9 m', Q(2,3)*Q('13.5')==9)
W(r'Regular hexagon tiles cover a floor with no gaps. Find one interior angle of the tile. How many tiles meet at each corner?', r'$120^\circ$; 3 tiles', Q((6-2)*180,6)==120 and 360/120==3)
X(r'Two angles of a triangle are $48^\circ$ and $67^\circ$. Find the third.', r'$65^\circ$', 180-48-67==65)
X(r'Find the sum of the interior angles of a hexagon.', r'$720^\circ$', (6-2)*180==720)
X(r'Each exterior angle of a regular polygon is $40^\circ$. How many sides?', r'9', 360/40==9)

T('00-12',split=3)
R(r'Circle: $C=2\pi r$, \; $A=\pi r^2$. \; Prism or cylinder: $V=$ area of end $\times$ length. \; Pyramid or cone: $V=\frac13\times$ base area $\times$ height. \; Sphere: $V=\frac43\pi r^3$. \; 1 m$^3=1{,}000$ litres.')
F(r'A cylinder has radius 7 cm and height 10 cm. Find its volume. Use $\pi=\frac{22}{7}$.', [
 (r'\dfrac{22}{7}\times 7\times\blk=\blk', r'Area of the circle, in cm$^2$'),
 (r'V=154\times\blk', r'Times the height'),
 (r'V=\blk\text{ cm}^3', r'Volume is in cubic centimeters.')], ['7','154','10','1,540'])
P(r'Change 2.4 litres to millilitres. Change 3,750 g to kilograms.', r'2,400 mL; 3.75 kg', Q('2.4')*1000==2400 and Q(3750,1000)==Q('3.75'))
P(r'A train leaves at 09{:}48 and arrives at 13{:}20. How long is the trip?', r'3 h 32 min', (13*60+20)-(9*60+48)==3*60+32)
P(r'Find the area and the perimeter of this shape.\par\medskip\centering\begin{tikzpicture}[scale=.42,font=\small]\draw[thick,fill=black!6] (0,0)--(9,0)--(9,4)--(5,4)--(5,7)--(0,7)--cycle;\node[below] at (4.5,0) {9 cm};\node[left] at (0,3.5) {7 cm};\node[above] at (7,4) {4 cm};\node[right] at (5,5.6) {3 cm};\end{tikzpicture}', r'51 cm$^2$; 32 cm', 9*7-4*3==51 and 9+4+4+3+5+7==32)
P(r'A trapezium has parallel sides of 8 cm and 14 cm. They are 5 cm apart. Find its area.', r'55 cm$^2$', Q(8+14,2)*5==55)
P(r'A sector has radius 14 cm and angle $90^\circ$. Find its area. Use $\pi=\frac{22}{7}$.', r'154 cm$^2$', Q(90,360)*Q(22,7)*14**2==154)
P(r'Find the surface area of a cuboid 5 cm by 4 cm by 3 cm.', r'94 cm$^2$', 2*(20+15+12)==94)
P(r'The end of a prism is a right triangle with legs 6 cm and 8 cm. The prism is 15 cm long. Find its volume.', r'360 cm$^3$', Q(6*8,2)*15==360)
P(r'(WAEC style) A cone has radius 6 cm and height 8 cm. Find its slant height and its curved surface area. Leave $\pi$ in your answer.', r'10 cm; $60\pi$ cm$^2$', 6**2+8**2==10**2 and 6*10==60)
P(r'Find the exact volume of a sphere of radius 3 cm.', r'$36\pi$ cm$^3$', Q(4,3)*27==36)
P(r'(JAMB style) The circumference of a circle is 88 cm. Find its area. Use $\pi=\frac{22}{7}$.\wbopts{154 cm$^2$}{308 cm$^2$}{616 cm$^2$}{1,232 cm$^2$}', r'C, 616 cm$^2$', 2*Q(22,7)*14==88 and Q(22,7)*14**2==616)
M(r'A circle has a \textbf{diameter} of 10 cm. Ibrahim wrote $A=3.14\times 10^2=314$ cm$^2$. What went wrong? Write the correct answer.', r'The radius is 5 cm, not 10 cm. $3.14\times 25=78.5$ cm$^2$', Q('3.14')*25==Q('78.5'))
W(r'A rainwater tank is a cylinder of radius 0.7 m and height 2 m. How many litres does it hold? Use $\pi=\frac{22}{7}$.', r'3,080 litres', Q(22,7)*Q(7,10)**2*2*1000==3080)
W(r'Archimedes proved that a sphere fills $\frac23$ of the cylinder that fits closely around it. A ball of radius 5 cm fits in such a cylinder. Find both volumes. Leave $\pi$ in your answers.', r'cylinder $250\pi$ cm$^3$; sphere $\frac{500}{3}\pi$ cm$^3$', 25*10==250 and Q(2,3)*250==Q(4,3)*125)
X(r'Find the area of a circle of radius 21 cm. Use $\pi=\frac{22}{7}$.', r'1,386 cm$^2$', Q(22,7)*441==1386)
X(r'Find the perimeter of a rectangle 12 cm by 7.5 cm.', r'39 cm', 2*(12+Q('7.5'))==39)
X(r'Find the volume of a cube with sides of 5 cm.', r'125 cm$^3$', 5**3==125)

T('00-13',split=3)
R(r'SOH CAH TOA: \; $\sin\theta=\dfrac OH$, \; $\cos\theta=\dfrac AH$, \; $\tan\theta=\dfrac OA$. \; A \textbf{bearing} is turned clockwise from north and has three figures.')
F(r'From 20 m away, the angle of elevation of the top of a tree is $35^\circ$. How high is the tree?', [
 (r'\rule[-17pt]{0pt}{41pt}\tan 35^\circ=\dfrac{h}{\blk}', r'O is the height. A is the distance.'),
 (r'h=20\times\tan\blk^\circ', r'Multiply both sides by 20.'),
 (r'h\approx 20\times 0.7002\approx\blk\text{ m}', r'Give 1 decimal place.')], ['20','35','14.0'])
P(r'Write S $35^\circ$ E as a bearing.', r'$145^\circ$', 180-35==145)
P(r'The bearing of a farm from a well is $070^\circ$. Find the bearing of the well from the farm.', r'$250^\circ$', 70+180==250)
P(r'Find $x$.\par\centering\begin{tikzpicture}[font=\small,scale=.9]\draw[thick] (0,0)--(3.464,0)--(3.464,2)--cycle;\draw (3.264,0)--(3.264,.2)--(3.464,.2);\node at (.95,.24) {$30^\circ$};\node[above left] at (1.9,1.1) {12 cm};\node[right] at (3.464,1) {$x$};\end{tikzpicture}', r'6 cm', near(12*sin(rad(30)),6))
P(r'Find $y$ to 1 decimal place.\par\centering\begin{tikzpicture}[font=\small,scale=.9]\draw[thick] (0,0)--(1.8,0)--(1.8,2.304)--cycle;\draw (1.6,0)--(1.6,.2)--(1.8,.2);\node at (.74,.2) {$52^\circ$};\node[below] at (.9,0) {10 cm};\node[right] at (1.8,1.15) {$y$};\end{tikzpicture}', r'12.8 cm', round(10*tan(rad(52)),1)==12.8)
P(r'In a right triangle, the side opposite $\theta$ is 5 cm and the hypotenuse is 8 cm. Find $\theta$ to 1 decimal place.', r'$38.7^\circ$', round(asin(5/8)*180/pi,1)==38.7)
P(r'$\theta$ is acute and $\cos\theta=0.6$. Find $\sin\theta$.', r'0.8', Q(6,10)**2+Q(8,10)**2==1)
P(r'From the top of a cliff 50 m high, the angle of depression of a boat is $28^\circ$. How far is the boat from the foot of the cliff, to the nearest meter?', r'94 m', round(50/tan(rad(28)))==94)
P(r'A ship sails 30 km on a bearing of $060^\circ$. How far north and how far east does it go? Give 1 decimal place.', r'15.0 km north, 26.0 km east', round(30*cos(rad(60)),1)==15.0 and round(30*sin(rad(60)),1)==26.0)
P(r'(WAEC style) Musa walks 9 km east from $A$ to $B$. Then Musa walks 12 km north to $C$. Find the distance $AC$ and the bearing of $C$ from $A$, to the nearest degree.', r'15 km; $037^\circ$', 9**2+12**2==15**2 and round(atan(9/12)*180/pi)==37)
P(r'(JAMB style) $\theta$ is acute and $\sin\theta=\cos\theta$. Find $\theta$.\wbopts{$30^\circ$}{$45^\circ$}{$60^\circ$}{$90^\circ$}', r'B, $45^\circ$', near(sin(rad(45)),cos(rad(45))))
M(r'Peter wrote N $40^\circ$ W as the bearing $040^\circ$. What went wrong? Write the correct bearing.', r'A bearing is turned clockwise from north. West of north is $360-40=320^\circ$', 360-40==320)
W(r'A ladder 5 m long makes an angle of $70^\circ$ with the ground. How high up the wall does it reach? Give 2 decimal places.', r'4.70 m', round(5*sin(rad(70)),2)==4.70)
W(r'A plane comes down to land at $3^\circ$ to the ground. It is 600 m high. How far is it from the runway along the ground? Give the nearest 0.1 km.', r'11.4 km', round(0.6/tan(rad(3)),1)==11.4)
X(r'The bearing of $Q$ from $P$ is $125^\circ$. Find the bearing of $P$ from $Q$.', r'$305^\circ$', 125+180==305)
X(r'A right triangle has hypotenuse 18 cm. Find the side opposite $30^\circ$.', r'9 cm', near(18*sin(rad(30)),9))
X(r'$\theta$ is acute and $\cos\theta=0.5$. Find $\theta$.', r'$60^\circ$', near(cos(rad(60)),.5))

bar=r'\par\centering\begin{tikzpicture}[x=1cm,y=.16cm,font=\scriptsize]\draw[black!30,thin] (0,0) grid[xstep=10,ystep=5] (4.6,15);\draw[->,>=Stealth] (0,0)--(0,17) node[above]{books};\draw (0,0)--(4.6,0);\foreach\i in{0,5,10,15}\node[left] at(0,\i){\i};\foreach\x/\h/\l in{.8/12/Mon,1.8/8/Tue,2.8/15/Wed,3.8/10/Thu}{\draw[fill=black!25] (\x-.3,0) rectangle (\x+.3,\h);\node[above,inner sep=1pt] at(\x,\h){\h};\node[below] at(\x,0){\l};}\end{tikzpicture}'
def tab(h,a,b,x0='x',f0='f'): return r'\par\smallskip{\centering\renewcommand{\arraystretch}{1.2}\begin{tabular}{|c|'+'c|'*len(a)+r'}\hline '+x0+'&'+'&'.join(map(str,a))+r'\\\hline '+f0+'&'+'&'.join(map(str,b))+r'\\\hline\end{tabular}\par}'
T('00-14',split=3)
R(r'From a table: $\text{mean}=\dfrac{\text{sum of }f\times x}{\text{sum of }f}$. \quad $P(\text{event})=\dfrac{\text{ways it can happen}}{\text{all outcomes}}$. \quad A set with $n$ elements has $2^n$ subsets.')
F(r'Find the mean number of children in 20 families.'+tab('',[1,2,3,4],[3,5,8,4],'children, $x$','families, $f$'), [
 (r'3+5+8+4=\blk', r'Add the frequencies.'),
 (r'3+10+\blk+16=\blk', r'Multiply each $x$ by its $f$. Then add.'),
 (r'\dfrac{53}{20}=\blk', r'Divide.')], ['20','24','53','2.65'])
P(r'Find the mean, the median and the mode of 4, 7, 7, 9, 13.', r'8, 7, 7', statistics.mean([4,7,7,9,13])==8 and statistics.median([4,7,7,9,13])==7)
P(r'Find the range of 23, 8, 41, 15.', r'33', 41-8==33)
P(r'The chart shows books borrowed from a library. How many more were borrowed on Wednesday than on Tuesday?'+bar, r'7 books', 15-8==7)
P(r'Use the chart in Problem 3. Find the total and the mean number of books a day.', r'45 books; 11.25 a day', 12+8+15+10==45 and Q(45,4)==Q('11.25'))
P(r'Which is the modal class? How many students are there?'+tab('',['1--10','11--20','21--30'],[4,9,7],'marks','students'), r'11--20; 20 students', max(4,9,7)==9 and 4+9+7==20)
P(r'A shelf has 5 novels, 3 atlases and 4 dictionaries. One book is picked at random. Find $P(\text{atlas})$.', r'$\frac14$', Q(3,5+3+4)==Q(1,4))
P(r'The probability of rain is 0.35. Find the probability of no rain.', r'0.65', 1-Q('0.35')==Q('0.65'))
P(r'How many subsets has $\{a,b,c,d,e\}$?', r'32', 2**5==32)
P(r'(WAEC style) In a class of 45, 27 take Economics, 25 take Geography and 10 take both. How many take neither?', r'3', 45-(27+25-10)==3)
P(r'(JAMB style) A whole number from 1 to 20 is picked at random. Find the probability that it is prime.\wbopts{$\frac{3}{10}$}{$\frac{7}{20}$}{$\frac{2}{5}$}{$\frac{9}{20}$}', r'C, $\frac25$', Q(len(primes(20)),20)==Q(2,5))
M(r'Musa found the mean of this table like this: \; $(1+2+3)\div 3=2$. What went wrong? Find the mean to 2 decimal places.'+tab('',[1,2,3],[10,5,1],'$x$','$f$'), r'The frequencies were left out. $\frac{10+10+3}{16}=\frac{23}{16}\approx 1.44$', round((10+10+3)/16,2)==1.44)
W(r'A farmer tests 200 maize seeds. 184 of them grow. Find the relative frequency. About how many of 1,500 seeds will grow?', r'0.92; about 1,380 seeds', Q(184,200)==Q('0.92') and Q(184,200)*1500==1380)
W(r'A nurse records six body temperatures: 36.8, 37.1, 36.9, 39.2, 37.0 and 36.6 degrees Celsius. Find the median. Which value is an outlier?', r'36.95 degrees; 39.2', near(statistics.median([36.8,37.1,36.9,39.2,37.0,36.6]),36.95))
X(r'Find the median of 12, 5, 9, 20, 7, 11.', r'10', statistics.median([12,5,9,20,7,11])==10)
X(r'A box has 3 pens and 5 pencils. One is picked at random. Find $P(\text{pen})$.', r'$\frac38$', Q(3,3+5)==Q(3,8))
X(r'The mean of 4 numbers is 9. Find their sum.', r'36', 4*9==36)
