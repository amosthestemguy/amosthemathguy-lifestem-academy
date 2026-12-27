from api import *

# ---------- figures and helpers ----------
def line(a,b,st,lab,w=6.4,dots=()):
    "number line from a to b, a tick every st, labels at lab, dots = [(value, label)]"
    p=lambda v:w*(v-a)/(b-a); s=r'\begin{tikzpicture}[font=\footnotesize]\draw[thick,<->,>=Stealth] (-.35,0)--(%.3f,0);'%(w+.35)
    v=a
    while v<=b:
        s+=(r'\draw[thick] (%.3f,.13)--(%.3f,-.13) node[below]{$%s$};'%(p(v),p(v),f'{v:,}'.replace(',','{,}')) if v in lab else r'\draw (%.3f,.08)--(%.3f,-.08);'%(p(v),p(v))); v+=st
    for v,l in dots: s+=r'\fill (%.3f,0) circle (.1);\node[above] at (%.3f,.12) {%s};'%(p(v),p(v),l)
    return s+r'\end{tikzpicture}'
def pairs(n):
    s=r'\begin{tikzpicture}[x=.55cm,y=.55cm]'
    for i in range(n//2): s+=r'\draw[rounded corners=3pt] (%.2f,-1.45) rectangle ++(.9,1.9);\fill[black!30,draw=black] (%.2f,0) circle (.33) (%.2f,-1) circle (.33);'%(i*1.15-.45,i*1.15,i*1.15)
    if n%2: s+=r'\fill[black!30,draw=black] (%.2f,0) circle (.33);'%(n//2*1.15)
    return s+r'\end{tikzpicture}'
def chart(groups,digits):
    "groups = [(name, how many places)], digits = '' for an empty chart"
    c=.66; s=r'\begin{tikzpicture}[x=%scm,y=.55cm,font=\small]'%c; i=0
    for nm,k in groups:
        s+=r'\draw[fill=black!15] (%d,1) rectangle (%d,2);\node[font=\sffamily\scriptsize\bfseries] at (%.1f,1.5) {%s};'%(i,i+k,i+k/2,nm)
        for j in range(k): s+=r'\draw (%d,0) rectangle ++(1,1);\node[font=\sffamily\scriptsize] at (%.1f,.5) {%s};\draw (%d,-1.4) rectangle ++(1,1.4);\node[font=\large] at (%.1f,-.7) {%s};'%(i+j,i+j+.5,'HTO'[3-k+j],i+j,i+j+.5,digits[i+j] if digits else '')
        i+=k
    return s+r'\end{tikzpicture}'
W1='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(); W10='- - twenty thirty forty fifty sixty seventy eighty ninety'.split()
def words(n):
    def g(n):
        o=[]
        if n>=100: o.append(W1[n//100]+' hundred'); n%=100
        if n>=20: o.append(W10[n//10]+('-'+W1[n%10] if n%10 else ''))
        elif n: o.append(W1[n])
        return ' '.join(o)
    if n==0: return 'zero'
    o=[]
    for u,nm in ((10**9,' billion'),(10**6,' million'),(1000,' thousand'),(1,'')):
        if n//u: o.append(g(n//u)+nm); n%=u
    return ', '.join(o)
def roman(n):
    s=''
    for v,r in ((1000,'M'),(900,'CM'),(500,'D'),(400,'CD'),(100,'C'),(90,'XC'),(50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')):
        while n>=v: s+=r; n-=v
    return s
def near_to(n,p): return (n+p//2)//p*p   # round to the nearest p, halves up
B3=r'\blk,\;\blk,\;\blk'

T('01-01')
R(r'The left digit counts tens. The right digit counts ones. To compare two numbers, look at the tens first.')
F(r'What number is this? \; \raisebox{-.5cm}{\blocks{0}{5}{4}}', [
 (r'\blk\text{ tens and }\blk\text{ ones}', r'Count the rods. Then count the small blocks.'),
 (r'50+4=\blk', r'5 tens are 50.'),
 (r'\text{fifty-}\blkl', r'Write it in words.')], ['5','4','54','four'])
P(r'What number is this?\\[5pt]\blocks{0}{7}{2}', r'72', 7*10+2==72)
P(r'Circle groups of ten.\\[5pt]\cnt{26}{9}{black!20}\\[6pt]\blk\ tens and \blk\ ones make \blk', r'2 tens and 6 ones make 26', divmod(26,10)==(2,6))
P(r'Write 38 in words.\\[16pt]\blkl\,\blkl', r'thirty-eight', words(38)=='thirty-eight')
P(r'Write seventy-five in digits.', r'75', words(75)=='seventy-five')
P(r'Count on: 68, 69, '+B3, r'70, 71, 72', [69+i for i in (1,2,3)]==[70,71,72])
P(r'Count back: 32, 31, '+B3, r'30, 29, 28', [31-i for i in (1,2,3)]==[30,29,28])
P(r'Write $<$ or $>$ in the box.\\[6pt](a) 37 \blk\ 73 \qquad (b) 86 \blk\ 84', r'(a) $<$ \; (b) $>$', 37<73 and 86>84)
P(r'Write in order, smallest first:\\[3pt]48, 84, 40, 80', r'40, 48, 80, 84', sorted([48,84,40,80])==[40,48,80,84])
M(r'Sade wrote fifty-eight like this: \; 508. What went wrong? Write the number.', r'50 and 8 are put together as 5 tens and 8 ones. 508 is five hundred eight. The number is 58.', words(58)=='fifty-eight' and words(508)=='five hundred eight')
W(r'A strip has 10 tablets. A nurse has 6 full strips and 4 more tablets. How many tablets is that? Another nurse has 59 tablets. Who has more?', r'64 tablets. The first nurse has more: $64>59$', 6*10+4==64 and 64>59)
W(r'Kemi is 2nd in a race. Two runners come in after her. Then Musa comes in. Which position is Musa in?', r'5th', 2+2+1==5)
X(r'Write 67 in words.', r'sixty-seven', words(67)=='sixty-seven')
X(r'Count back: 71, 70, \blk, \blk', r'69, 68', (70-1,70-2)==(69,68))
X(r'Write in order, smallest first: 39, 93, 33.', r'33, 39, 93', sorted([39,93,33])==[33,39,93])

T('01-02')
R(r'Look at the \textbf{last} digit. 0, 2, 4, 6, 8: even. \; 1, 3, 5, 7, 9: odd.')
F(r'Is 13 odd or even? \; \raisebox{-.4cm}{'+pairs(13)+'}', [
 (r'\blk\text{ pairs}', r'Count the pairs.'),
 (r'\blk\text{ left over}', r'One counter has no partner.'),
 (r'\text{13 is }\blkl', r'One left over means odd.')], ['6','1','odd'])
P(r'Circle pairs. How many counters? Odd or even?\\[5pt]\cnt{16}{6}{black!20}', r'16, even', 16%2==0)
P(r'Draw 11 circles in pairs. Is 11 odd or even?', r'odd: 5 pairs and 1 left over', divmod(11,2)==(5,1))
P(r'Circle the even numbers.\\[8pt]18 \quad 25 \quad 30 \quad 47 \quad 52', r'18, 30, 52', [n for n in (18,25,30,47,52) if n%2==0]==[18,30,52])
P(r'Circle the odd numbers.\\[8pt]213 \quad 340 \quad 576 \quad 689 \quad 701', r'213, 689, 701', [n for n in (213,340,576,689,701) if n%2]==[213,689,701])
P(r'Write the even numbers between 43 and 53.', r'44, 46, 48, 50, 52', [n for n in range(44,53) if n%2==0]==[44,46,48,50,52])
P(r'What is the next odd number after 79?', r'81', min(n for n in range(80,90) if n%2)==81)
P(r'Is $13+15$ odd or even? Decide first. Then add.', r'even, 28', 13+15==28 and 28%2==0)
P(r'I am odd. I am between 50 and 60. My digits add up to 12. What number am I?', r'57', [n for n in range(51,60) if n%2 and sum(map(int,str(n)))==12]==[57])
M(r'Bayo says, “74 is odd, because 7 is odd.” What went wrong? Is 74 odd or even?', r'Bayo looked at the first digit. Look at the last digit, 4. 74 is even.', 74%2==0)
W(r'A coach has 22 players. Can the coach make two equal teams? How many players are in each?', r'Yes, 22 is even. 11 players in each team.', 22%2==0 and 22//2==11)
W(r'A clinic sees even card numbers on Monday and odd card numbers on Tuesday. Which of these come on Tuesday: 108, 215, 330, 471?', r'215 and 471', [n for n in (108,215,330,471) if n%2]==[215,471])
X(r'Is 376 odd or even?', r'even', 376%2==0)
X(r'Write the odd numbers between 70 and 80.', r'71, 73, 75, 77, 79', [n for n in range(71,80) if n%2]==[71,73,75,77,79])
X(r'Is $19+6$ odd or even?', r'odd (25)', (19+6)%2==1 and 19+6==25)

T('01-03')
R(r'The places are hundreds, tens and ones. A zero keeps an empty place.')
F(r'What number is this? \; \raisebox{-.5cm}{\blocks{2}{3}{6}}', [
 (r'\text{2 hundreds, }\blk\text{ tens, }\blk\text{ ones}', r'Count each kind of block.'),
 (r'200+\blk+6=\blk', r'Write the value of each digit. Then write the number.'),
 (r'\text{10 more is }\blk', r'The tens digit goes up by 1.')], ['3','6','30','236','246'])
P(r'What number is this?\\[5pt]\blocks{1}{5}{2}', r'152', 100+5*10+2==152)
P(r'Write five hundred eight in the chart.\\[5pt]\pvchart{H,T,O}{~,~,~}', r'5, 0, 8', words(508)=='five hundred eight')
P(r'Write 419 in words.\writelines{2}', r'four hundred nineteen', words(419)=='four hundred nineteen')
P(r'Write in expanded form.\\[6pt]$734=\blk+\blk+\blk$', r'$700+30+4$', 700+30+4==734)
P(r'What is the 6 worth?\\[6pt](a) 164 \qquad (b) 639', r'(a) 60 \; (b) 600', 164//10%10==6 and 639//100==6)
P(r'Count on in tens:\\[6pt]270, 280, '+B3, r'290, 300, 310', [280+10*i for i in (1,2,3)]==[290,300,310])
P(r'What number is at A? Draw a dot on 530.\\[5pt]'+line(500,600,10,(500,550,600),dots=[(570,'A')]), r'A is 570. 530 is 3 marks after 500.', 500+7*10==570 and 500+3*10==530)
P(r'Start at 625. Fill in the boxes.\\[6pt]10 more \blk\quad 10 less \blk\\[8pt]100 more \blk\quad 100 less \blk', r'635, 615, 725, 525', (625+10,625-10,625+100,625-100)==(635,615,725,525))
M(r'A number has 3 hundreds and 8 ones. Dayo wrote 38. What went wrong? Write the number.', r'There are no tens, so a 0 must keep the tens place. The number is 308.', 3*100+0*10+8==308)
W(r'The water in a tank is halfway between the 400 liter mark and the 500 liter mark. How much water is in the tank?', r'450 liters', Q(400+500,2)==450)
W(r'Shelf 3 of a library holds books 300 to 399. Shelf 4 holds 400 to 499, and so on. On which shelf is book 627? Book 590?', r'shelf 6; shelf 5', (627//100,590//100)==(6,5))
X(r'Write 640 in expanded form.', r'$600+40$', 600+40==640)
X(r'Find 10 more than 298.', r'308', 298+10==308)
X(r'Write eight hundred three in digits.', r'803', words(803)=='eight hundred three')

T('01-04')
R(r'Each place is worth 10 times the place on its right. The value is the digit times its place.')
F(r'What is the value of the 7? \\[4pt]\hspace*{1em}'+chart([('M',1),('Thousands',3),('Ones',3)],'4738052'), [
 (r'\text{hundred }\blkl', r'Name the place of the 7.'),
 (r'7\times 100{,}000=\blkl', r'Digit times place'),
 (r'\text{The 5 is worth }\blk', r'It is in the tens place.')], ['thousands','700,000','50'])
P(r'What is the value of the 6?\\[5pt]'+chart([('Thousands',2),('Ones',3)],'36914'), r'6,000', 36914//1000%10==6)
P(r'Write 5,207,630 in the chart. What is the 2 worth?\\[5pt]'+chart([('M',1),('Thousands',3),('Ones',3)],''), r'200,000', 5207630//100000%10==2)
P(r'What is the place of the 9 in 93,406?', r'ten thousands', 93406//10000==9)
P(r'What is the value of the 3 in 83,250,000?', r'3,000,000', 83250000//10**6%10==3)
P(r'Write 6,084 in expanded form.', r'$6{,}000+80+4$', 6000+80+4==6084)
P(r'Write as one number:\\[3pt]$500{,}000+20{,}000+700+6$', r'520,706', 500000+20000+700+6==520706)
P(r'In 4,040 the first 4 is worth how many times the second 4?', r'100 times', Q(4000,40)==100)
P(r'Look at 5,061,320. Add the value of the 5 and the value of the 3.', r'5,000,300', 5061320//10**6==5 and 5061320//100%10==3 and 5*10**6+3*100==5000300)
M(r'What is the value of the 7 in 27,450? Femi wrote: thousands. What went wrong? Write the value.', r'“Thousands” is the place. The value is $7\times 1{,}000=7{,}000$.', 27450//1000%10==7 and 7*1000==7000)
W(r'The distance around the Earth at the equator is about 40,075 km. What is the value of the 4? Of the 7?', r'40,000 and 70', 40075//10000==4 and 40075//10%10==7)
W(r'A bank ties 100 notes of {\naira}1,000 in one bundle. How much is one bundle worth? How much are 10 bundles worth?', r'{\naira}100,000 and {\naira}1,000,000', 100*1000==100000 and 10*100*1000==1000000)
X(r'What is the value of the 4 in 340,900?', r'40,000', 340900//10000%10==4)
X(r'Write 70,206 in expanded form.', r'$70{,}000+200+6$', 70000+200+6==70206)
X(r'How many tens make 1,000?', r'100', Q(1000,10)==100)

T('01-05')
R(r'Read three digits as a small number. Then say the name of the group: million, thousand.')
F(r'Write 6,015,340 in words.', [
 (r'6\to\text{six }\blkl', r'First group'),
 (r'015\to\text{fifteen }\blkl', r'Second group. The 0 keeps a place.'),
 (r'340\to\text{three hundred }\blkl', r'Last group. Do not say its name.')], ['million','thousand','forty'])
P(r'Write 47,600 in words.\writelines{3}', r'forty-seven thousand, six hundred', words(47600)=='forty-seven thousand, six hundred')
P(r'Write 2,300,018 in words.\writelines{3}', r'two million, three hundred thousand, eighteen', words(2300018)=='two million, three hundred thousand, eighteen')
P(r'Write in the chart: five hundred two thousand, eighty.\\[5pt]'+chart([('Thousands',3),('Ones',3)],''), r'502,080', words(502080)=='five hundred two thousand, eighty')
P(r'Write in the chart: nine million, six thousand, four hundred.\\[5pt]'+chart([('M',1),('Thousands',3),('Ones',3)],''), r'9,006,400', words(9006400)=='nine million, six thousand, four hundred')
P(r'Write $<$ or $>$ in the box.\\[6pt](a) 78,305 \blk\ 78,350\\[8pt](b) 100,010 \blk\ 98,765', r'(a) $<$ \; (b) $>$', 78305<78350 and 100010>98765)
P(r'Write in order, smallest first:\\[3pt]604,100; 64,900; 640,010', r'64,900; 604,100; 640,010', sorted([604100,64900,640010])==[64900,604100,640010])
P(r'(a) What is 1 more than 49,999?\\[26pt](b) What is 1 less than 70,000?', r'(a) 50,000 \; (b) 69,999', 49999+1==50000 and 70000-1==69999)
P(r'A town has 150,000 people. It grows by 4,000 people each year. How many people will it have in 3 years?', r'162,000 people', 150000+3*4000==162000)
M(r'Ngozi wrote four million, thirty thousand as 4,300,000. What went wrong? Write the number.', r'Thirty thousand needs three digits: 030. The number is 4,030,000.', words(4030000)=='four million, thirty thousand')
W(r'The Sun is about 149,600,000 km from the Earth. Write this number in words.\writelines{3}', r'one hundred forty-nine million, six hundred thousand', words(149600000)=='one hundred forty-nine million, six hundred thousand')
W(r'Mrs. Bello sends {\naira}1,205,000 to a builder. Write the amount in words.\writelines{3}', r'one million, two hundred five thousand naira', words(1205000)=='one million, two hundred five thousand')
X(r'Write 80,045 in words.', r'eighty thousand, forty-five', words(80045)=='eighty thousand, forty-five')
X(r'What is 1 less than 500,000?', r'499,999', 500000-1==499999)
X(r'Write six million, nine thousand in digits.', r'6,009,000', words(6009000)=='six million, nine thousand')

T('01-06')
R(r'Look at the digit on the \textbf{right} of the place. 0 to 4: round down. 5 to 9: round up.')
F(r'Round 374 to the nearest hundred. \; \raisebox{-.3cm}{'+line(300,400,10,(300,350,400),w=6)+'}', [
 (r'\text{between 300 and }\blk', r'Find the hundreds on each side.'),
 (r'\text{The tens digit is }\blk', r'Look on the right of the hundreds.'),
 (r'374\approx\blk', r'7 is 5 or more. Round up.')], ['400','7','400'])
P(r'Draw a dot on 26. Round 26 to the nearest ten.\\[5pt]'+line(20,30,1,(20,25,30)), r'30', near_to(26,10)==30)
P(r'Draw a dot on 540. Round 540 to the nearest hundred.\\[5pt]'+line(500,600,10,(500,550,600)), r'500', near_to(540,100)==500)
P(r'Round to the nearest ten.\\[6pt](a) 64 \qquad (b) 135', r'(a) 60 \; (b) 140', (near_to(64,10),near_to(135,10))==(60,140))
P(r'Round to the nearest hundred.\\[6pt](a) 718 \qquad (b) 2,850', r'(a) 700 \; (b) 2,900', (near_to(718,100),near_to(2850,100))==(700,2900))
P(r'Round to the nearest thousand.\\[6pt](a) 5,362 \qquad (b) 19,700', r'(a) 5,000 \; (b) 20,000', (near_to(5362,1000),near_to(19700,1000))==(5000,20000))
P(r'Round 3,508,000 to the nearest million.', r'4,000,000', near_to(3508000,10**6)==4000000)
P(r'Round each number to the nearest ten. Then estimate $48+71$.\\[8pt]$\blk+\blk=\blk$', r'$50+70=120$', near_to(48,10)+near_to(71,10)==120)
P(r'A whole number is 40 to the nearest ten. What is the smallest it can be? The greatest?', r'35 and 44', [n for n in range(100) if near_to(n,10)==40][::9]==[35,44])
M(r'Chike rounded 3,472 to the nearest thousand. First Chike wrote 3,500. Then Chike wrote 4,000. What went wrong? Write the correct answer.', r'Round one time only. The hundreds digit is 4, so round down: 3,000.', near_to(3472,1000)==3000)
W(r'The River Niger is about 4,180 km long. Round this to the nearest hundred and to the nearest thousand.', r'4,200 km and 4,000 km', (near_to(4180,100),near_to(4180,1000))==(4200,4000))
W(r'23,846 people watch a football match. A newspaper rounds the number to the nearest thousand. What does it print?', r'24,000', near_to(23846,1000)==24000)
X(r'Round 85 to the nearest ten.', r'90', near_to(85,10)==90)
X(r'Round 6,349 to the nearest hundred.', r'6,300', near_to(6349,100)==6300)
X(r'Round to the nearest ten. Then estimate $28+43$.', r'$30+40=70$', near_to(28,10)+near_to(43,10)==70)

T('01-07')
R(r'I = 1, \; V = 5, \; X = 10, \; L = 50, \; C = 100, \; D = 500, \; M = 1,000.\newline Small after big: add. Small before big: take away.')
F(r'What number is LXIX?', [
 (r'\text{LX}=50+10=\blk', r'X comes after L. Add.'),
 (r'\text{IX}=10-1=\blk', r'I comes before X. Take away.'),
 (r'60+9=\blk', r'Add the two parts.')], ['60','9','69'])
P(r'What number is it?\\[6pt](a) XVII \qquad (b) XXXVI', r'(a) 17 \; (b) 36', (roman(17),roman(36))==('XVII','XXXVI'))
P(r'What number is it?\\[6pt](a) XLII \qquad (b) XCI', r'(a) 42 \; (b) 91', (roman(42),roman(91))==('XLII','XCI'))
P(r'Write the three missing numerals on the clock.\\[5pt]\begin{tikzpicture}\draw[very thick] (0,0) circle (1.45);\foreach \h/\r in {1/I,2/II,3/III,5/V,6/VI,7/VII,9/IX,10/X,12/XII}\node[font=\small] at ({90-30*\h}:1.17) {\r};\foreach \h in {4,8,11}\node[draw,inner sep=0pt,minimum width=.55cm,minimum height=.42cm,fill=white] at ({90-30*\h}:1.17) {};\fill (0,0) circle (.05);\end{tikzpicture}', r'IV, VIII, XI', [roman(n) for n in (4,8,11)]==['IV','VIII','XI'])
P(r'Write 26 in Roman numerals.', r'XXVI', roman(26)=='XXVI')
P(r'Write 59 in Roman numerals.', r'LIX', roman(59)=='LIX')
P(r'Write 248 in Roman numerals.', r'CCXLVIII', roman(248)=='CCXLVIII')
P(r'Write 2019 in Roman numerals.', r'MMXIX', roman(2019)=='MMXIX')
P(r'Find XV $+$ XXIX. Write the answer in Roman numerals.', r'$15+29=44$, XLIV', roman(15)=='XV' and roman(29)=='XXIX' and roman(15+29)=='XLIV')
M(r'Halima wrote 9 as VIIII and 40 as XXXX. What went wrong? Write both numbers correctly.', r'Never write the same letter four times in a row. 9 is IX and 40 is XL.', (roman(9),roman(40))==('IX','XL'))
W(r'The 2024 Olympic Games in Paris were the Games of the XXXIII Olympiad. What number is XXXIII?', r'33', roman(33)=='XXXIII')
W(r'Nigeria became a republic in the year MCMLXIII. Write this year in digits.', r'1963', roman(1963)=='MCMLXIII')
X(r'What number is LXXIV?', r'74', roman(74)=='LXXIV')
X(r'Write 88 in Roman numerals.', r'LXXXVIII', roman(88)=='LXXXVIII')
X(r'What number is CDX?', r'410', roman(410)=='CDX')
