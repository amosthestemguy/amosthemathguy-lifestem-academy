from api import *
ONES='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS='- - twenty thirty forty fifty sixty seventy eighty ninety'.split()
def words(n):
    if n<20: return ONES[n]
    if n<100: return TENS[n//10]+('-'+ONES[n%10] if n%10 else '')
    if n<1000: return ONES[n//100]+' hundred'+(' '+words(n%100) if n%100 else '')
    for v,w in ((10**6,'million'),(1000,'thousand')):
        if n>=v: return words(n//v)+' '+w+(', '+words(n%v) if n%v else '')
def ng(p,q): return r'\ifng{%s}{%s}'%(p,q)
def arr(cols,body): return r'{\renewcommand{\arraystretch}{1}\setlength{\arraycolsep}{2pt}\begin{array}[t]{@{}r%s@{}}%s\end{array}}'%('c'*cols,body)
def rnd(v,p): return int((Q(v)/p+Q(1,2))//1*p)
def rdec(s,d): return Q(int(Q(s)*10**d+Q(1,2)),10**d)
def pf(n): return {int(k):int(v) for k,v in sp.factorint(n).items()}
def fac(n): return [i for i in range(1,n+1) if n%i==0]
def sol(l,r,v): return solve(l-r,x)==[v]
lcm=math.lcm

T('01-01',split=3)
R(r'Each place is worth 10 times the place on its right. To round, look at the test digit: 5 or more, round up; 4 or less, keep the digit.')
F(r'Round $27{,}863$ to the nearest thousand.',[
 (r'2\mathbf{7}{,}863',r'The rounding place is thousands. The digit there is \blk.'),
 (r'\text{test digit: }\blk',r'It is the digit on the right of the rounding place.'),
 (r'7\;\longrightarrow\;\blk',r'$8\geq 5$, so round up.'),
 (r'\blk{,}000',r'Every digit to the right becomes 0.')],['7','8','8','28'])
P(r'Write the place value of the 4 in $84{,}137$.',r'thousands (4,000)',84137//1000%10*1000==4000)
P(r'Write the place value of the 6 in $6{,}052{,}318$.',r'millions (6,000,000)',6052318//10**6*10**6==6000000)
P(r'Write $20{,}516$ in words.',r'twenty thousand, five hundred \ifng{and }{}sixteen',words(20516)=='twenty thousand, five hundred sixteen')
P(r'Write in digits: five million, eight thousand, forty',r'5,008,040',words(5008040)=='five million, eight thousand, forty')
P(r'Write $37{,}204$ in expanded form.',r'$30{,}000+7{,}000+200+4$',30000+7000+200+4==37204)
P(r'Write as one number:\newline $500{,}000+2{,}000+60+1$',r'502,061',500000+2000+60+1==502061)
P(r'Write $<$ or $>$: \; $78{,}305 \;\blank\; 78{,}350$',r'$<$',78305<78350)
P(r'Order from least to greatest:\newline $6{,}180,\; 6{,}018,\; 6{,}081$',r'6,018; 6,081; 6,180',sorted([6180,6018,6081])==[6018,6081,6180])
P(r'Round $7{,}548$ to the nearest hundred.',r'7,500',rnd(7548,100)==7500)
P(r'Round $29{,}617$ to the nearest thousand.',r'30,000',rnd(29617,1000)==30000)
M(r'Kim rounded $4{,}349$ to the nearest hundred like this: \; $4{,}349\to 4{,}350\to 4{,}400$. What went wrong? Write the correct answer.',r'Kim rounded two times. Round once. The test digit is 4, so the 3 stays. The answer is 4,300.',rnd(4349,100)==4300 and rnd(rnd(4349,10),100)==4400)
W(r'Light travels 299,792 kilometers in one second. Round this to the nearest thousand.',r'300,000 kilometers',rnd(299792,1000)==300000)
W(r'The Moon is about 384,400 kilometers from Earth. Write this number in words. What is the 8 worth?',r'three hundred \ifng{and }{}eighty-four thousand, four hundred; 80,000',words(384400)=='three hundred eighty-four thousand, four hundred' and 384400//10000%10*10000==80000)
X(r'Round $63{,}482$ to the nearest hundred.',r'63,500',rnd(63482,100)==63500)
X(r'What is the 9 worth in $291{,}405$?',r'90,000',291405//10000%10*10000==90000)
X(r'Write $8{,}030$ in words.',r'eight thousand, thirty',words(8030)=='eight thousand, thirty')

T('01-02',split=3)
R(r'Line up the ones digits. Work from right to left. Carry if a column adds to 10 or more. Borrow if the top digit is too small.')
F(r'Subtract: \; $742-368$',[
 (arr(3,r'&\scriptstyle 6&\scriptstyle 13&\scriptstyle 12\\&\cancel{7}&\cancel{4}&\cancel{2}\\-&3&6&8\\\hline &&&'),r'The top digits after borrowing are 6, 13 and 12.'),
 (r'12-8=\blk',r'Ones'),
 (r'13-6=\blk,\qquad 6-3=\blk',r'Tens, then hundreds'),
 (r'\blk+368=742',r'Check. Put the difference here.')],['4','7','3','374'])
P(r'Add: \; $345+423$',r'768',345+423==768)
P(r'Add: \; $567+285$',r'852',567+285==852)
P(r'Add: \; $3{,}648+2{,}795$',r'6,443',3648+2795==6443)
P(r'Add: \; $84+67+39$',r'190',84+67+39==190)
P(r'Subtract: \; $796-352$',r'444',796-352==444)
P(r'Subtract: \; $832-475$',r'357',832-475==357)
P(r'Subtract: \; $6{,}000-3{,}417$',r'2,583',6000-3417==2583)
P(r'Subtract: \; $40{,}020-16{,}384$',r'23,636',40020-16384==23636)
P(r'Work out: \; $950-380+145$',r'715',950-380+145==715)
P(r'Work out: \; $1{,}400-(625-287)$',r'1,062',1400-(625-287)==1062)
M(r'Eli wrote \; $\begin{array}[t]{@{}r@{}}602\\-\;248\\\hline 446\end{array}$ \quad What went wrong? Write the correct answer.',r'Eli took the smaller digit from the larger one in every column. The top digit is too small, so borrow. The answer is 354.',602-248==354)
W(r'Mount Everest is 8,849 meters high. Mount Kilimanjaro is 5,895 meters high. How much higher is Everest?',r'2,954 meters',8849-5895==2954)
W(ng(r'A clinic has \naira 500,000. It pays \naira 186,500 for medicine and \naira 94,750 for a fridge. How much is left?',r'A clinic has \$5,000. It pays \$1,865 for medicine and \$947 for a fridge. How much is left?'),ng(r'\naira 218,750',r'\$2,188'),(500000-186500-94750,5000-1865-947)==(218750,2188))
X(r'Subtract: \; $703-256$',r'447',703-256==447)
X(r'Add: \; $1{,}876+947$',r'2,823',1876+947==2823)
X(r'Work out: \; $500-(320-145)$',r'325',500-(320-145)==325)

T('01-03',split=3)
R(r'Multiply by the ones digit. On the next line write a 0, then multiply by the tens digit. Add. \\ To divide: divide, multiply, subtract, bring down. Repeat.')
F(r'Multiply: \; $64\times 37$',[
 (r'7\times 64=\blk',r'Line 1: multiply by the ones digit.'),
 (r'30\times 64=\blk',r'Line 2: write a 0, then $3\times 64=192$.'),
 (r'448+1{,}920=\blk',r'Add the two lines.')],['448','1,920','2,368'])
P(r'Multiply: \; $56\times 8$',r'448',56*8==448)
P(r'Multiply: \; $704\times 9$',r'6,336',704*9==6336)
P(r'Multiply: \; $46\times 32$',r'1,472',46*32==1472)
P(r'Multiply: \; $215\times 64$',r'13,760',215*64==13760)
P(r'Multiply: \; $312\times 203$',r'63,336',312*203==63336)
P(r'Divide: \; $736\div 8$',r'92',divmod(736,8)==(92,0))
P(r'Divide: \; $3{,}535\div 7$',r'505',divmod(3535,7)==(505,0))
P(r'Divide: \; $6{,}048\div 28$',r'216',divmod(6048,28)==(216,0))
P(r'Divide: \; $97\div 6$',r'16 R 1',divmod(97,6)==(16,1))
P(r'Divide: \; $2{,}000\div 13$',r'153 R 11',divmod(2000,13)==(153,11))
M(r'Nia wrote \; $\begin{array}[t]{@{}r@{}}43\\\times\;26\\\hline 258\\+\;86\\\hline 344\end{array}$ \quad What went wrong? Write the correct answer.',r'The 2 in 26 means 20. The second line must start with a 0: $20\times 43=860$. The answer is $258+860=1{,}118$.',43*26==1118 and 43*6+43*2==344)
W(r'A heart beats 72 times in one minute. How many times does it beat in one hour? In 24 hours?',r'4,320 times; 103,680 times',72*60==4320 and 4320*24==103680)
W(r'A library has 1,150 books. Each shelf holds 24. How many shelves are full? How many books are left over?',r'47 full shelves; 22 books left over',divmod(1150,24)==(47,22))
X(r'Multiply: \; $38\times 45$',r'1,710',38*45==1710)
X(r'Divide: \; $4{,}218\div 6$',r'703',divmod(4218,6)==(703,0))
X(r'Divide: \; $200\div 9$',r'22 R 2',divmod(200,9)==(22,2))

T('01-04',split=3)
R(r'GCF: multiply the primes they share, with the smaller exponents. \\ LCM: multiply every prime you see, with the larger exponents.')
F(r'Find the GCF and the LCM of 20 and 50.',[
 (r'20=2^2\cdot\blk',r'Write the prime factorization.'),
 (r'50=2\cdot(\blk)^2',r'$50=2\cdot 25$'),
 (r'\text{GCF}=2\cdot 5=\blk',r'Shared primes, smaller exponents'),
 (r'\text{LCM}=2^2\cdot 5^2=\blk',r'Every prime, larger exponents')],['5','5','10','100'])
P(r'List all the factors of 42.',r'1, 2, 3, 6, 7, 14, 21, 42',fac(42)==[1,2,3,6,7,14,21,42])
P(r'Is 87 prime or composite?',r'composite, $87=3\times 29$',pf(87)=={3:1,29:1})
P(r'Is 89 prime or composite?',r'prime',pf(89)=={89:1})
P(r'Finish the factor tree. Then write the prime factorization of 90.\par\vspace{3pt}\hspace*{1.9em}\begin{tikzpicture}[scale=.62,every node/.style={font=\small}]\node (a) at (0,0){90};\node (b) at (-1.5,-1.1){9};\node (c) at (1.5,-1.1){10};\draw (a)--(b) (a)--(c);\foreach \p in {-2.2,-.8,.8,2.2}{\draw (\p,-2.4) circle (.36);}\draw (b)--(-2.2,-2.03) (b)--(-.8,-2.03) (c)--(.8,-2.03) (c)--(2.2,-2.03);\end{tikzpicture}',r'$2\cdot 3^2\cdot 5$',pf(90)=={2:1,3:2,5:1})
P(r'Write the prime factorization of 132.',r'$2^2\cdot 3\cdot 11$',pf(132)=={2:2,3:1,11:1})
P(r'Find the GCF of 28 and 42.',r'14',gcd(28,42)==14)
P(r'Find the GCF of 60 and 84.',r'12',gcd(60,84)==12)
P(r'Find the LCM of 10 and 14.',r'70',lcm(10,14)==70)
P(r'Find the LCM of 16 and 24.',r'48',lcm(16,24)==48)
P(r'Find the GCF and the LCM of 8, 12 and 20.',r'GCF 4, LCM 120',gcd(8,12,20)==4 and lcm(8,12,20)==120)
M(r'Ravi wrote: \; $10=2\cdot 5$ and $15=3\cdot 5$, so the LCM of 10 and 15 is 5. What went wrong? Write the correct LCM.',r'5 is the GCF. For the LCM, use every prime: $2\cdot 3\cdot 5=30$.',lcm(10,15)==30 and gcd(10,15)==5)
W(r'In 1742 Christian Goldbach wrote to Euler about sums of primes. Write 30 as a sum of two primes in three ways.',r'$7+23$, \; $11+19$, \; $13+17$',[(i,30-i) for i in range(2,16) if sp.isprime(i) and sp.isprime(30-i)]==[(7,23),(11,19),(13,17)])
W(r'A gear with 18 teeth turns a gear with 24 teeth. Two marks touch now. After how many teeth do the same marks touch again?',r'72 teeth',lcm(18,24)==72)
X(r'Find the GCF of 32 and 48.',r'16',gcd(32,48)==16)
X(r'Find the LCM of 6 and 14.',r'42',lcm(6,14)==42)
X(r'Write the prime factorization of 54.',r'$2\cdot 3^3$',pf(54)=={2:1,3:3})

T('01-05',split=3)
R(r'PEMDAS: parentheses, exponents, multiply and divide from left to right, add and subtract from left to right.')
F(r'Evaluate: \; $30-2(7-4)^2+5$',[
 (r'=30-2(\blk)^2+5',r'Parentheses'),
 (r'=30-2(\blk)+5',r'Exponent'),
 (r'=30-\blk+5',r'Multiply.'),
 (r'=\blk',r'Subtract, then add: left to right.')],['3','9','18','17'])
P(r'Evaluate: \; $8+6\times 3$',r'26',8+6*3==26)
P(r'Evaluate: \; $36\div 9+5\times 4$',r'24',Q(36,9)+5*4==24)
P(r'Evaluate: \; $50-6\times 7+3$',r'11',50-6*7+3==11)
P(r'Evaluate: \; $72\div 8\div 3+10$',r'13',Q(72,8)/3+10==13)
P(r'Evaluate: \; $(15+9)\div(8-2)$',r'4',Q(15+9,8-2)==4)
P(r'Evaluate: \; $5[3+2(7-4)]$',r'45',5*(3+2*(7-4))==45)
P(r'Evaluate: \; $4^2\times 3-6^2\div 12$',r'45',4**2*3-Q(6**2,12)==45)
P(r'Evaluate: \; $6+3(8-5)^2$',r'33',6+3*(8-5)**2==33)
P(r'Evaluate: \; $\dfrac{20+5\times 4}{3^2+1}$',r'4',Q(20+5*4,3**2+1)==4)
P(r'Evaluate: \; $\dfrac{(9-2)^2-1}{2^3}$',r'6',Q((9-2)**2-1,2**3)==6)
M(r'Lena wrote: \; $20-8+5=20-13=7$. What went wrong? Write the correct answer.',r'Add and subtract have equal rank. Work from left to right: $12+5=17$.',20-8+5==17 and 20-(8+5)==7)
W(r'A school buys 6 boxes of 24 pencils. It has 15 more pencils in a jar. Write one expression. Then find how many pencils there are.',r'$6\times 24+15$; 159 pencils',6*24+15==159)
W(r'A nurse has 100 bandages. The nurse gives 4 to each of 12 patients. Then a box of 30 more comes. Write one expression and evaluate it.',r'$100-12\times 4+30$; 82 bandages',100-12*4+30==82)
X(r'Evaluate: \; $7+5\times 6-4$',r'33',7+5*6-4==33)
X(r'Evaluate: \; $(12-7)^2\times 3$',r'75',(12-7)**2*3==75)
X(r'Evaluate: \; $40\div 5\times 2$',r'16',Q(40,5)*2==16)

T('01-06',split=3)
R(r'Get the variable alone. Undo $+$ with $-$. Undo $-$ with $+$. Do the same thing to \textbf{both sides}.')
F(r'Solve: \; $x-18=45$',[
 (r'x-18+\blk=45+\blk',r'18 is subtracted from $x$. Add it to both sides.'),
 (r'x=\blk',r'Work out $45+18$.'),
 (r'\blk-18=45',r'Check: put your answer in place of $x$.')],['18','18','63','63'])
P(r'$x+19=43$',r'$x=24$',sol(x+19,43,24))
P(r'$n+37=92$',r'$n=55$',sol(x+37,92,55))
P(r'$64=a+28$',r'$a=36$',sol(x+28,64,36))
P(r'$y-12=17$',r'$y=29$',sol(x-12,17,29))
P(r'$m-46=38$',r'$m=84$',sol(x-46,38,84))
P(r'$150=t-85$',r'$t=235$',sol(x-85,150,235))
P(r'$x+25=14+40$',r'$x=29$',sol(x+25,14+40,29))
P(r'$c+9+6=41$',r'$c=26$',sol(x+9+6,41,26))
P(r'$w-15=70-32$',r'$w=53$',sol(x-15,70-32,53))
P(r'$x+164=900-285$',r'$x=451$',sol(x+164,900-285,451))
M(r'Jin solved $x-14=30$ like this: \; $x=30-14=16$. What went wrong? Write the correct answer.',r'14 is subtracted from $x$, so undo it by adding 14. $x=30+14=44$',sol(x-14,30,44) and 16-14!=30)
W(r'A plane goes up 2,500 meters. Now it is at 9,200 meters. How high was it before? Write an equation and solve it.',r'$h+2{,}500=9{,}200$; 6,700 meters',sol(x+2500,9200,6700))
W(r'A water tank loses 340 liters. Now 860 liters are left. How much was in the tank at first? Write an equation and solve it.',r'$w-340=860$; 1,200 liters',sol(x-340,860,1200))
X(r'Solve $x+29=81$.',r'$x=52$',sol(x+29,81,52))
X(r'Solve $n-36=27$.',r'$n=63$',sol(x-36,27,63))
X(r'Solve $58=k+13+20$.',r'$k=25$',sol(x+13+20,58,25))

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

T('01-08',split=3)
R(r'Mean: sum $\div$ number of values. \; Median: the middle value in order. \; Mode: the value that appears most often. \; Range: greatest minus least.')
F(r'Find the mean and the median: \; $13, 8, 10, 9, 5, 9$',[
 (r'13+8+10+9+5+9=\blk',r'Add the values.'),
 (r'54\div\blk=\blk',r'Divide by the number of values. This is the mean.'),
 (r'5,\;8,\;\blk,\;9,\;10,\;13',r'Write the values in order.'),
 (r'(9+9)\div 2=\blk',r'There are two middle numbers. This is the median.')],['54','6','9','9','9'])
st=statistics
P(r'Find the mean: \; $5, 8, 6, 9, 7$',r'7',Q(5+8+6+9+7,5)==7)
P(r'Find the mean: \; $21, 34, 28, 17$',r'25',Q(21+34+28+17,4)==25)
P(r'Find the median: \; $19, 6, 14, 3, 10$',r'10',st.median([19,6,14,3,10])==10)
P(r'Find the median: \; $15, 8, 22, 11, 30, 9$',r'13',st.median([15,8,22,11,30,9])==13)
P(r'Find the mode: \; $4, 7, 4, 1, 7, 6$',r'4 and 7',sorted(st.multimode([4,7,4,1,7,6]))==[4,7])
P(r'Find the range: \; $64, 91, 58, 77$',r'33',max(64,91,58,77)-min(64,91,58,77)==33)
v=[8,3,10,3,6]
P(r'Find the mean, median, mode and range: \; $8, 3, 10, 3, 6$',r'mean 6, median 6, mode 3, range 7',(Q(sum(v),5),st.median(v),st.multimode(v),max(v)-min(v))==(6,6,[3],7))
P(r'The mean of three numbers is 18. Two of them are 15 and 22. Find the third.',r'17',18*3-15-22==17)
P(r'The mean of 5 numbers is 12. Four of them are 9, 14, 10 and 16. Find the fifth.',r'11',12*5-9-14-10-16==11)
P(r'Test scores are 72, 85 and 90. What fourth score gives a mean of 82?',r'81',82*4-72-85-90==81)
M(r'Tara found the median of $9, 2, 8, 4, 7$ like this: \; 8 is in the middle of the list, so the median is 8. What went wrong? Write the correct answer.',r'Tara did not put the numbers in order first. $2, 4, 7, 8, 9$: the median is 7.',st.median([9,2,8,4,7])==7)
W(r'A nurse measures a resting heart rate on 5 days: 68, 72, 70, 74, 66 beats a minute. Find the mean and the range.',r'mean 70, range 8 (beats a minute)',Q(68+72+70+74+66,5)==70 and 74-66==8)
W(r'Six farms get 12, 15, 11, 14, 13 and 61 bags of corn. Find the mean and the median. Which one is closer to most of the farms?',r'mean 21, median 13.5; the median',Q(12+15+11+14+13+61,6)==21 and st.median([12,15,11,14,13,61])==13.5)
X(r'Find the mean: \; $10, 16, 13, 9$',r'12',Q(10+16+13+9,4)==12)
X(r'Find the median: \; $25, 11, 18, 40, 7$',r'18',st.median([25,11,18,40,7])==18)
X(r'The mean of 3 numbers is 9. Two are 4 and 11. Find the third.',r'12',9*3-4-11==12)

T('01-09',split=3)
R(r'Look at the one digit to the right of the place you want. 0 to 4: round down. 5 to 9: round up. To estimate, round first, then work it out.')
F(r'Estimate: \; $78\times 41$',[
 (r'78\approx\blk',r'Look at the 8. Round up.'),
 (r'41\approx\blk',r'Look at the 1. Round down.'),
 (r'80\times 40=\blk',r'Multiply the rounded numbers.')],['80','40','3,200'])
P(r'Round 76 to the nearest ten.',r'80',rnd(76,10)==80)
P(r'Round 648 to the nearest hundred.',r'600',rnd(648,100)==600)
P(r'Round 13,502 to the nearest thousand.',r'14,000',rnd(13502,1000)==14000)
P(r'Round 6,382,000 to the nearest million.',r'6,000,000',rnd(6382000,10**6)==6000000)
P(r'Round 8.27 to 1 decimal place.',r'8.3',rdec('8.27',1)==Q('8.3'))
P(r'Round 5.4139 to 2 decimal places.',r'5.41',rdec('5.4139',2)==Q('5.41'))
P(r'Round 19.97 to 1 decimal place.',r'20.0',rdec('19.97',1)==20)
P(r'Estimate: \; $62\times 38$',r'2,400',rnd(62,10)*rnd(38,10)==2400)
P(r'Estimate: \; $817\div 42$',r'20',Q(rnd(817,100),rnd(42,10))==20)
P(r'A whole number is 90 when rounded to the nearest ten. What are the smallest and the greatest numbers it can be?',r'85 and 94',(lambda k:(min(k),max(k)))([i for i in range(200) if rnd(i,10)==90])==(85,94))
M(r'Ola rounded 7.96 to 1 decimal place and wrote 7.10. What went wrong? Write the correct answer.',r'9 tenths and 1 more tenth make 1 whole, so carry 1 to the 7. The answer is 8.0.',rdec('7.96',1)==8)
W(r'A hall has 48 rows of 32 chairs. A builder says it holds 15,360 people. Estimate. Can the builder be right?',r'$50\times 30=1{,}500$; no, 15,360 is about 10 times too big',rnd(48,10)*rnd(32,10)==1500 and 48*32==1536)
W(ng(r'A shop sells 21 phones at \naira 98,500 each. Estimate the total.',r'A shop sells 21 phones at \$485 each. Estimate the total. Round \$485 to the nearest hundred.'),ng(r'about \naira 2,000,000',r'about \$10,000'),rnd(21,10)*rnd(98500,10000)==2000000 and rnd(21,10)*rnd(485,100)==10000)
X(r'Round 3.856 to 2 decimal places.',r'3.86',rdec('3.856',2)==Q('3.86'))
X(r'Estimate: \; $71\times 59$',r'4,200',rnd(71,10)*rnd(59,10)==4200)
X(r'Round 45,820 to the nearest thousand.',r'46,000',rnd(45820,1000)==46000)

def rom(n):
    o=''
    for v,s in ((1000,'M'),(900,'CM'),(500,'D'),(400,'CD'),(100,'C'),(90,'XC'),(50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')):
        while n>=v: o+=s; n-=v
    return o
T('01-10',split=3)
R(r'I 1, \; V 5, \; X 10, \; L 50, \; C 100, \; D 500, \; M 1,000. \; Add the values. When a smaller letter comes before a bigger one, subtract it.')
F(r'Write 246 in Roman numerals.',[
 (r'246=200+\blk+6',r'Break it into hundreds, tens and ones.'),
 (r'200=\text{CC},\quad 40=\blk',r'40 is 10 before 50.'),
 (r'6=\blk',r'5 and 1 more'),
 (r'\text{CC}\,\blk\,\text{VI}',r'Write them together.')],['40','XL','VI','XL'])
P(r'Write XII as a number.',r'12',rom(12)=='XII')
P(r'Write XXIX as a number.',r'29',rom(29)=='XXIX')
P(r'Write LXXIV as a number.',r'74',rom(74)=='LXXIV')
P(r'Write CDXC as a number.',r'490',rom(490)=='CDXC')
P(r'Write MCMLXIX as a number.',r'1969',rom(1969)=='MCMLXIX')
P(r'Write 27 in Roman numerals.',r'XXVII',rom(27)=='XXVII')
P(r'Write 48 in Roman numerals.',r'XLVIII',rom(48)=='XLVIII')
P(r'Write 96 in Roman numerals.',r'XCVI',rom(96)=='XCVI')
P(r'Write 540 in Roman numerals.',r'DXL',rom(540)=='DXL')
P(r'Work out LXII $-$ XIX. Write the answer in Roman numerals.',r'XLIII',rom(62)=='LXII' and rom(19)=='XIX' and rom(62-19)=='XLIII')
M(r'Marco wrote 99 as IC. What went wrong? Write 99 correctly.',r'I cannot come before C. Only six pairs subtract. $99=90+9$, so 99 is XCIX.',rom(99)=='XCIX')
W(r'An old stone bridge shows the year MDCCXLVIII. What year is that? How old was the bridge in the year MM?',r'1748; 252 years old',rom(1748)=='MDCCXLVIII' and rom(2000)=='MM' and 2000-1748==252)
W(r'A history book has chapters I to XXIV. Dana has read up to the end of chapter XIV. How many chapters are left?',r'10 chapters',rom(24)=='XXIV' and rom(14)=='XIV' and 24-14==10)
X(r'Write XLVI as a number.',r'46',rom(46)=='XLVI')
X(r'Write 84 in Roman numerals.',r'LXXXIV',rom(84)=='LXXXIV')
X(r'Write CCXIX as a number.',r'219',rom(219)=='CCXIX')

DS=(2,3,4,5,6,9,10)
def dv(n): return [d for d in DS if n%d==0]
T('01-11',split=3)
R(r'2, 5, 10: last digit. \; 3 and 9: add the digits. \; 4: last two digits. \; 6: divisible by 2 and by 3.')
F(r'Is 8,154 divisible by 6?',[
 (r'8{,}15\underline{4}',r'The last digit is \blk, so 2 divides it.'),
 (r'8+1+5+4=\blk',r'Add the digits.'),
 (r'18\div 3=\blk',r'3 divides the digit sum, so 3 divides the number.'),
 (r'\text{yes or no: }\blk',r'Both 2 and 3 must divide it.')],['4','18','6','yes'])
P(r'Is 865 divisible by 5?',r'yes',865%5==0)
P(r'Is 1,253 divisible by 2?',r'no',1253%2!=0)
P(r'Is 7,341 divisible by 3?',r'yes',7341%3==0)
P(r'Is 8,257 divisible by 9?',r'no',8257%9!=0)
P(r'Is 5,924 divisible by 4?',r'yes',5924%4==0)
P(r'Is 2,316 divisible by 6?',r'yes',2316%6==0)
P(r'Which of 2, 3, 4, 5, 6, 9 and 10 divide 540?',r'all seven',dv(540)==list(DS))
P(r'Which of 2, 3, 4, 5, 6, 9 and 10 divide 2,328?',r'2, 3, 4, 6',dv(2328)==[2,3,4,6])
P(r'Find the missing digit so that $6\square 4$ is divisible by 9.',r'8',[d for d in range(10) if (604+10*d)%9==0]==[8])
P(r'Find every digit that makes $35\square$ divisible by 4.',r'2, 6',[d for d in range(10) if (350+d)%4==0]==[2,6])
M(r'Bea says 1,943 is divisible by 3 because its last digit is 3. What went wrong? Write the correct answer.',r'The rule for 3 uses the digit sum, not the last digit. $1+9+4+3=17$. 3 does not divide 17, so the answer is no.',1943%3!=0 and 1+9+4+3==17)
W(r'A band has 252 players. They march in equal rows. Can the rows have 4 players? Can they have 5? Can they have 9?',r'4: yes; 5: no; 9: yes',(252%4==0,252%5==0,252%9==0)==(True,False,True))
W(r'A year can be a leap year only if 4 divides it. Which of these years were leap years: 1960, 1974, 1996, 2018?',r'1960 and 1996',[i for i in (1960,1974,1996,2018) if (i%4==0 and i%100!=0) or i%400==0]==[1960,1996])
X(r'Is 4,716 divisible by 9?',r'yes',4716%9==0)
X(r'Is 3,142 divisible by 4?',r'no',3142%4!=0)
X(r'Find every digit that makes $41\square$ divisible by 3.',r'1, 4, 7',[d for d in range(10) if (410+d)%3==0]==[1,4,7])

T('01-12',split=3)
R(r'Cut or share into the biggest or the most equal groups: GCF. \; Things that repeat and happen together again: LCM.')
F(r'One light flashes every 10 seconds. Another flashes every 12 seconds. They flash together now. When do they next flash together?',[
 (r'10=2\times\blk,\quad 12=2^2\times 3',r'``Together again\textquotedblright\ means use the LCM.'),
 (r'2^{\,\blk}\times 3\times 5',r'Highest power of each prime'),
 (r'\text{LCM}=\blk',r'They flash together after this many seconds.')],['5','2','60'])
P(r'A bell rings every 4 minutes. Another rings every 10 minutes. They ring together now. In how many minutes will they next ring together?',r'20 minutes',lcm(4,10)==20)
P(r'One bus leaves every 12 minutes. Another leaves every 15 minutes. Both leave at 9:00. When do they next leave together?',r'10:00',lcm(12,15)==60)
P(r'What is the smallest number of beads that can be put in groups of 8, 10 or 20 with none left over?',r'40 beads',lcm(8,10,20)==40)
P(r'Plates come in packs of 6. Cups come in packs of 9. What is the smallest number of each pack to buy to get the same number of both?',r'3 packs of plates and 2 packs of cups',lcm(6,9)//6==3 and lcm(6,9)//9==2)
P(r'32 red flags and 40 white flags are shared equally by the most teams possible. How many teams are there?',r'8 teams',gcd(32,40)==8)
P(r'Two wires are 54 cm and 72 cm long. They are cut into equal pieces, as long as possible, with none left over. How long is each piece?',r'18 cm',gcd(54,72)==18)
P(r'36 pens and 48 rulers make identical packs. What is the greatest number of packs? What is in each?',r'12 packs; 3 pens and 4 rulers',gcd(36,48)==12 and (36//12,48//12)==(3,4))
P(r'A wall is 280 cm by 200 cm. Find the biggest square tile that fits exactly. How many tiles are needed?',r'40 cm; 35 tiles',gcd(280,200)==40 and 280//40*(200//40)==35)
P(r'Three swimmers take 3, 4 and 5 minutes for a lap. They start together. When are all three next at the start?',r'after 60 minutes',lcm(3,4,5)==60)
P(r'Shells are counted in 5s and in 7s. Each time 2 are left over. There are more than 2. What is the smallest number of shells?',r'37 shells',min(i for i in range(3,99) if i%5==2 and i%7==2)==37)
M(r'Two pumps start together. One stops to cool every 6 hours. The other stops every 9 hours. Dele says they next stop together after 3 hours. What went wrong? Write the correct answer.',r'Dele used the GCF. ``Together again\textquotedblright\ needs the LCM. The LCM of 6 and 9 is 18, so it is after 18 hours.',lcm(6,9)==18 and gcd(6,9)==3)
W(r'Jupiter goes around the Sun in about 12 years. Saturn takes about 30 years. In about how many years will both be back where they are now, at the same time?',r'about 60 years',lcm(12,30)==60)
W(r'A nurse gives one medicine every 6 hours and another every 8 hours. Both are given at 7:00 in the morning. When are both next given at the same time?',r'after 24 hours: 7:00 the next morning',lcm(6,8)==24)
X(r'Buses leave every 6 and 10 minutes. Both leave now. When is the next time?',r'in 30 minutes',lcm(6,10)==30)
X(r'Ropes of 27 m and 45 m are cut into equal longest pieces. How long is one?',r'9 m',gcd(27,45)==9)
X(r'What is the smallest number that 4, 5 and 8 all divide?',r'40',lcm(4,5,8)==40)

T('01-13',split=3)
R(r'Total: add. \; How many left, how many more: subtract. \; Equal groups: multiply. \; Sharing: divide. \; In a two-step problem, use the first answer to find the second.')
F(r'Four classes of 35 students go to a museum. A bus holds 40. How many buses are needed?',[
 (r'4\times 35=\blk',r'Equal groups: multiply. These are the students.'),
 (r'140\div 40=3\text{ remainder }\blk',r'How many groups of 40? Divide.'),
 (r'3+1=\blk',r'The students who are left need a bus too.')],['140','20','4'])
P(r'A school library has 1,240 books. It gets 385 more. How many books are there now?',r'1,625 books',1240+385==1625)
P(r'A river is 1,120 km long. A second river is 865 km long. How much longer is the first river?',r'255 km',1120-865==255)
P(r'A tray holds 30 seedlings. How many seedlings are in 14 trays?',r'420 seedlings',30*14==420)
P(r'112 players make teams of 7. How many teams are there?',r'16 teams',divmod(112,7)==(16,0))
P(r'Sade has 50 stamps. Sade gives 12 to Kunle and 9 to Mei. How many are left?',r'29 stamps',50-12-9==29)
P(r'Ivan reads 14 pages. Rosa reads 4 times as many. How many pages do they read together?',r'70 pages',14+4*14==70)
P(r'Amir has 4 shirts, 3 pairs of \ifng{trousers}{pants} and 2 hats. How many outfits with one of each can he make?',r'24 outfits',4*3*2==24)
P(r'A roll has 60 m of wire. An electrician cuts 8 pieces of 6 m. How much wire is left?',r'12 m',60-8*6==12)
P(r'75 people wait for a boat. Each boat holds 9. How many boats are needed? How many seats are empty?',r'9 boats; 6 empty seats',math.ceil(75/9)==9 and 9*9-75==6)
P(ng(r'A shop buys 6 boxes of soap at \naira 4,000 a box. Each box has 10 bars. Every bar is sold for \naira 550. How much money does the shop make?',r'A shop buys 6 boxes of soap at \$15 a box. Each box has 10 bars. Every bar is sold for \$2. How much money does the shop make?'),ng(r'\naira 9,000',r'\$30'),(6*10*550-6*4000,6*10*2-6*15)==(9000,30))
M(r'Ali has 9 marbles. Joy has 3 more than Ali. Ben wrote $9\times 3=27$ for Joy. What went wrong? Write the correct answer.',r"``3 more than'' means add 3. ``3 times as many'' means multiply. Joy has $9+3=12$ marbles.",9+3==12)
W(r'A drone battery lasts 25 minutes. A farmer has 6 batteries. One field takes 40 minutes. How many whole fields can the farmer check?',r'3 fields ($6\times 25=150$ minutes)',6*25//40==3)
W(r'A cook makes soup for 120 people. Each person gets 300 mL. One pot holds 5,000 mL. How many pots are needed?',r'8 pots ($36{,}000\div 5{,}000=7$ remainder 1,000)',120*300==36000 and divmod(36000,5000)==(7,1000))
X(r'5 friends share 85 nuts equally. How many does each get?',r'17 nuts',divmod(85,5)==(17,0))
X(r'Yara has 7 pens. Tom has 5 times as many. How many do they have together?',r'42 pens',7+5*7==42)
X(r'A box holds 8 cakes. How many boxes are needed for 60 cakes?',r'8 boxes',math.ceil(60/8)==8)

T('01-14',split=3)
R(r'To find a root, ask: what number was multiplied by itself? Check by multiplying. $\sqrt{36}$ is 6, not 18.')
F(r'Find $\sqrt{784}$ with prime factors.',[
 (r'784=2^4\times(\blk)^2',r'$784=16\times 49$'),
 (r'\sqrt{784}=2^{\,\blk}\times 7',r'Halve every exponent.'),
 (r'=4\times 7=\blk',r'Multiply.'),
 (r'\blk\times 28=784',r'Check.')],['7','2','28','28'])
P(r'Find $14^2$.',r'196',14**2==196)
P(r'Find $6^3$.',r'216',6**3==216)
P(r'Find $\sqrt{169}$.',r'13',13*13==169)
P(r'Find $\sqrt{484}$. Use prime factors.',r'22',pf(484)=={2:2,11:2} and 2*11==22 and 22**2==484)
P(r'Find $\sqrt[3]{729}$.',r'9',9**3==729)
P(r'A length is $x$ and $x^3=1{,}000$. Find $x$.',r'10',10**3==1000)
P(r'Find $\left(\dfrac{5}{6}\right)^2$.',r'$\frac{25}{36}$',Q(5,6)**2==Q(25,36))
P(r'Find $\sqrt{1\dfrac{9}{16}}$.',r'$1\frac14$',Q(5,4)**2==1+Q(9,16) and Q(5,4)==1+Q(1,4))
P(r'Find $0.6^2$ and $\sqrt{0.81}$.',r'0.36 and 0.9',Q('0.6')**2==Q('0.36') and Q('0.9')**2==Q('0.81'))
P(r'What is the smallest whole number to multiply 150 by to get a perfect square?',r'6',min(i for i in range(1,200) if math.isqrt(150*i)**2==150*i)==6)
M(r'Priya wrote $\sqrt{100}=50$. What went wrong? Write the correct answer.',r'Priya halved the number. Ask what number times itself is 100. $10\times 10=100$, so the answer is 10.',10*10==100 and 50*50!=100)
W(r'Old clay tablets from Babylon list square numbers. Square numbers grow in a pattern: \; $1$, \; $1+3$, \; $1+3+5$, \ldots\ Find the sum of the first 9 odd numbers. Which square is it?',r'$81=9^2$',sum(2*i+1 for i in range(9))==81==9**2)
W(ng(r'A square garden has an area of $256\text{ m}^2$. A fence costs \naira 3,000 a meter. Find the cost of the fence.',r'A square garden has an area of $256\text{ m}^2$. A fence costs \$12 a meter. Find the cost of the fence.'),ng(r'\naira 192,000',r'\$768'),16**2==256 and 4*16*3000==192000 and 4*16*12==768)
X(r'Find $\sqrt{400}$.',r'20',20**2==400)
X(r'Find $4^3$ and $\sqrt[3]{8}$.',r'64 and 2',4**3==64 and 2**3==8)
X(r'Find $\sqrt{\frac{9}{64}}$.',r'$\frac38$',Q(3,8)**2==Q(9,64))
