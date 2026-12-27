from api import *

# ---------- figures and helpers ----------
def line(a,b,st,lab,w=6.4,dots=()):
    p=lambda v:w*(v-a)/(b-a); s=r'\begin{tikzpicture}[font=\footnotesize]\draw[thick,<->,>=Stealth] (-.35,0)--(%.3f,0);'%(w+.35)
    v=a
    while v<=b:
        s+=(r'\draw[thick] (%.3f,.13)--(%.3f,-.13) node[below]{$%s$};'%(p(v),p(v),v) if v in lab else r'\draw (%.3f,.08)--(%.3f,-.08);'%(p(v),p(v))); v+=st
    for v,l in dots: s+=r'\fill (%.3f,0) circle (.1);\node[above] at (%.3f,.12) {%s};'%(p(v),p(v),l)
    return s+r'\end{tikzpicture}'
def col(op,*nums,ans='',boxes=True):
    "numbers in columns, with a box for each digit of the answer (or a wrong answer shown with ans=)"
    r={'+':sum(nums),'-':nums[0]-sum(nums[1:])}[op]; low=str(ans or r); n=max(len(low),max(len(str(v)) for v in nums)); c=.62
    s=r'\begin{tikzpicture}[x=%scm,y=.62cm,font=\large,baseline=(current bounding box.north)]'%c; k=len(nums)
    def row(t,y): return ''.join(r'\node at (%d,%.2f) {%s};'%(n-len(t)+i,y,d) for i,d in enumerate(t))
    for i,v in enumerate(nums): s+=row(str(v),-i)
    s+=r'\node at (-1,%d) {$%s$};\draw[thick] (-1.4,%.2f)--(%.2f,%.2f);'%(1-k,op,.45-k,n-.4,.45-k)
    if ans: s+=row(str(ans),-k-.1)
    elif boxes: s+=''.join(r'\draw (%.2f,%.2f) rectangle ++(.84,1);'%(n-len(low)+i-.42,-k-.7) for i in range(len(low)))
    return s+r'\end{tikzpicture}'
def bond(w,a,b):
    return r'\begin{tikzpicture}[font=\large,every node/.style={draw,circle,minimum size=.95cm,inner sep=0pt}]\node (w) at (0,0) {%s};\node (a) at (-1.1,-1.35) {%s};\node (b) at (1.1,-1.35) {%s};\draw (w)--(a) (w)--(b);\end{tikzpicture}'%(w,a,b)
def compare(A,la,B,lb,scale):
    "two bars to scale, labels inside"
    return r'\barcompare{%s}{%.2f}{%s}{%s}{%.2f}{%s}'%(A[0],A[1]*scale,la,B[0],B[1]*scale,lb)
CARRY=r' Write the small carried digits.'

T('02-01')
R(r'Fill the ten first. In columns, put ones under ones and tens under tens. Start with the ones.')
F(r'Find $9+4$. \; \raisebox{-.1cm}{\cnt{9}{9}{black!45}\enspace\cnt{4}{4}{white}}', [
 (r'4=1+\blk', r'9 needs 1 more to make 10. Split the 4.'),
 (r'9+1=\blk', r'Fill the ten.'),
 (r'10+3=\blk', r'Add what is left.')], ['3','10','13'])
P(r'Find $8+7$. Fill the ten first.\\[6pt]\cnt{8}{10}{black!45}\\[4pt]\cnt{7}{10}{white}', r'15', 8+7==15)
P(r'Find $16-9$. Start at 16. Jump back on the line.\\[24pt]'+line(0,20,1,(0,5,10,15,20)), r'7', 16-9==7)
P(r'Add.\\[6pt](a) $9+6$ \qquad (b) $8+4$', r'(a) 15 \; (b) 12', (9+6,8+4)==(15,12))
P(r'Subtract.\\[6pt](a) $14-6$ \qquad (b) $18-9$', r'(a) 8 \; (b) 9', (14-6,18-9)==(8,9))
P(r'Add.\\[6pt]'+col('+',34,52), r'86', 34+52==86)
P(r'Add.\\[6pt]'+col('+',72,5), r'77', 72+5==77)
P(r'Subtract.\\[6pt]'+col('-',89,46), r'43', 89-46==43)
P(r'Two numbers add up to 16. One is 2 more than the other. What are they?', r'7 and 9', 7+9==16 and 9-7==2)
M(r'Emeka added 43 and 5 like this. What went wrong? Write the correct answer. \enspace\raisebox{.3cm}{\begin{tikzpicture}[x=.62cm,y=.6cm,font=\large,baseline=(current bounding box.north)]\node at (0,0) {4};\node at (1,0) {3};\node at (-1,-1) {$+$};\node at (0,-1) {5};\draw[thick] (-1.4,-1.5)--(1.6,-1.5);\node at (0,-2.05) {9};\node at (1,-2.05) {3};\end{tikzpicture}}', r'The 5 is ones. Put it under the 3, not under the 4. $43+5=48$', 43+5==48 and 43+50==93)
W(r'A nurse sees 25 children in the morning and 14 in the afternoon. How many children is that?', r'39 children', 25+14==39)
W(r'In a basketball game one team scores 56 points. The other team scores 42. How many more does the first team score?', r'14 more', 56-42==14)
X(r'Find $17-8$.', r'9', 17-8==9)
X(r'Find $64+23$.', r'87', 64+23==87)
X(r'Find $95-32$.', r'63', 95-32==63)

T('02-02')
R(r'Two parts make the whole. The two sides of $=$ are worth the same.')
F(r'Fill in the box: \; $6+\square=8+7$', [
 (r'8+7=\blk', r'Find the side you know.'),
 (r'15-6=\blk', r'The left side must be 15 too. Take away 6.'),
 (r'6+\blk=8+7', r'Check: both sides are 15.')], ['15','9','9'])
P(r'Find the missing part.\\[6pt]'+bond(12,5,''), r'7', 12-5==7)
P(r'Write four facts for this bond.\\[6pt]'+bond(11,4,7), r'$4+7=11$, $7+4=11$, $11-4=7$, $11-7=4$', 4+7==11 and 11-4==7 and 11-7==4)
P(r'$\blk+80=100$', r'20', 20+80==100)
P(r'Use $4+5=9$ to find $90-50$.', r'40', 90-50==40)
P(r'$13=6+\blk$', r'7', 6+7==13)
P(r'$8=\blk-5$', r'13', 13-5==8)
P(r'$\blk+9=5+7$', r'3', 3+9==5+7)
P(r'Is $14-6=4+5$ true? Find both sides.', r'No. The left side is 8. The right side is 9.', 14-6==8 and 4+5==9)
M(r'Efe filled in the box like this: \; $5+3=\boxed{8}+2$. What went wrong? Write the correct number.', r'Efe wrote the answer to $5+3$. But both sides must be the same: $8+2$ is 10, not 8. The number is 6, because $6+2=8$.', 5+3==6+2 and 8+2!=5+3)
W(r'A phone battery is at 85 percent. How much more does it need to reach 100 percent?', r'15 percent', 100-85==15)
W(r'The two sides balance. What is the mass of the box with no number?\\[6pt]\begin{tikzpicture}[font=\small]\draw[thick] (0,0)--(5.2,0);\fill[black!60] (2.6,0)--(2.25,-.6)--(2.95,-.6)--cycle;\foreach \x/\t in {.1/{9 kg},1.15/{4 kg},3.1/{6 kg},4.15/{}}\draw[thick,fill=black!8] (\x,.03) rectangle ++(.95,.75) node[midway] {\t};\end{tikzpicture}', r'7 kg', 9+4==6+7)
X(r'Fill in the box: $16=9+\square$', r'7', 9+7==16)
X(r'Fill in the box: $4+8=\square+5$', r'7', 4+8==7+5)
X(r'Write four facts with 6, 8 and 14.', r'$6+8=14$, $8+6=14$, $14-6=8$, $14-8=6$', 6+8==14)

T('02-03')
R(r'Start with the ones. If a column adds up to 10 or more, write the ones digit and carry the tens digit.')
F(r'Find $48+36$.', [
 (r'8+6=\blk', r'Add the ones.'),
 (r'\text{Write 4. Carry }\blk\text{ ten.}', r'14 is 1 ten and 4 ones.'),
 (r'1+4+3=\blk', r'Add the tens. Do not forget the carried 1.'),
 (r'48+36=\blk', r'Tens first, then ones')], ['14','1','8','84'])
P(r'Add. Change 10 ones for 1 ten.\\[6pt]\blocks{0}{3}{7}\hspace{12pt}\blocks{0}{2}{5}', r'62', 37+25==62)
P(r'Add.'+CARRY+r'\\[14pt]'+col('+',49,23), r'72', 49+23==72)
P(r'Add.\\[14pt]'+col('+',67,85), r'152', 67+85==152)
P(r'Add.\\[14pt]'+col('+',358,274), r'632', 358+274==632)
P(r'Add.\\[14pt]'+col('+',407,196), r'603', 407+196==603)
P(r'Add the three numbers.\\[14pt]'+col('+',135,68,242), r'445', 135+68+242==445)
P(r'$4{,}586+2{,}731$', r'7,317', 4586+2731==7317)
P(r'Find the missing digit: \; $2\blk6+167=433$', r'6', [d for d in range(10) if 206+10*d+167==433]==[6])
M(r'Tunde added 56 and 38 like this: \; $6+8=14$ and $5+3=8$, so the sum is 814. What went wrong? Write the correct answer.', r'14 ones are 1 ten and 4 ones. Write 4 and carry 1: $1+5+3=9$ tens. The sum is 94.', 56+38==94)
W(r'A health team gives 276 vaccines on Monday and 185 on Tuesday. How many vaccines in all?', r'461 vaccines', 276+185==461)
W(r'A builder makes 148 blocks, then 96 blocks, then 120 blocks. How many blocks in all?', r'364 blocks', 148+96+120==364)
X(r'Find $78+46$.', r'124', 78+46==124)
X(r'Find $529+183$.', r'712', 529+183==712)
X(r'Find $650+275+38$.', r'963', 650+275+38==963)

T('02-04')
R(r'Start with the ones. If the top digit is too small, borrow 1 from the next column. It is worth 10 here.')
F(r'Find $63-28$.', [
 (r'\text{6 tens become }\blk\text{ tens.}', r'3 is less than 8. Borrow 1 ten.'),
 (r'\text{3 ones become }\blk\text{ ones.}', r'The borrowed ten is 10 ones.'),
 (r'13-8=\blk\qquad 5-2=\blk', r'Ones first, then tens'),
 (r'63-28=\blk', r'Check: $35+28=63$')], ['5','13','5','3','35'])
P(r'Take away 17. Change one ten first. Cross out the blocks.\\[6pt]\blocks{0}{4}{3}', r'26', 43-17==26)
P(r'Subtract.\\[14pt]'+col('-',71,35), r'36', 71-35==36)
P(r'Subtract.\\[14pt]'+col('-',90,58), r'32', 90-58==32)
P(r'Subtract.\\[14pt]'+col('-',463,128), r'335', 463-128==335)
P(r'Subtract.\\[14pt]'+col('-',624,379), r'245', 624-379==245)
P(r'Subtract. There are no tens to borrow. Go to the hundreds.\\[14pt]'+col('-',702,465), r'237', 702-465==237)
P(r'$5{,}000-2{,}364$', r'2,636', 5000-2364==2636)
P(r'Find the missing number.\\[6pt]$\blk+268=700$', r'432', 700-268==432)
M(r'Aisha subtracted 37 from 62 like this: \; $7-2=5$ and $6-3=3$, so $62-37=35$. What went wrong? Write the correct answer.', r'Aisha took the top digit from the bottom digit. Borrow 1 ten: $12-7=5$ and $5-3=2$. The answer is 25.', 62-37==25)
W(r'Nigeria became independent in 1960. How many years is it from 1960 to 2026?', r'66 years', 2026-1960==66)
W(r'A clinic has 400 face masks. It uses 156 on Monday and 128 on Tuesday. How many are left?', r'116 masks', 400-156-128==116)
X(r'Find $84-39$.', r'45', 84-39==45)
X(r'Find $900-417$.', r'483', 900-417==483)
X(r'Find $351-164$.', r'187', 351-164==187)

T('02-05')
R(r'Whole missing: add the parts. \; Part missing: take the other part from the whole.')
F(r'Zainab has 36 stickers. Umar has 15 fewer. How many stickers do they have in all?\\[5pt]\hspace*{1em}'+compare(('Zainab',36),'36',('Umar',21),'?',.13), [
 (r'36-15=\blk', r'Step 1: find Umar’s bar.'),
 (r'36+21=\blk', r'Step 2: add both bars.')], ['21','57'])
P(r'Find the whole.\\[6pt]\barwhole{2.7/27/black!15,3.5/35/white}{?}', r'62', 27+35==62)
P(r'Find the missing part.\\[6pt]\barwhole{3.91/46/black!15,2.38/?/white}{74}', r'28', 74-46==28)
P(r'Find the difference.\\[6pt]'+compare(('A',52),'52',('B',34),'34',.105), r'18', 52-34==18)
P(r'Bola has 39 white eggs and 24 brown eggs. How many eggs? Draw the bars.', r'63 eggs', 39+24==63)
P(r'A box holds 75 oranges. 48 are good. How many are bad? Draw the bar.', r'27 oranges', 75-48==27)
P(r'Amaka jumps 285 cm. Dayo jumps 40 cm less. How far does Dayo jump?', r'245 cm', 285-40==245)
P(r'A 90 cm ribbon is cut in 3 pieces. Two pieces are 35 cm and 28 cm. How long is the third?', r'27 cm', 90-35-28==27)
P(r'Two shelves hold 64 books. The top shelf holds 12 more than the bottom shelf. How many are on each?', r'bottom 26, top 38', 26+38==64 and 38-26==12)
M(r'Tayo has 45 marbles. Tayo has 18 more than Femi. Ola wrote: Femi has $45+18=63$. What went wrong? Write the correct answer.', r'Tayo has more, so Femi’s bar is shorter. Subtract: $45-18=27$. Femi has 27 marbles.', 45-18==27 and 27+18==45)
W(r'A hospital has 60 beds. 42 beds are taken. Then 5 more patients come. How many beds are empty now?', r'13 beds', 60-42-5==13)
W(r'A goat has a mass of 34 kg. A sheep is 9 kg heavier. What is their mass together?', r'77 kg', 34+34+9==77)
X(r'A 70 cm stick is cut in two. One part is 43 cm. How long is the other?', r'27 cm', 70-43==27)
X(r'Sani has 25 pens. Ify has 17 more than Sani. How many pens has Ify?', r'42 pens', 25+17==42)
X(r'Two numbers add up to 40. One is 6 more than the other. What are they?', r'17 and 23', 17+23==40 and 23-17==6)
