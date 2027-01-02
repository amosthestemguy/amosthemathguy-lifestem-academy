from api import *
import datetime as dt
D=dt.date
ONES='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS='- - twenty thirty forty fifty sixty seventy eighty ninety'.split()
def words(n):
    if n<20: return ONES[n]
    if n<100: return TENS[n//10]+('-'+ONES[n%10] if n%10 else '')
    return ONES[n//100]+' hundred'+(' '+words(n%100) if n%100 else '')
def ng(p,q): return r'\ifng{%s}{%s}'%(p,q)
def arr(cols,body): return r'{\renewcommand{\arraystretch}{1.1}\setlength{\arraycolsep}{2pt}\begin{array}[t]{@{}r%s@{}}%s\end{array}}'%('c'*cols,body)
def clock(h=None,m=0,s=.8):
    hands='' if h is None else r'\draw[line width=2.4pt,black,line cap=round] (0,0)--(%g:.52);\draw[line width=1.1pt,black,line cap=round] (0,0)--(%g:.86);'%(90-30*h-m/2,90-6*m)
    return r'\raisebox{-.5\height}{\begin{tikzpicture}[scale=%g]\draw[thick,black] (0,0) circle (1.28);\foreach \n in {1,...,12}\node[font=\scriptsize\sffamily] at (90-30*\n:1.05){\n};\foreach \n in {1,...,60}\draw[black] (6*\n:1.28)--(6*\n:1.22);%s\fill[black] (0,0) circle (.06);\end{tikzpicture}}'%(s,hands)
def bar(n,k=0,w=.62): return r'\begin{tikzpicture}[x=%gcm,y=.6cm]'%w+(r'\fill[black!30] (0,0) rectangle (%d,1);'%k if k else '')+r'\draw[semithick,black] (0,0) grid[xstep=1,ystep=1] (%d,1);\end{tikzpicture}'%n
def dots(rows,cols,s=.42): return r'\begin{tikzpicture}[scale=%g]\foreach \x in {1,...,%d}\foreach \y in {1,...,%d}\fill[black!75] (\x,\y) circle (.26);\end{tikzpicture}'%(s,cols,rows)

T('00-01',split=3)
R(r'The left digit counts tens. The right digit counts ones. To compare, look at the tens first. If the tens are the same, look at the ones.')
F(r'Write $<$ or $>$ between 76 and 73.',[
 (r'76=\blk\text{ tens and }6\text{ ones}',r'The left digit counts tens.'),
 (r'73=7\text{ tens and }\blk\text{ ones}',r'The tens are the same. Look at the ones.'),
 (r'6>\blk',r'Compare the ones.'),
 (r'76\;\blk\;73',r'Write $<$ or $>$.')],['7','3','3','$>$'])
P(r'How many tens and ones are in 83?',r'8 tens and 3 ones',divmod(83,10)==(8,3))
P(r'Write the number with 6 tens and no ones.',r'60',6*10+0==60)
P(r'Write 57 in words.',r'fifty-seven',words(57)=='fifty-seven')
P(r'Write eighty-one in digits.',r'81',words(81)=='eighty-one')
P(r'Count on: 67, 68, \blank, \blank, \blank',r'69, 70, 71',[68+i for i in (1,2,3)]==[69,70,71])
P(r'Count back: 84, 83, 82, \blank, \blank, \blank',r'81, 80, 79',[82-i for i in (1,2,3)]==[81,80,79])
SH='CSCCSSCSC'
P(r'How many circles are there? How many squares?\par\vspace{5pt}\hspace*{1.9em}\begin{tikzpicture}[scale=.5]'+''.join((r'\draw[thick] (%g,.35) circle (.33);' if s=='C' else r'\draw[thick] (%g-.33,.02) rectangle ++(.66,.66);')%i for i,s in enumerate(SH))+r'\end{tikzpicture}',r'5 circles and 4 squares',(SH.count('C'),SH.count('S'))==(5,4))
P(r'Write $<$ or $>$: \; 62 \blank\ 26',r'$62>26$',62>26)
P(r'Write $<$ or $>$: \; 74 \blank\ 79',r'$74<79$',74<79)
P(r'Write in order, smallest first: 48, 84, 44, 80.',r'44, 48, 80, 84',sorted([48,84,44,80])==[44,48,80,84])
M(r'Ada wrote thirty-six in digits like this: \; 306. What went wrong? Write the correct number.',r'Thirty is 3 tens. The 3 goes in the tens place and the 6 goes in the ones place. The number is 36.',words(36)=='thirty-six' and 306!=36)
W(r'Twelve patients wait in a line at a clinic. Zainab is 8th. How many people are in front of Zainab? How many are behind?',r'7 in front; 4 behind',8-1==7 and 12-8==4)
W(r'A science club counts birds. The count is 58 on Monday and 61 on Tuesday. Kenji guessed 60 for each day. Which day had more birds? Which guess was closer?',r'Tuesday had more ($61>58$). The guess for Tuesday was closer: 1 away, not 2 away.',61>58 and abs(61-60)==1 and abs(60-58)==2)
X(r'Write sixty-four in digits.',r'64',words(64)=='sixty-four')
X(r'How many tens and ones are in 95?',r'9 tens and 5 ones',divmod(95,10)==(9,5))
X(r'Which is greater, 78 or 87?',r'87',max(78,87)==87)

T('00-02',split=3)
R(r'A three-digit number has hundreds, tens and ones. A zero holds an empty place: 407 has no tens.')
F(r'Write 648 in expanded form. Then find 100 more than 648.',[
 (r'648=\blk+40+8',r'The 6 is in the hundreds place.'),
 (r'4\text{ tens}=\blk',r'The value of the 4'),
 (r'648+100=\blk',r'Only the hundreds digit changes.')],['600','40','748'])
P(r'Write 351 in words.',r'three hundred \ifng{and }{}fifty-one',words(351)=='three hundred fifty-one')
P(r'Write seven hundred \ifng{and }{}twenty in digits.',r'720',words(720)=='seven hundred twenty')
P(r'Write 864 in expanded form.',r'$800+60+4$',800+60+4==864)
P(r'What is the value of the 9 in 195?',r'90',195//10%10*10==90)
P(r'What is the value of the 2 in 206?',r'200',206//100*100==200)
P(r'Write the next three numbers: 260, 270, 280, \ldots',r'290, 300, 310',[280+10*i for i in (1,2,3)]==[290,300,310])
P(r'Count back in 100s from 930 to 530.',r'930, 830, 730, 630, 530',list(range(930,529,-100))==[930,830,730,630,530])
P(r'Draw an arrow to show 45.\par\vspace{28pt}\hspace*{1em}\numline{0}{100}{10}',r'The arrow is halfway between 40 and 50.',(40+50)/2==45)
P(r'Find 10 more than 693.',r'703',693+10==703)
P(r'Find 10 less and 100 less than 814.',r'804 and 714',(814-10,814-100)==(804,714))
M(r'Grace wrote five hundred \ifng{and }{}eight in digits like this: \; 58. What went wrong? Write the correct number.',r'There are no tens, so a 0 must hold the tens place. The number is 508.',words(508)=='five hundred eight')
W(r'A weather balloon is 480 meters high. It goes up 100 meters. Then it comes down 10 meters. How high is it now?',r'570 meters',480+100-10==570)
W(r'The Great Pyramid in Egypt was about 147 meters tall when it was new. A hill is 100 meters higher. Write 147 in expanded form. Then find the height of the hill.',r'$100+40+7$; 247 meters',100+40+7==147 and 147+100==247)
X(r'Find 100 more than 457.',r'557',457+100==557)
X(r'What is the value of the 6 in 562?',r'60',562//10%10*10==60)
X(r'Write 709 in expanded form.',r'$700+9$',700+9==709)

T('00-03',split=3)
R(r'Look only at the last digit. \; Even: 0, 2, 4, 6, 8. \; Odd: 1, 3, 5, 7, 9.')
F(r'I am an odd number between 70 and 80. My digits add to 12. What number am I?',[
 (r'71,\;\blk,\;75,\;\blk,\;79',r'List the odd numbers. Add 2 each time.'),
 (r'7+\blk=12',r'The tens digit is 7.'),
 (r'\text{The number is }\blk.',r'The last digit is odd.')],['73','77','5','75'])
P(r'Draw a ring around each pair of dots. Is 9 odd or even?\par\vspace{7pt}\hspace*{1.9em}\begin{tikzpicture}[scale=.62]\foreach \x in {0,...,4}\fill[black!75] (\x,1) circle (.2);\foreach \x in {0,...,3}\fill[black!75] (\x,0) circle (.2);\end{tikzpicture}',r'odd; 4 pairs and 1 left over',divmod(9,2)==(4,1))
P(r'Is 27 odd or even?',r'odd',27%2==1)
P(r'Is 64 odd or even?',r'even',64%2==0)
P(r'Is 380 odd or even?',r'even',380%2==0)
P(r'Is 2,715 odd or even?',r'odd',2715%2==1)
P(r'Which numbers are even: \; 13, 26, 40, 57, 72, 91?',r'26, 40, 72',[i for i in (13,26,40,57,72,91) if i%2==0]==[26,40,72])
P(r'Write the even numbers between 31 and 40.',r'32, 34, 36, 38',[i for i in range(32,40) if i%2==0]==[32,34,36,38])
P(r'What is the next odd number after 75?',r'77',min(i for i in range(76,90) if i%2)==77)
P(r'What even number comes right before 100?',r'98',max(i for i in range(90,100) if i%2==0)==98)
P(r'I am odd. I am between 50 and 60. My digits add to 12. What number am I?',r'57',[i for i in range(51,60) if i%2 and i//10+i%10==12]==[57])
M(r'Leo says 364 is odd because it starts with 3. What went wrong? Write the correct answer.',r'Look at the last digit, not the first. The last digit is 4, so 364 is even.',364%2==0)
W(r'A lab feeds its fish on even dates. On which dates from March 9 to March 17 are the fish fed?',r'March 10, 12, 14 and 16',[i for i in range(9,18) if i%2==0]==[10,12,14,16])
W(r'A basket holds 37 socks. They are put in pairs. How many pairs are there? Is a sock left over?',r'18 pairs; yes, 1 sock is left over',divmod(37,2)==(18,1))
X(r'Is 518 odd or even?',r'even',518%2==0)
X(r'What is the next even number after 88?',r'90',88+2==90 and 90%2==0)
X(r'Write the odd numbers between 40 and 48.',r'41, 43, 45, 47',[i for i in range(41,48) if i%2]==[41,43,45,47])

T('00-04',split=3)
R(r"Adding and subtracting undo each other. The equals sign means ``is the same as.'' Both sides have the same value.")
F(r'Fill the box: \; $8+\square=5+9$',[
 (r'5+9=\blk',r'Work out the full side first.'),
 (r'14-8=\blk',r'Take away the part you know.'),
 (r'8+\blk=14',r'Check. Both sides are 14.')],['14','6','6'])
P(r'Fill the box: \; $3+\square=10$',r'7',10-3==7)
P(r'Fill the box: \; $20+\square=100$',r'80',100-20==80)
P(r'Add. Make ten first. \; $7+6$',r'13',7+3+3==7+6==13)
P(r'Subtract. Go back to ten first. \; $16-9$',r'7',16-6-3==16-9==7)
P(r'Add: \; $54+32$',r'86',54+32==86)
P(r'Subtract: \; $87-53$',r'34',87-53==34)
P(r'Write the four facts for 9, 4 and 13.',r'$9+4=13$, \; $4+9=13$, \; $13-4=9$, \; $13-9=4$',9+4==13 and 13-4==9)
P(r'Use $6+3=9$ to find $60+30$ and $90-60$.',r'90 and 30',(60+30,90-60)==(90,30))
P(r'Fill the box: \; $\square-5=8$',r'13',8+5==13)
P(r'Fill the box: \; $4+\square=9+6$',r'11',9+6-4==11)
M(r'Maya filled the box like this: \; $6+\boxed{10}=2+8$. What went wrong? Write the correct number.',r'10 is the value of the right side. The left side must also be 10, and $6+4=10$. The box is 4.',2+8-6==4 and 6+10!=2+8)
W(r'A science room has 48 magnets. One class takes 15. Another class takes 21. How many magnets are left?',r'12 magnets',48-15-21==12)
W(r'A nurse tells Omar to drink 10 cups of water today. Omar drank 3 cups in the morning and 4 at noon. How many more cups does Omar need?',r'3 cups',10-3-4==3)
X(r'Fill the box: \; $40+\square=100$',r'60',100-40==60)
X(r'Fill the box: \; $17=9+\square$',r'8',17-9==8)
X(r'Subtract: \; $96-42$',r'54',96-42==54)

T('00-05',split=3)
R(r'$3\times 4$ means 3 groups of 4. You can multiply in any order: $3\times 4=4\times 3$.')
F(r'Find $12\times 8$ by splitting 12.',[
 (r'12=10+\blk',r'Split 12.'),
 (r'10\times 8=\blk',r'Multiply the first part.'),
 (r'2\times 8=\blk',r'Multiply the second part.'),
 (r'80+16=\blk',r'Add.')],['2','80','16','96'])
P(r'Write $6+6+6+6$ as a multiplication. Find the answer.',r'$4\times 6=24$',6+6+6+6==4*6==24)
P(r'Write two multiplications for these dots.\par\vspace{4pt}\hspace*{1.9em}'+dots(3,5),r'$3\times 5=15$ and $5\times 3=15$',3*5==5*3==15)
P(r'Multiply: \; $8\times 6$',r'48',8*6==48)
P(r'Multiply: \; $7\times 9$',r'63',7*9==63)
P(r'Multiply: \; $12\times 0$',r'0',12*0==0)
P(r'Use $10\times 8=80$ to find $9\times 8$.',r'72',10*8-8==9*8==72)
P(r'Find $12\times 6$ by splitting 12.',r'$60+12=72$',10*6+2*6==12*6==72)
P(r'Fill the box: \; $\square\times 4=36$',r'9',Q(36,4)==9)
P(r'Fill the box: \; $7\times\square=77$',r'11',Q(77,7)==11)
P(r'Write the next three numbers: \; 9, 18, 27, \ldots',r'36, 45, 54',[9*i for i in range(1,7)]==[9,18,27,36,45,54])
M(r'Sam wrote $7\times 0=7$. What went wrong? Write the correct answer.',r'7 groups of 0 is nothing. Any number times 0 is 0. Sam used the rule for $7\times 1$. The answer is 0.',7*0==0)
W(r'Solar panels cover a roof in 6 rows. Each row has 11 panels. How many panels are there? The next roof has 1 row fewer. How many panels does it have?',r'66 panels; 55 panels',6*11==66 and 5*11==55)
W(r'A child takes 5 mL of medicine 2 times a day for 6 days. How many mL is that in all?',r'60 mL',5*2*6==60)
X(r'Multiply: \; $9\times 7$. Then multiply: \; $6\times 8$.',r'63 and 48',(9*7,6*8)==(63,48))
X(r'Fill the box: \; $\square\times 6=54$',r'9',Q(54,6)==9)
X(r'Write $3+3+3+3+3$ as a multiplication.',r'$5\times 3=15$',3+3+3+3+3==5*3==15)

T('00-06',split=3)
R(r'Division undoes multiplication. The remainder must be smaller than the divisor. \\ Check: \; quotient $\times$ divisor $+$ remainder $=$ dividend.')
F(r'Divide: \; $52\div 9$',[
 (r'5\times 9=\blk',r'$6\times 9=54$ is too big.'),
 (r'52-45=\blk',r'Subtract to find what is left.'),
 (r'\blk\text{ remainder }\blk',r'7 is less than 9.'),
 (r'5\times 9+7=\blk',r'Check.')],['45','7','5','7','52'])
P(r'Divide: \; $32\div 4$',r'8',divmod(32,4)==(8,0))
P(r'Divide: \; $54\div 6$',r'9',divmod(54,6)==(9,0))
P(r'How many groups of 7 are in 49?',r'7',Q(49,7)==7)
P(r'Divide: \; $26\div 3$',r'8 remainder 2',divmod(26,3)==(8,2))
P(r'Divide: \; $59\div 8$',r'7 remainder 3',divmod(59,8)==(7,3))
P(r'Divide: \; $44\div 9$',r'4 remainder 8',divmod(44,9)==(4,8))
P(r'Divide: \; $78\div 3$',r'26',divmod(78,3)==(26,0))
P(r'Divide: \; $85\div 5$',r'17',divmod(85,5)==(17,0))
P(r'Divide: \; $145\div 6$',r'24 remainder 1',divmod(145,6)==(24,1))
P(r'A number is divided by 6. The quotient is 9 and the remainder is 2. What is the number?',r'56',9*6+2==56)
M(r'Hana wrote $31\div 6=4$ remainder 7. What went wrong? Write the correct answer.',r'The remainder 7 is bigger than the divisor 6. One more group of 6 fits. The answer is 5 remainder 1.',divmod(31,6)==(5,1) and 7>6)
W(r'An elevator holds 8 people. 45 people want to go up. How many trips are needed?',r'6 trips (5 trips leave 5 people behind)',divmod(45,8)==(5,5) and math.ceil(45/8)==6)
W(r'A lab packs 100 test tubes in racks of 12. How many racks are full? How many test tubes are left over?',r'8 full racks; 4 left over',divmod(100,12)==(8,4))
X(r'Divide: \; $64\div 8$',r'8',divmod(64,8)==(8,0))
X(r'Divide: \; $39\div 5$',r'7 remainder 4',divmod(39,5)==(7,4))
X(r'Divide: \; $87\div 3$',r'29',divmod(87,3)==(29,0))

T('00-07',split=3)
R(r'Fraction of an amount: divide by the bottom number, then multiply by the top number.')
F(r'Find $\dfrac47$ of 28.',[
 (r'28\div\blk=4',r'Divide by the bottom number. One seventh is 4.'),
 (r'4\times\blk=\blk',r'Multiply by the top number.'),
 (r'\dfrac47\text{ of }28=\blk',r'4 of the 7 equal parts')],['7','4','16','16'])
P(r'Find a half of 26.',r'13',Q(26,2)==13)
P(r'Find a quarter of 32.',r'8',Q(32,4)==8)
P(r'What fraction is shaded?\par\vspace{5pt}\hspace*{1.9em}'+bar(8,3),r'$\dfrac38$',Q(3,8)==1-Q(5,8))
P(r'Find $\dfrac17$ of 35.',r'5',Q(1,7)*35==5)
P(r'Find $\dfrac29$ of 27.',r'6',Q(2,9)*27==6)
P(r'Find $\dfrac{7}{10}$ of 60.',r'42',Q(7,10)*60==42)
P(r'A quarter of a number is 9. What is the number?',r'36',Q(1,4)*36==9)
P(r'$\dfrac35$ of a number is 21. What is the number?',r'35',Q(3,5)*35==21)
P(r'Fill the box: \; $\dfrac13=\dfrac{\square}{12}$',r'4',Q(4,12)==Q(1,3))
P(r'Shade $\frac46$ of the bar. Then write an equal fraction with denominator 3.\par\vspace{5pt}\hspace*{1.9em}'+bar(6),r'4 parts shaded; $\frac23$',Q(4,6)==Q(2,3))
M(r'Kofi found $\frac34$ of 24 like this: \; $24\div 3=8$ and $8\times 4=32$. What went wrong? Write the correct answer.',r'Kofi divided by the top and multiplied by the bottom. Divide by 4, then multiply by 3: $6\times 3=18$.',Q(3,4)*24==18 and 24//3*4==32)
W(r'About $\frac35$ of the weight of an adult body is water. An adult weighs 70 kg. About how many kilograms of that is water?',r'about 42 kg',Q(3,5)*70==42)
W(r'A newborn baby sleeps for $\frac23$ of a day. How many hours is that? How many hours is the baby awake?',r'16 hours; 8 hours',Q(2,3)*24==16 and 24-16==8)
X(r'Find $\dfrac38$ of 32.',r'12',Q(3,8)*32==12)
X(r'Fill the box: \; $\dfrac14=\dfrac{\square}{20}$',r'5',Q(5,20)==Q(1,4))
X(r'Find a quarter of 44.',r'11',Q(44,4)==11)

T('00-08',split=3)
R(r'Read the hour from the short hand: the number it has passed. Then count in 5s to the long hand for the minutes.')
F(r'A class starts at 9:45 and lasts 35 minutes. When does it end?',[
 (r'60-45=\blk',r'Minutes to the next hour, 10:00'),
 (r'35-15=\blk',r'Minutes that are left'),
 (r'10{:}\blk',r'Count the 20 minutes on from 10:00.')],['15','20','20'])
P(r'What time is it?\quad '+clock(8,0),r'8:00 (8 o\textquoteright clock)','hand: read the clock drawn for 8:00')
P(r'What time is it?\quad '+clock(4,25),r'4:25','hand: read the clock drawn for 4:25; long hand on 5, 5 x 5 = 25')
P(r'Draw the hands for 6:15.\quad '+clock(),r'The short hand is a little past 6. The long hand is on 3.',Q(15,5)==3)
P(r'Write quarter to 8 in digits.',r'7:45',60-15==45)
P(r'Write 1:30 in words.',r'half past one',Q(30,60)==Q(1,2))
P(r'How many minutes are in 3 hours?',r'180 minutes',3*60==180)
P(r'How many days are in 6 weeks?',r'42 days',6*7==42)
P(r'A film starts at 10:40 and lasts 55 minutes. When does it end?',r'11:35',divmod(10*60+40+55,60)==(11,35))
P(r'How many days is it from May 8 to May 30?',r'22 days',(D(2025,5,30)-D(2025,5,8)).days==22)
P(r'What date is 12 days after November 24?',r'December 6',D(2025,11,24)+dt.timedelta(12)==D(2025,12,6))
M(r'A bus leaves at 2:45. The trip is 30 minutes. Zoe says it ends at 2:75. What went wrong? Write the correct time.',r'An hour has only 60 minutes. 15 minutes make 3:00, and 15 minutes are left. The time is 3:15.',divmod(2*60+45+30,60)==(3,15))
W(r'A patient takes a pill every 8 hours. The first pill is at 6:00 in the morning. When are the next two pills?',r'2:00 in the afternoon and 10:00 at night',(6+8,6+16)==(12+2,12+10))
W(r'The International Space Station goes around Earth in about 90 minutes. How many times does it go around in 3 hours? In 24 hours?',r'2 times; 16 times',3*60//90==2 and Q(24*60,90)==16)
X(r'Write half past 4 in digits.',r'4:30',Q(60,2)==30)
X(r'How many days are in 9 weeks?',r'63 days',9*7==63)
X(r'Today is Tuesday. What day is it 9 days from today?',r'Thursday','Mon Tue Wed Thu Fri Sat Sun'.split()[(1+9)%7]=='Thu')

T('00-09',split=3)
R(r'Total cost: add the prices. \; Change $=$ money given $-$ total cost. \; Write the money sign with every answer.')
F(ng(r'Femi buys bread for \naira 650 and milk for \naira 300. Femi pays with a \naira 1,000 note. Find the change.',r'Femi buys bread for \$4 and milk for \$3. Femi pays with a \$10 bill. Find the change.'),[
 (r'\ifng{\naira 650+\naira 300=\naira\,}{\$4+\$3=\$\,}\blk',r'Find the total cost first.'),
 (r'\ifng{\naira 1{,}000-\naira 950=\naira\,}{\$10-\$7=\$\,}\blk',r'Money given minus the total cost'),
 (r'\ifng{950}{7}+\blk=\ifng{1{,}000}{10}',r'Check: count on.')],[ng('950','7'),ng('50','3'),ng('50','3')])
P(ng(r'A pen costs \naira 150. A ruler costs \naira 200. Find the total cost.',r'A pen costs \$2. A ruler costs \$5. Find the total cost.'),ng(r'\naira 350',r'\$7'),(150+200,2+5)==(350,7))
P(ng(r'A snack costs \naira 380. Uche pays with a \naira 500 note. Find the change.',r'A snack costs \$13. Uche pays with a \$20 bill. Find the change.'),ng(r'\naira 120',r'\$7'),(500-380,20-13)==(120,7))
P(ng(r'One orange costs \naira 80. Find the cost of 5 oranges.',r'One cap costs \$8. Find the cost of 5 caps.'),ng(r'\naira 400',r'\$40'),(5*80,5*8)==(400,40))
P(ng(r'How many \naira 50 notes make \naira 500?',r'How many dimes make \$2?'),ng(r'10',r'20'),(Q(500,50),Q(200,10))==(10,20))
P(ng(r'Find the value of three \naira 200 notes, one \naira 50 note and two \naira 10 notes.',r'Find the value of 2 quarters, 3 dimes and 1 nickel.'),ng(r'\naira 670',r'85 cents'),(3*200+50+2*10,2*25+3*10+5)==(670,85))
def greedy(v,C):
    o=[]
    for k in C:
        while v>=k: o.append(k); v-=k
    return o
P(ng(r'Make \naira 270 with the fewest notes.',r'Make 65 cents with the fewest coins. Use quarters, dimes and nickels.'),ng(r'$\naira 200+\naira 50+\naira 20$',r'2 quarters, 1 dime and 1 nickel'),greedy(270,[200,100,50,20,10,5])==[200,50,20] and greedy(65,[25,10,5])==[25,25,10,5])
P(ng(r'Change \naira 7.35 to kobo.',r'Change \$7.35 to cents.'),ng(r'735 kobo',r'735 cents'),Q('7.35')*100==735)
P(r'Change 460 pence to pounds.',r'\pounds4.60',Q(460,100)==Q('4.60'))
P(r'Write 6 euros and 8 cents with the euro sign.',r'\texteuro6.08',6+Q(8,100)==Q('6.08'))
P(ng(r'Bisi buys 3 pens at \naira 250 each and pays with a \naira 1,000 note. Find the change.',r'Bisi buys 3 pens at \$4 each and pays with a \$20 bill. Find the change.'),ng(r'\naira 250',r'\$8'),(1000-3*250,20-3*4)==(250,8))
M(r'Ben wrote \pounds2.05 $=$ 25 pence. What went wrong? Write the correct answer.',r'Each pound is 100 pence, so 2 pounds are 200 pence. $200+5=205$ pence.',Q('2.05')*100==205)
W(ng(r'A bicycle costs \naira 90,000. Tola saves \naira 15,000 each month. How many months does Tola need?',r'A bicycle costs \$180. Tola saves \$30 each month. How many months does Tola need?'),r'6 months',Q(90000,15000)==Q(180,30)==6)
W(r'Before 1971 a British pound was 20 shillings. A shilling was 12 pence. How many pence were in one pound? How many are in one pound now?',r'240 pence; 100 pence',20*12==240)
X(r'Change \$5.09 to cents.',r'509 cents',Q('5.09')*100==509)
X(ng(r'Rice costs \naira 700. You pay \naira 1,000. Find the change.',r'A book costs \$14. You pay \$20. Find the change.'),ng(r'\naira 300',r'\$6'),(1000-700,20-14)==(300,6))
X(r'One pen costs 25 rupees. Find the cost of 6 pens.',r'150 rupees',6*25==150)
