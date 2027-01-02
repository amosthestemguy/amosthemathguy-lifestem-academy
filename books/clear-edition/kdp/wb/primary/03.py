from api import *

# ---------- figures and helpers ----------
def line(a,b,st,lab,w=6.4):
    p=lambda v:w*(v-a)/(b-a); s=r'\begin{tikzpicture}[font=\footnotesize]\draw[thick,<->,>=Stealth] (-.35,0)--(%.3f,0);'%(w+.35)
    for v in range(a,b+1,st): s+=(r'\draw[thick] (%.3f,.13)--(%.3f,-.13) node[below]{$%s$};'%(p(v),p(v),v) if v in lab else r'\draw (%.3f,.08)--(%.3f,-.08);'%(p(v),p(v)))
    return s+r'\end{tikzpicture}'
def times(a,b,boxes=True):
    "a x b in columns; boxes for the answer when b has one digit"
    t=str(a*b); a=str(a); b=str(b); n=max(len(t),len(a)) if len(b)==1 else len(t); c=.62
    s=r'\begin{tikzpicture}[x=%scm,y=.62cm,font=\large,baseline=(current bounding box.north)]'%c
    for v,y in ((a,0),(b,-1)): s+=''.join(r'\node at (%d,%d) {%s};'%(n-len(v)+i,y,d) for i,d in enumerate(v))
    s+=r'\node at (%d,-1) {$\times$};\draw[thick] (-.6,-1.55)--(%.2f,-1.55);'%(n-max(len(a),len(b))-1,n-.4)
    if len(b)==1 and boxes: s+=''.join(r'\draw (%.2f,-2.7) rectangle ++(.84,1);'%(n-len(t)+i-.42) for i in range(len(t)))
    return s+r'\end{tikzpicture}'
def longdiv(n,d):
    n=str(n); w=.62
    s=r'\begin{tikzpicture}[x=%scm,y=.62cm,font=\large,baseline=(current bounding box.north)]\node[anchor=east] at (-.45,0) {%s};\draw[thick] (-.55,-.45) to[bend right=25] (-.55,.5)--(%.2f,.5);'%(w,d,len(n)-.4)
    return s+''.join(r'\node at (%d,0) {%s};'%(i,c) for i,c in enumerate(n))+r'\end{tikzpicture}'
def units(rows,u,extra=''):
    "rows=[(name, how many units, label in the first unit)], u=cm per unit"
    s=r'\begin{tikzpicture}[font=\small]'
    for j,(nm,k,lb) in enumerate(rows):
        s+=r'\node[left] at (0,%.2f) {%s};'%(-.85*j+.3,nm)
        for i in range(k): s+=r'\draw[thick,fill=black!%d] (%.3f,%.2f) rectangle ++(%.3f,.6) node[midway] {%s};'%(5+15*(j%2),i*u,-.85*j,u,lb if i==0 or lb!='?' else '')
    return s+extra+r'\end{tikzpicture}'
def brace(x,y0,y1,t): return r'\draw[decorate,decoration={brace,amplitude=5pt}] (%.2f,%.2f)--(%.2f,%.2f) node[midway,right=6pt] {%s};'%(x,y0,x,y1,t)
def area(tens,ones,rows,u=.13):
    "box split into rows x tens and rows x ones"
    a,b,h=tens*u,ones*u,.9
    return r'\begin{tikzpicture}[font=\small]\draw[thick,fill=black!12] (0,0) rectangle (%.2f,%.2f);\draw[thick] (%.2f,0) rectangle (%.2f,%.2f);\node[above] at (%.2f,%.2f) {%d};\node[above] at (%.2f,%.2f) {%d};\node[left] at (0,%.2f) {%d};\end{tikzpicture}'%(a,h,a,a+b,h,a/2,h,tens,a+b/2,h,ones,h/2,rows)
def grid4(t1,o1,t2,o2):
    "area model for two-digit x two-digit, not to scale on purpose: boxes to write in"
    return r'\begin{tikzpicture}[font=\small]\draw[thick] (0,0) rectangle (4.2,2.2) (2.8,0)--(2.8,2.2) (0,.8)--(4.2,.8);\node[above] at (1.4,2.2) {%d};\node[above] at (3.5,2.2) {%d};\node[left] at (0,1.5) {%d};\node[left] at (0,.4) {%d};\end{tikzpicture}'%(t1,o1,t2,o2)

T('03-01')
R(r'groups $\times$ number in each group $=$ total. \; Turn an array and the total stays the same.')
F(r'How many counters? \; \raisebox{-.2cm}{\groups{4}{6}{black!25}}', [
 (r'\text{There are }\blk\text{ groups.}', r'Count the boxes.'),
 (r'\text{There are }\blk\text{ in each group.}', r'Count one box.'),
 (r'4\times 6=\blk', r'Count in sixes: 6, 12, 18, 24.')], ['4','6','24'])
P(r'Write a multiplication. Find the total.\\[6pt]\groups{5}{4}{black!25}', r'$5\times 4=20$', 5*4==20)
P(r'How many counters? Write two multiplications for this array.\\[6pt]\arr{4}{8}{black!25}', r'$4\times 8=32$, $8\times 4=32$', 4*8==8*4==32)
P(r'Write $7+7+7$ as a multiplication. Find the product.', r'$3\times 7=21$', 7+7+7==3*7==21)
P(r'Draw an array for $3\times 5$. Find the total.', r'3 rows of 5; 15', 3*5==15)
P(r'Draw 5 jumps of 2. Start at 0. Where do you land?\\[24pt]'+line(0,12,1,range(0,13,2)), r'10', 5*2==10)
P(r'$4\times 9=9\times\blk$', r'4', 4*9==9*4)
P(r'There are 8 tables. Each table has 4 legs. How many legs?', r'32 legs', 8*4==32)
P(r'A sweet costs {\naira}50. How much do 6 sweets cost?', r'{\naira}300', 6*50==300)
M(r'There are 3 bags with 4 mangoes in each. Bala wrote $3+4=7$ mangoes. What went wrong? Write the correct answer.', r'These are equal groups, so multiply: $4+4+4=3\times 4=12$ mangoes.', 4+4+4==3*4==12)
W(r'A spider has 8 legs. How many legs do 3 spiders have?', r'24 legs', 3*8==24)
W(r'An egg crate has 5 rows of 6 eggs. How many eggs does it hold?', r'30 eggs', 5*6==30)
X(r'Write $9+9+9$ as a multiplication. Find the product.', r'$3\times 9=27$', 3*9==27)
X(r'A car has 5 seats. How many seats do 4 cars have?', r'20 seats', 4*5==20)
X(r'Find $2\times 8$.', r'16', 2*8==16)

T('03-02')
R(r'If you forget a fact, start from a fact you know. Then add a row or take away a row.')
F(r'Find $9\times 8$ from $10\times 8$.', [
 (r'10\times 8=\blk', r'Start with ten rows of 8.'),
 (r'80-\blk=72', r'Take away one row of 8.'),
 (r'9\times 8=\blk', r'Nine rows are left.')], ['80','8','72'])
P(r'Find $6\times 6$ from this picture.\\[6pt]\arr{5}{6}{black!45}\\[-2pt]\arr{1}{6}{white}\\[6pt]$30+\blk=\blk$', r'$30+6=36$', 5*6+6==6*6==36)
P(r'Count in sevens:\\[6pt]7, 14, \blk,\;\blk,\;\blk', r'21, 28, 35', [7*i for i in (3,4,5)]==[21,28,35])
P(r'(a) $4\times 7$ \qquad (b) $6\times 3$', r'(a) 28 \; (b) 18', (4*7,6*3)==(28,18))
P(r'(a) $8\times 6$ \qquad (b) $9\times 9$', r'(a) 48 \; (b) 81', (8*6,9*9)==(48,81))
P(r'(a) $12\times 5$ \qquad (b) $11\times 9$', r'(a) 60 \; (b) 99', (12*5,11*9)==(60,99))
P(r'(a) $1\times 12$ \qquad (b) $0\times 9$', r'(a) 12 \; (b) 0', (1*12,0*9)==(12,0))
P(r'$4\times\blk=48$', r'12', 4*12==48)
P(r'Fill in the table.\\[12pt]{\renewcommand{\arraystretch}{1.55}\begin{tabular}{|>{\centering\arraybackslash}p{.75cm}|*{3}{>{\centering\arraybackslash}p{.75cm}|}}\hline\cellcolor{black!12}$\times$&\cellcolor{black!12}3&\cellcolor{black!12}6&\cellcolor{black!12}9\\\hline\cellcolor{black!12}4&&&\\\hline\cellcolor{black!12}7&&&\\\hline\end{tabular}}', r'12, 24, 36; 21, 42, 63', [[r*c for c in (3,6,9)] for r in (4,7)]==[[12,24,36],[21,42,63]])
M(r'Ladi wrote $8\times 0=8$. What went wrong? Write the correct answer.', r'8 groups with nothing in them make nothing. $8\times 0=0$. (It is $8\times 1$ that makes 8.)', 8*0==0 and 8*1==8)
W(r'Every insect has 6 legs. How many legs do 9 ants have?', r'54 legs', 9*6==54)
W(r'A pack holds 12 batteries. A shop sells 6 packs. How many batteries is that?', r'72 batteries', 6*12==72)
X(r'Find $12\times 11$.', r'132', 12*11==132)
X(r'Fill in the box: $8\times\square=32$', r'4', 8*4==32)
X(r'Write the first five numbers in the 9 times table.', r'9, 18, 27, 36, 45', [9*i for i in range(1,6)]==[9,18,27,36,45])

T('03-03',cols=3)
R(r'Multiply the ones first. Then multiply the tens. Multiply first, then add the carried digit.')
F(r'Find $37\times 6$.', [
 (r'6\times 7=\blk', r'Ones'),
 (r'\text{Write 2. Carry }\blk.', r'42 is 4 tens and 2 ones.'),
 (r'6\times 3=18,\quad 18+4=\blk', r'Tens. Multiply first. Then add the carried 4.'),
 (r'37\times 6=\blk', r'22 tens and 2 ones')], ['42','4','22','222'])
P(r'Fill in the boxes to find $4\times 36$.\\[4pt]'+area(30,6,4,u=.115)+r'\\[6pt]$4\times 30=\blk$\\[5pt]$4\times 6=\blk$\\[5pt]Total: \blk', r'120, 24; 144', (4*30,4*6,4*36)==(120,24,144))
P(r'Multiply.\\[14pt]'+times(23,3), r'69', 23*3==69)
P(r'Multiply. Write the small carried digit.\\[14pt]'+times(45,3), r'135', 45*3==135)
P(r'Multiply.\\[14pt]'+times(76,8), r'608', 76*8==608)
P(r'Multiply.\\[14pt]'+times(214,3), r'642', 214*3==642)
P(r'Multiply.\\[14pt]'+times(507,6), r'3,042', 507*6==3042)
P(r'Multiply.\\[14pt]'+times(386,7), r'2,702', 386*7==2702)
P(r'Find the missing digit: \; $2\blk\times 4=112$', r'8', [d for d in range(10) if (20+d)*4==112]==[8])
M(r'Kunle worked out $27\times 4$ like this: \; $4\times 7=28$, write 8, carry 2. Then $2+2=4$ and $4\times 4=16$, so the product is 168. What went wrong? Write the correct answer.', r'Kunle added the carried 2 before multiplying. Multiply first: $4\times 2=8$. Then add: $8+2=10$. The product is 108.', 27*4==108)
W(r'A heart beats 78 times in one minute. How many times does it beat in 5 minutes?', r'390 times', 78*5==390)
W(r'A lorry carries 135 blocks on each trip. How many blocks does it carry in 8 trips?', r'1,080 blocks', 135*8==1080)
X(r'Find $34\times 7$.', r'238', 34*7==238)
X(r'Find $145\times 6$.', r'870', 145*6==870)
X(r'One bag is 18 kg. What is the mass of 9 bags?', r'162 kg', 18*9==162)

T('03-04',cols=3)
R(r'Row 1: multiply by the ones digit. \; Row 2: write 0 first. Then multiply by the tens digit. \; Add the rows.')
F(r'Find $43\times 26$.', [
 (r'43\times 6=\blk', r'Row 1: multiply by the 6 ones.'),
 (r'43\times 20=\blk', r'Row 2: write 0. Then $43\times 2=86$.'),
 (r'258+860=\blkl', r'Add the two rows.')], ['258','860','1,118'])
P(r'Fill the four parts. Then add them.\\[4pt]'+grid4(20,4,10,3)+r'\\[4pt]$24\times 13=\blk$', r'200, 40, 60, 12; 312', (20*10,4*10,20*3,4*3)==(200,40,60,12) and 24*13==312)
P(r'$63\times 30$', r'1,890', 63*30==1890)
P(r'Multiply.\\[8pt]'+times(32,14), r'448', 32*14==448)
P(r'Multiply.\\[8pt]'+times(57,46), r'2,622', 57*46==2622)
P(r'Multiply.\\[8pt]'+times(85,38), r'3,230', 85*38==3230)
P(r'Multiply.\\[8pt]'+times(142,23), r'3,266', 142*23==3266)
P(r'Multiply.\\[8pt]'+times(306,45), r'13,770', 306*45==13770)
P(r'Multiply. Make three rows.\\[8pt]'+times(215,132), r'28,380', 215*132==28380)
M(r'Seyi worked out $34\times 21$. Row 1 was 34. Row 2 was 68. Seyi added them: $34+68=102$. What went wrong? Write the correct answer.', r'Row 2 is $34\times 20$. Write 0 first: 680. Then $34+680=714$.', 34*21==714 and 34+680==714)
W(r'A farmer plants 24 rows of maize. Each row has 36 plants. How many plants?', r'864 plants', 24*36==864)
W(r'A school buys 12 chairs. Each chair costs {\naira}8,500. How much does it pay?', r'{\naira}102,000', 12*8500==102000)
X(r'Find $25\times 16$.', r'400', 25*16==400)
X(r'Find $41\times 50$.', r'2,050', 41*50==2050)
X(r'Find $118\times 24$.', r'2,832', 118*24==2832)

T('03-05')
R(r'Division undoes multiplication. \; The remainder must be smaller than the number you divide by.')
F(r'Find $29\div 4$.', [
 (r'\text{Count in fours: }4,\,8,\,12,\ldots,\,\blk', r'32 is too big. Stop before it.'),
 (r'28=\blk\times 4', r'This many full groups'),
 (r'29-28=\blk', r'The leftover'),
 (r'7\times 4+1=\blk', r'Check. The answer is 7 remainder 1.')], ['28','7','1','29'])
P(r'Write the division.\\[6pt]\groups{3}{7}{black!25}', r'$21\div 3=7$ or $21\div 7=3$', 3*7==21)
P(r'Circle groups of 4. Then find $18\div 4$.\\[6pt]\cnt{18}{9}{black!20}', r'4 remainder 2', divmod(18,4)==(4,2))
P(r'(a) $32\div 4$ \qquad (b) $42\div 7$', r'(a) 8 \; (b) 6', (Q(32,4),Q(42,7))==(8,6))
P(r'(a) $63\div 7$ \qquad (b) $55\div 5$', r'(a) 9 \; (b) 11', (Q(63,7),Q(55,5))==(9,11))
P(r'$26\div 3$', r'8 remainder 2', divmod(26,3)==(8,2))
P(r'$52\div 8$', r'6 remainder 4', divmod(52,8)==(6,4))
P(r'Jump back in sixes from 24 to 0. How many jumps?\\[24pt]'+line(0,24,1,(0,6,12,18,24)), r'4 jumps: $24\div 6=4$', Q(24,6)==4)
P(r'Divide a number by 6. The quotient is 7 and the remainder is 3. What is the number?', r'45', 7*6+3==45 and divmod(45,6)==(7,3))
M(r'Chioma wrote: \; $31\div 4=6$ remainder 7. What went wrong? Write the correct answer.', r'7 is bigger than 4, so one more group of 4 fits. The answer is 7 remainder 3.', divmod(31,4)==(7,3) and 6*4+7==31)
W(r'A bottle has 45 tablets. A patient takes 6 tablets each day. For how many full days do they last? How many are left?', r'7 days, 3 tablets left', divmod(45,6)==(7,3))
W(r'A shelf holds 8 books. How many shelves do 30 books need?', r'4 shelves', -(-30//8)==4)
X(r'Find $54\div 9$.', r'6', Q(54,9)==6)
X(r'Find $47\div 5$. Write the remainder.', r'9 remainder 2', divmod(47,5)==(9,2))
X(r'A box holds 6 eggs. How many boxes do 31 eggs need?', r'6 boxes', -(-31//6)==6)

T('03-06',cols=3)
R(r'Divide, multiply, subtract, bring down. Start again until there are no more digits.')
F(r'Find $84\div 3$.', [
 (r'\text{3 goes into 8 }\blk\text{ times.}', r'Write it on top, above the 8.'),
 (r'8-6=\blk', r'$2\times 3=6$. Subtract.'),
 (r'\text{Bring down the 4: }\blk', r'Put the 4 beside the 2.'),
 (r'\text{3 goes into 24 }\blk\text{ times.}', r'$8\times 3=24$. Nothing is left.'),
 (r'84\div 3=\blk', r'Read the digits on top.')], ['2','2','24','8','28'])
P(r'Each share is the same. How much is one share?\\[6pt]\barwhole{1.15//black!10,1.15//black!10,1.15//black!10,1.15//black!10}{92}', r'23', Q(92,4)==23)
P(r'Divide.\\[4pt]'+longdiv(78,3), r'26', Q(78,3)==26)
P(r'Divide. Write the remainder.\\[4pt]'+longdiv(83,6), r'13 remainder 5', divmod(83,6)==(13,5))
P(r'Divide.\\[4pt]'+longdiv(735,5), r'147', Q(735,5)==147)
P(r'Divide.\\[4pt]'+longdiv(432,8), r'54', Q(432,8)==54)
P(r'Divide.\\[4pt]'+longdiv(721,7), r'103', Q(721,7)==103)
P(r'Divide. List the fourteens first.\\[4pt]'+longdiv(504,14), r'36', Q(504,14)==36)
P(r'Divide.\\[4pt]'+longdiv(800,32), r'25', Q(800,32)==25)
M(r'Yusuf wrote $618\div 3=26$. What went wrong? Write the correct answer.', r'3 does not go into 1. Write 0 on top. The answer is 206, not 26. Check: $206\times 3=618$', Q(618,3)==206 and 26*3!=618)
W(r'A machine fills 18 bottles in one minute. How many minutes does it take to fill 990 bottles?', r'55 minutes', Q(990,18)==55)
W(r'275 pupils go to a science museum. One bus holds 45 pupils. How many buses do they need?', r'7 buses', -(-275//45)==7)
X(r'Find $95\div 5$.', r'19', Q(95,5)==19)
X(r'Find $648\div 9$.', r'72', Q(648,9)==72)
X(r'Find $400\div 15$. Write the remainder.', r'26 remainder 10', divmod(400,15)==(26,10))

T('03-07')
R(r'Find how much one unit is worth. Then count the units you need.')
F(r'Dayo and Chi have 48 cards in all. Dayo has 3 times as many as Chi. How many has each?\\[5pt]\hspace*{1em}'+units([('Chi',1,''),('Dayo',3,'')],1.5,brace(4.7,.6,-.85,'48')), [
 (r'1+3=\blk\text{ units}', r'Count all the units.'),
 (r'48\div 4=\blk', r'One unit. This is what Chi has.'),
 (r'3\times 12=\blk', r'Three units. This is what Dayo has.')], ['4','12','36'])
P(r'How many does A have?\\[6pt]'+units([('A',3,'?'),('B',1,'9')],1.4), r'27', 3*9==27)
P(r'The total is 42. What is one unit?\\[6pt]'+units([('A',1,''),('B',5,'')],1.0,brace(5.2,.6,-.85,'42')), r'7', Q(42,1+5)==7)
P(r'Kunle has 8 books. Ada has 4 times as many. How many has Ada? Draw the bars.', r'32 books', 4*8==32)
P(r'A goat has a mass of 36 kg. That is 9 times the mass of a hen. What is the mass of the hen?', r'4 kg', Q(36,9)==4)
P(r'A shirt and a cap cost {\naira}6,000. The shirt costs 3 times as much as the cap. What does each cost?', r'cap {\naira}1,500, shirt {\naira}4,500', Q(6000,4)==1500 and 3*1500==4500)
P(r'B has 20 more than A. What is one unit?\\[6pt]'+units([('A',1,''),('B',5,'')],1.0), r'5', Q(20,5-1)==5)
P(r'4 boxes hold 12 pencils each. 9 pencils are broken. How many are good?', r'39 pencils', 4*12-9==39)
P(r'A cook makes 3 soups and 5 kinds of fish. You choose one soup and one fish. How many different meals are there?', r'15 meals', 3*5==15)
M(r'Ali is 4 times as old as Binta. Ali is 20. Musa wrote: Binta is $4\times 20=80$. What went wrong? Write the correct answer.', r'Ali is older, so Binta has the short bar. 4 units are 20. One unit is $20\div 4=5$. Binta is 5.', Q(20,4)==5)
W(r'To make mortar, a builder mixes 12 buckets. There is 3 times as much sand as cement. How many buckets of each?', r'3 of cement, 9 of sand', Q(12,1+3)==3 and 3*3==9)
W(r'Ife runs 5 times as far as Sam. Ife runs 800 m more than Sam. How far does each run?', r'Sam 200 m, Ife 1,000 m', Q(800,5-1)==200 and 5*200==1000)
X(r'Uche has 9 goats. Obi has 5 times as many. How many has Obi?', r'45 goats', 5*9==45)
X(r'A rope is 3 times as long as a stick. The rope is 24 m. How long is the stick?', r'8 m', Q(24,3)==8)
X(r'4 bags hold 15 yams each. 8 yams are bad. How many are good?', r'52 yams', 4*15-8==52)

T('03-08')
R(r'\mbox{Put together: $+$} \quad \mbox{Take away, or how many more: $-$}\newline\mbox{Equal groups: $\times$} \quad \mbox{Share equally: $\div$}')
F(r'Mrs. Okoro buys 4 bags of garri at {\naira}2,500 each. She pays with {\naira}15,000. What is her change?', [
 (r'4\times 2{,}500=\blkl', r'Step 1: the cost. Equal prices, so multiply.'),
 (r'15{,}000-10{,}000=\blkl', r'Step 2: the money left. Subtract.')], ['10,000','5,000'])
P(r'Write the operation and the answer.\\[6pt]\barunits[1.25]{5}{black!10}{18}', r'$5\times 18=90$', 5*18==90)
P(r'Write the operation and the answer.\\[6pt]\barwhole{3.9/60/black!15,2.27/?/white}{95}', r'$95-60=35$', 95-60==35)
P(r'84 chairs stand in rows of 7. How many rows?', r'$84\div 7=12$ rows', Q(84,7)==12)
P(r'467 men and 385 women vote. How many people vote?', r'$467+385=852$ people', 467+385==852)
P(r'A crate has 24 bottles. How many bottles are in 15 crates?', r'$15\times 24=360$ bottles', 15*24==360)
P(r'A road is 640 km long. A driver has gone 275 km. How far is left?', r'$640-275=365$ km', 640-275==365)
P(r'Bisi buys 6 exercise books at {\naira}350 each and a pen for {\naira}200. How much does she spend?', r'{\naira}2,300', 6*350+200==2300)
P(r'4 classes of 32 pupils go on a trip. A bus holds 45. How many buses do they need? How many seats are empty?', r'3 buses, 7 empty seats', -(-4*32//45)==3 and 3*45-4*32==7)
M(r'8 equal shirts cost {\naira}24,000. What does one shirt cost? Ola wrote $24{,}000\times 8$. What went wrong? Write the correct answer.', r'The money is shared equally by 8 shirts, so divide. $24{,}000\div 8=3{,}000$. One shirt costs {\naira}3,000.', Q(24000,8)==3000)
W(r'A trader buys 50 oranges for {\naira}3,000. She sells each one for {\naira}100. What is her profit?', r'{\naira}2,000', 50*100-3000==2000)
W(r'A tap drips 20 ml of water every minute. How many ml drip in 60 minutes? How many 600 ml bottles does this fill?', r'1,200 ml; 2 bottles', 20*60==1200 and Q(1200,600)==2)
X(r'A box has 16 pens. How many pens are in 7 boxes?', r'112 pens', 7*16==112)
X(r'65 eggs are put in packs of 5. How many packs?', r'13 packs', Q(65,5)==13)
X(r'Ken has 340 stamps. Ken gives away 85. How many are left?', r'255 stamps', 340-85==255)

T('03-09')
R(r'Parentheses first. Then exponents. Then $\times$ and $\div$, left to right. Last, $+$ and $-$, left to right.')
F(r'Find $8+6\times(5-2)$.', [
 (r'5-2=\blk', r'Parentheses first'),
 (r'6\times 3=\blk', r'Then multiply.'),
 (r'8+18=\blk', r'Last, add.')], ['3','18','26'])
P(r'Underline the step you do first. Then find the answer.\\[6pt]$9+2\times 4$', r'$2\times 4$ first; 17', 9+2*4==17)
P(r'$20-15\div 5$', r'17', 20-Q(15,5)==17)
P(r'$(9+2)\times 4$', r'44', (9+2)*4==44)
P(r'$16-7+5$', r'14', 16-7+5==14)
P(r'$36\div 6\times 3$', r'18', Q(36,6)*3==18)
P(r'$7\times 5-4\times 6$', r'11', 7*5-4*6==11)
P(r'$4^2+3\times(8-6)$', r'22', 4**2+3*(8-6)==22)
P(r'Put parentheses in\\[4pt]$3\times 8-2+4$\\[4pt]to make 22.', r'$3\times(8-2)+4$', 3*(8-2)+4==22 and 3*(8-2+4)!=22 and 3*8-(2+4)!=22)
M(r'Hassan wrote $5+3\times 4=8\times 4=32$. What went wrong? Write the correct answer.', r'Hassan added first. Multiply first: $3\times 4=12$. Then $5+12=17$.', 5+3*4==17)
W(r'A museum ticket costs {\naira}500 and a snack costs {\naira}200. Four friends each buy both. Write it in one line. How much do they pay?', r'$4\times(500+200)=2{,}800$; {\naira}2,800', 4*(500+200)==2800)
W(r'A nurse has 3 boxes of 6 bandages and 5 more bandages. Write it in one line. How many bandages?', r'$3\times 6+5=23$', 3*6+5==23)
X(r'Find $14-2\times 5$.', r'4', 14-2*5==4)
X(r'Find $(14-2)\times 5$.', r'60', (14-2)*5==60)
X(r'Find $48\div 8\times 2$.', r'12', Q(48,8)*2==12)
