from api import *
def places(ds,b):
    v=0
    for d in ds: v=v*b+d
    return v
def bases(f,digits): return [b for b in range(max(digits)+1,40) if f(b)]

T('01-01',split=3)
R(r'In base $b$, the digits $pqr$ mean $pb^2+qb+r$. Write every number this way and solve. A base must be larger than every digit used.')
F(r'Find $b$ if $132_b=42$.', [
 (r'b^2+\blk b+2=42', r'Write $132_b$ in expanded form.'),
 (r'b^2+3b-\blk=0', r'Subtract 42. One side is now 0.'),
 (r'(b+\blk)(b-5)=0', r'Factorise.'),
 (r'b=\blk', r'A base cannot be negative.')], ['3','40','8','5'])
P(r'Find $b$ if $36_b=27$.', r'$b=7$', bases(lambda b: places([3,6],b)==27,[3,6])==[7])
P(r'Find $b$ if $104_b=53$.', r'$b=7$', bases(lambda b: places([1,0,4],b)==53,[1,0,4])==[7])
P(r'Find $b$ if $121_b=81$.', r'$b=8$', bases(lambda b: places([1,2,1],b)==81,[1,2,1])==[8])
P(r'Is there a base $b$ with $47_b=27$? Explain.', r'No. $4b+7=27$ gives $b=5$, but 5 is less than the digit 7', bases(lambda b: places([4,7],b)==27,[4,7])==[] and 4*5+7==27)
P(r'Find $b$ if $25_b+34_b=61_b$.', r'$b=8$', bases(lambda b: places([2,5],b)+places([3,4],b)==places([6,1],b),[6])==[8])
P(r'Find $b$ if $14_b\times 3_b=45_b$.', r'$b=7$', bases(lambda b: places([1,4],b)*3==places([4,5],b),[5])==[7])
P(r'Find the digit $y$ if $1y3_{\text{six}}=57$.', r'$y=3$', [k for k in range(6) if places([1,k,3],6)==57]==[3])
P(r'Change $234_{\text{five}}$ to base seven.', r'$126_{\text{seven}}$', int('234',5)==int('126',7))
P(r'Change $1100111_{\text{two}}$ to base eight.', r'$147_{\text{eight}}$', int('1100111',2)==int('147',8))
P(r'(JAMB style) If $43_x=11111_{\text{two}}$, find $x$.\wbopts{6}{7}{8}{9}', r'B, 7', bases(lambda b: places([4,3],b)==int('11111',2),[4])==[7])
M(r'Ife changed 23 to base five: \; $23\div 5=4$ r 3, \; $4\div 5=0$ r 4. Ife wrote $34_{\text{five}}$. What went wrong? Write the correct answer.', r'Read the remainders from the bottom up: $43_{\text{five}}$', int('43',5)==23 and int('34',5)!=23)
W(r'A computer stores the letter A as the base two number 1000001. Change this number to base ten and to base eight.', r'65; $101_{\text{eight}}$', int('1000001',2)==65==int('101',8))
W(r'The Babylonians counted in base sixty. A clay tablet shows a number with 2 in the sixties place and 35 in the ones place. Write it in base ten. How many hours and minutes is that many minutes?', r'$2\times 60+35=155$; 2 hours 35 minutes', places([2,35],60)==155 and divmod(155,60)==(2,35))
X(r'Find $b$ if $31_b=22$.', r'$b=7$', bases(lambda b: places([3,1],b)==22,[3])==[7])
X(r'Change $243_{\text{five}}$ to base ten.', r'73', int('243',5)==73)
X(r'Change 29 to base four.', r'$131_{\text{four}}$', int('131',4)==29)

def modsol(f,n): return [k for k in range(n) if f(k)]
tbl=r'\par\smallskip\centering\renewcommand{\arraystretch}{1.55}\begin{tabular}{c|*{4}{p{.8cm}}}$\times$&2&3&4&5\\\hline 2&&&&\\3&&&&\\4&&&&\\5&&&&\end{tabular}'
T('01-02',split=3)
R(r'$a\pmod n$ is the remainder when $a$ is divided by $n$. Work normally, then reduce. If the result is negative, add $n$ until it is not negative.')
F(r'Solve $4x\equiv 3\pmod 5$. Try $x=0,1,2,3,4$.', [
 (r'4\times 0=0,\quad 4\times 1=4', r'These are not 3.'),
 (r'4\times 2=8\equiv\blk', r'Reduce 8 to mod 5.'),
 (r'4\times 3\equiv\blk,\quad 4\times 4\equiv\blk', r'Try the last two also.'),
 (r'x=\blk', r'Only this one works.')], ['3','2','1','2'])
P(r'Reduce 47 to mod 6.', r'5', 47%6==5)
P(r'Reduce $-11$ to mod 4.', r'1', -11%4==1)
P(r'Find $9+8$ in mod 12.', r'5', (9+8)%12==5)
P(r'Find $4-9$ in mod 7.', r'2', (4-9)%7==2)
P(r'Find $7\times 8$ in mod 9.', r'2', 7*8%9==2)
P(r'Find $2^{10}$ in mod 7. Reduce as you go.', r'2', 2**10%7==2)
P(r'Solve $x+6\equiv 3\pmod 8$.', r'$x=5$', modsol(lambda k:(k+6-3)%8==0,8)==[5])
P(r'Solve $3x\equiv 2\pmod 7$.', r'$x=3$', modsol(lambda k:(3*k-2)%7==0,7)==[3])
P(r'Complete the multiplication table for mod 6.'+tbl, r'Rows: 4 0 2 4; \; 0 3 0 3; \; 2 0 4 2; \; 4 3 2 1', [[i*j%6 for j in range(2,6)] for i in range(2,6)]==[[4,0,2,4],[0,3,0,3],[2,0,4,2],[4,3,2,1]])
P(r'(JAMB style) Find the last digit of $2^{23}$.\wbopts{2}{4}{6}{8}', r'D, 8', 2**23%10==8)
M(r'Dayo reduced $-3$ to mod 5 and wrote 3. What went wrong? Write the correct answer.', r'Do not drop the minus sign. Add the modulus: $-3+5=2$', -3%5==2)
days=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday']
W(r'(WAEC style) Today is Thursday. A builder will finish a house in 75 days. On which day of the week is that?', r'Tuesday ($75\equiv 5\pmod 7$)', days[(4+75)%7]=='Tuesday' and 75%7==5)
W(r'A water pump starts at 10 o\char39 clock. It runs for 40 hours. What does a 12-hour clock show when it stops?', r"2 o'clock", (10+40)%12==2)
X(r'Reduce 85 to mod 9.', r'4', 85%9==4)
X(r'Find $5\times 9$ in mod 7.', r'3', 45%7==3)
X(r'Solve $x+5\equiv 1\pmod 6$.', r'$x=2$', modsol(lambda k:(k+5-1)%6==0,6)==[2])

T('01-03',split=3)
R(r'$\text{Percentage error}=\dfrac{\text{absolute error}}{\text{true value}}\times 100\%$. \quad The bounds are half a unit below and half a unit above the rounded value.')
F(r'A rope is 25 m long. A student measures it as 24.2 m. Find the percentage error.', [
 (r'25-24.2=\blk', r'Absolute error, in meters'),
 (r'\rule[-17pt]{0pt}{41pt}\dfrac{0.8}{\blk}=\blk', r'Relative error: divide by the \textbf{true} value.'),
 (r'0.032\times 100=\blk\%', r'Percentage error')], ['0.8','25','0.032','3.2'])
P(r'Round 528,449 to the nearest thousand.', r'528,000', round(528449,-3)==528000)
P(r'Write 0.0070956 to 3 significant figures.', r'0.00710', round(0.0070956,5)==0.0071)
P(r'Estimate $5{,}870\div 31$. Round each number to 1 significant figure first.', r'200', Q(round(5870,-3),round(31,-1))==200)
P(r'Ada is 1.72 m tall, correct to 2 decimal places. Find the bounds.', r'1.715 m and 1.725 m', Q('1.72')-Q('0.005')==Q('1.715') and Q('1.72')+Q('0.005')==Q('1.725'))
P(r'A town has 4,300 houses, correct to the nearest hundred. Find the bounds.', r'4,250 and 4,350', (4300-50,4300+50)==(4250,4350))
P(r'3.143 is used for 3.1416. Find the absolute error.', r'0.0014', Q('3.143')-Q('3.1416')==Q('0.0014'))
P(r'A plank is 80 cm long. It is measured as 78 cm. Find the percentage error.', r'2.5\%', Q(2,80)*100==Q('2.5'))
P(r'A length is 40 cm, correct to the nearest centimeter. Find the greatest possible percentage error.', r'1.25\%', Q(1,2)/40*100==Q('1.25'))
P(r'(WAEC style) A rectangle is 15 cm by 10 cm, each correct to the nearest centimeter. Find its least possible area.', r'137.75 cm$^2$', Q('14.5')*Q('9.5')==Q('137.75'))
P(r'(JAMB style) $a=12$ and $b=5$, each correct to the nearest whole number. Find the greatest value of $a-b$.\wbopts{6}{7}{7.5}{8}', r'D, 8', Q('12.5')-Q('4.5')==8)
M(r'A stick is 20 cm long. Zara measures it as 25 cm and writes: \; error $=\dfrac{5}{25}\times 100=20\%$. What went wrong? Write the correct answer.', r'Divide by the true value, 20, not by the measured value. $\frac{5}{20}\times 100=25\%$', Q(25-20,20)*100==25)
W(r'A trader weighs a 50 kg bag of rice as 48.5 kg. Find the relative error and the percentage error.', r'0.03; 3\%', (50-Q('48.5'))/50==Q('0.03'))
W(r'(NECO style) A nurse fills a syringe to 5 mL. The scale has an error of 2\%. Between which two amounts is the medicine?', r'4.9 mL and 5.1 mL', 5-Q(2,100)*5==Q('4.9') and 5+Q(2,100)*5==Q('5.1'))
X(r'Write 0.050438 to 3 significant figures.', r'0.0504', round(0.050438,4)==0.0504)
X(r'A mass is 6.4 kg, correct to 1 decimal place. Find the bounds.', r'6.35 kg and 6.45 kg', Q('6.4')-Q('0.05')==Q('6.35') and Q('6.4')+Q('0.05')==Q('6.45'))
X(r'30 cm is measured as 33 cm. Find the percentage error.', r'10\%', Q(3,30)*100==10)
