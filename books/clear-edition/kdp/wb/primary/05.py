from api import *

# ---------- figures and helpers ----------
def fline(n,top,dots=(),w=5.8,wholes=1):
    "0 to `wholes`, each whole cut into n steps; dots=[(k, label)]"
    s=r'\begin{tikzpicture}[font=\small]\draw[thick,<->,>=Stealth] (-.3,0)--(%.2f,0);'%(w+.3); N=n*wholes
    for i in range(N+1): s+=(r'\draw[thick] (%.3f,.16)--(%.3f,-.16) node[below]{$%d$};'%(w*i/N,w*i/N,i//n) if i%n==0 else r'\draw (%.3f,.1)--(%.3f,-.1);'%(w*i/N,w*i/N))
    for k,l in dots: s+=r'\fill (%.3f,0) circle (.1);\node[above] at (%.3f,.14) {%s};'%(w*k/N,w*k/N,l)
    return s+r'\end{tikzpicture}'
def area(a,b,c,d,shade=True,w=4,h=1.9):
    "a/b of c/d: b rows, d columns; c columns light, a rows of them dark"
    s=r'\begin{tikzpicture}[x=%.4fcm,y=%.4fcm]'%(w/d,h/b)
    if shade: s+=r'\fill[black!14] (0,0) rectangle (%d,%d);\fill[black!50] (0,%d) rectangle (%d,%d);'%(c,b,b-a,c,b)
    for i in range(b+1): s+=r'\draw (0,%d)--(%d,%d);'%(i,d,i)
    for i in range(d+1): s+=r'\draw (%d,0)--(%d,%d);'%(i,i,b)
    return s+r'\end{tikzpicture}'
def over(a,b): return r'\dfrac{\;%s\;\rule[-9pt]{0pt}{12pt}}{\rule{0pt}{16pt}%s}'%(a,b)
def pies(*p,r=.62): return r'\enspace '.join(r'\fpie[%s]{%d}{%d}'%(r,a,b) for a,b in p)
D='black!22'
def bar(*parts,top): return r'\barwhole{'+','.join('%s/%s/%s'%p for p in parts)+'}{'+top+'}'
S=r'\lineskiplimit=2pt\lineskip=5pt\relax '   # keeps tall fractions apart
H=Q(1,2)

_F=F
def F(q,steps,blanks): _F(q,[((r'\rule[-.62cm]{0pt}{1.4cm}' if 'dfrac' in a else '')+a,b) for a,b in steps],blanks)   # room for tall fractions

T('05-01')
R(r'The parts must be equal. A half: share into 2. A third: share into 3. A quarter: share into 4.')
F(r'Find one third of 24. \; \raisebox{-.4cm}{\groups{3}{8}{black!25}}', [
 (r'\text{Share into }\blk\text{ equal groups.}', r'Three thirds make the whole.'),
 (r'24\div 3=\blk', r'One group is one third.'),
 (r'3\times 8=\blk', r'Check: 3 groups make the whole.')], ['3','8','24'])
P(r'What fraction is shaded?\\[6pt]\fpie[.95]{1}{2}', r'$\frac{1}{2}$', Q(1,2)==H)
P(r'Which bar shows quarters, A or B?\\[8pt]A\enspace\begin{tikzpicture}[baseline=.12cm]\draw[thick] (0,0) rectangle (4.8,.55);\foreach \x in {.8,1.9,3.4}\draw (\x,0)--(\x,.55);\end{tikzpicture}\\[8pt]B\enspace\fbar[4.8]{0}{4}', r'B: its 4 parts are equal', len({.8,round(1.9-.8,2),round(3.4-1.9,2),round(4.8-3.4,2)})>1 and Q(48,10)/4*4==Q(48,10))
P(r'Shade three quarters.\\[8pt]\fbar[5.4]{0}{4}', r'3 of the 4 parts shaded', Q(3,4)*4==3)
P(r'Shade one third.\\[8pt]\fpie[.95]{0}{3}', r'1 of the 3 parts shaded', Q(1,3)*3==1)
P(r'Circle half of the counters. How many is that?\\[6pt]\cnt{16}{8}{black!20}', r'8', H*16==8)
P(r'Find one third of 18.', r'6', Q(18,3)==6)
P(r'Find one quarter of 28.', r'7', Q(28,4)==7)
P(r'One third of a number is 9. What is the number?\\[6pt]\barunits[1.3]{3}{black!10}{9}', r'27', 3*9==27 and Q(27,3)==9)
M(r'Ada says, “This bar has 3 parts and 1 is shaded, so $\frac{1}{3}$ is shaded.” What went wrong? What fraction is shaded? \enspace\begin{tikzpicture}[baseline=.12cm]\fill[black!30] (0,0) rectangle (1.2,.55);\draw[thick] (0,0) rectangle (4.8,.55);\draw (1.2,0)--(1.2,.55) (2.4,0)--(2.4,.55);\end{tikzpicture}', r'The parts are not equal. The last part is as big as 2 small parts. So the bar has 4 equal parts, and $\frac{1}{4}$ is shaded.', Q(12,48)==Q(1,4))
W(r'A football match lasts 90 minutes. How many minutes is half of the match?', r'45 minutes', H*90==45)
W(r'A tailor has 36 m of cloth. She uses one quarter of it. How many meters does she use?', r'9 m', Q(36,4)==9)
X(r'Find half of 34.', r'17', H*34==17)
X(r'Find one quarter of 32.', r'8', Q(32,4)==8)
X(r'Half of a number is 15. What is the number?', r'30', 2*15==30)

T('05-02')
R(r'Divide by the bottom to find one part. Then multiply by the top.')
F(r'Find $\dfrac{3}{5}$ of 40. \; \raisebox{-.2cm}{'+bar(*[(1.1,'',D)]*3,*[(1.1,'','white')]*2,top='40')+'}', [
 (r'40\div 5=\blk', r'Divide by the bottom. This is one fifth.'),
 (r'3\times 8=\blk', r'Multiply by the top. Take 3 fifths.'),
 (r'40-24=\blk', r'This is what is left: 2 fifths.')], ['8','24','16'])
P(S+r'Find $\dfrac{2}{3}$ of 27. Write a number in each part of the bar.\\[4pt]'+bar((1.8,'',D),(1.8,'',D),(1.8,'','white'),top='27'), r'each part is 9; 18', Q(2,3)*27==18)
P(S+r'Shade $\dfrac{3}{4}$ of the counters. How many is that?\\[6pt]\cnt{12}{4}{white}', r'9', Q(3,4)*12==9)
P(S+r'Find $\dfrac{1}{5}$ of 45.', r'9', Q(1,5)*45==9)
P(S+r'Find $\dfrac{2}{7}$ of 28.', r'8', Q(2,7)*28==8)
P(S+r'Find $\dfrac{5}{8}$ of 32.', r'20', Q(5,8)*32==20)
P(S+r'Find $\dfrac{3}{10}$ of {\naira}700.', r'{\naira}210', Q(3,10)*700==210)
P(S+r'A class has 30 pupils. $\dfrac{3}{5}$ of them are girls. How many are boys?', r'12 boys', 30-Q(3,5)*30==12)
P(S+r'$\dfrac{2}{5}$ of a number is 18. What is the number?', r'45', Q(2,5)*45==18)
M(S+r'Joy worked out $\dfrac{3}{4}$ of 36 like this: \; $36\div 3=12$, then $4\times 12=48$. What went wrong? Write the correct answer.', r'Divide by the bottom, 4, not by the top. $36\div 4=9$ and $3\times 9=27$. (48 is more than 36, so it cannot be right.)', Q(3,4)*36==27)
W(S+r'About $\dfrac{3}{5}$ of a man’s mass is water. A man has a mass of 70 kg. About how many kilograms are water?', r'42 kg', Q(3,5)*70==42)
W(S+r'Tobi sleeps for $\dfrac{5}{12}$ of a day. A day has 24 hours. How many hours does Tobi sleep?', r'10 hours', Q(5,12)*24==10)
X(r'Find $\frac{3}{7}$ of 35.', r'15', Q(3,7)*35==15)
X(r'Find $\frac{5}{9}$ of 45.', r'25', Q(5,9)*45==25)
X(r'$\frac{2}{3}$ of a number is 14. What is the number?', r'21', Q(2,3)*21==14)

T('05-03')
R(r'More parts means smaller parts. When the bottoms are the same, the bigger top wins.')
F(r'What fraction is at the dot? \; \raisebox{-.3cm}{'+fline(5,1,[(4,'?')])+'}', [
 (r'\blk\text{ equal steps from 0 to 1}', r'Count the steps. This is the bottom.'),
 (r'\blk\text{ steps from 0 to the dot}', r'This is the top. The dot is at $\frac{4}{5}$.'),
 (r'\dfrac{4}{5}\;\blk\;\dfrac{2}{5}', r'Write $<$ or $>$. The bottoms are the same.')], ['5','4','$>$'])
P(r'What fraction is at the dot?\\[8pt]'+fline(8,1,[(3,'?')]), r'$\frac{3}{8}$', Q(3,8)==3*Q(1,8))
P(S+r'Count in quarters. Draw a dot on $\dfrac{5}{4}$ and a dot on $\dfrac{7}{4}$.\\[8pt]'+fline(4,2,wholes=2), r'5 steps and 7 steps from 0', Q(5,4)/Q(1,4)==5 and Q(7,4)/Q(1,4)==7)
P(S+r'Shade $\dfrac{1}{2}$ and $\dfrac{5}{6}$. Which is bigger?\\[8pt]\fbar[5.4]{0}{2}\\[6pt]\fbar[5.4]{0}{6}', r'$\frac{5}{6}$', Q(5,6)>H)
P(S+r'Write $<$ or $>$ in the box.\\[8pt](a) $\dfrac{1}{7}\;\blk\;\dfrac{1}{4}$ \qquad (b) $\dfrac{5}{9}\;\blk\;\dfrac{2}{9}$', r'(a) $<$ \; (b) $>$', Q(1,7)<Q(1,4) and Q(5,9)>Q(2,9))
P(r'How many tenths make one half?\\[8pt]\fbar[5.4]{1}{2}\\[6pt]\fbar[5.4]{0}{10}', r'5', H/Q(1,10)==5)
P(S+r'Write in order, smallest first:\\[6pt]$\dfrac{1}{6}\qquad\dfrac{1}{3}\qquad\dfrac{1}{10}$', r'$\frac{1}{10}$, $\frac{1}{6}$, $\frac{1}{3}$', sorted([Q(1,6),Q(1,3),Q(1,10)])==[Q(1,10),Q(1,6),Q(1,3)])
P(S+r'Write in order, smallest first:\\[6pt]$\dfrac{6}{7}\qquad\dfrac{2}{7}\qquad\dfrac{5}{7}\qquad\dfrac{3}{7}$', r'$\frac{2}{7}$, $\frac{3}{7}$, $\frac{5}{7}$, $\frac{6}{7}$', sorted([6,2,5,3])==[2,3,5,6])
P(S+r'Is $\dfrac{5}{12}$ more or less than a half?', r'less (a half is $\frac{6}{12}$)', Q(5,12)<H==Q(6,12))
M(S+r'Kemi says, “8 is bigger than 5, so $\dfrac{1}{8}$ is bigger than $\dfrac{1}{5}$.” What went wrong? Which is bigger?', r'8 parts are smaller than 5 parts of the same whole. $\frac{1}{5}$ is bigger.', Q(1,5)>Q(1,8))
W(S+r'A mechanic has three spanners: $\dfrac{1}{2}$ inch, $\dfrac{1}{4}$ inch and $\dfrac{3}{8}$ inch. Put them in order, smallest first.', r'$\frac{1}{4}$, $\frac{3}{8}$, $\frac{1}{2}$', sorted([H,Q(1,4),Q(3,8)])==[Q(1,4),Q(3,8),H])
W(S+r'Tobi runs $\dfrac{3}{4}$ km. Ada runs $\dfrac{3}{5}$ km. Who runs farther?', r'Tobi. Quarters are bigger than fifths.', Q(3,4)>Q(3,5))
X(r'Which is bigger, $\frac{1}{9}$ or $\frac{1}{6}$?', r'$\frac{1}{6}$', Q(1,6)>Q(1,9))
X(r'Which is smaller, $\frac{7}{11}$ or $\frac{4}{11}$?', r'$\frac{4}{11}$', Q(4,11)<Q(7,11))
X(r'How many sixths make one half?', r'3', H/Q(1,6)==3)

T('05-04')
R(r'Multiply or divide the top and the bottom by the \textbf{same} number. The value stays the same.')
F(S+r'Write $\dfrac{26}{8}$ as a mixed number in simplest form.', [
 (r'26\div 8=\blk\text{ remainder }\blk', r'8 eighths make 1 whole.'),
 (r'\dfrac{26}{8}=3\dfrac{2}{8}', r'The remainder goes on top.'),
 (r'3\dfrac{2}{8}=3\dfrac{1}{\blk}', r'Divide top and bottom by 2.')], ['3','2','4'])
P(S+r'Shade the second bar to match the first. Fill in the box.\\[8pt]\fbar[5.4]{1}{4}\\[6pt]\fbar[5.4]{0}{8}\\[8pt]$\dfrac{1}{4}=\dfrac{\blk}{8}$', r'2', Q(1,4)==Q(2,8))
P(r'Write the shaded amount as a mixed number and as an improper fraction.\\[8pt]'+pies((3,3),(2,3),r=.8), r'$1\frac{2}{3}$, $\frac{5}{3}$', 1+Q(2,3)==Q(5,3))
P(S+r'Fill in the boxes.\\[8pt](a) $\dfrac{2}{5}=\dfrac{\blk}{15}$ \qquad (b) $\dfrac{5}{6}=\dfrac{\blk}{24}$', r'(a) 6 \; (b) 20', Q(2,5)==Q(6,15) and Q(5,6)==Q(20,24))
P(S+r'Write in simplest form.\\[8pt](a) $\dfrac{8}{12}$ \qquad (b) $\dfrac{35}{50}$', r'(a) $\frac{2}{3}$ \; (b) $\frac{7}{10}$', Q(8,12)==Q(2,3) and Q(35,50)==Q(7,10))
P(S+r'Write $\dfrac{13}{5}$ as a mixed number.', r'$2\frac{3}{5}$', 2+Q(3,5)==Q(13,5))
P(S+r'Write $3\dfrac{1}{4}$ as an improper fraction.', r'$\frac{13}{4}$', 3+Q(1,4)==Q(13,4))
P(S+r'Write $\dfrac{45}{10}$ as a mixed number in simplest form.', r'$4\frac{1}{2}$', 4+H==Q(45,10))
P(S+r'Which two are equal?\\[8pt]$\dfrac{6}{9}\qquad\dfrac{8}{10}\qquad\dfrac{14}{21}$', r'$\frac{6}{9}$ and $\frac{14}{21}$ (both $\frac{2}{3}$)', Q(6,9)==Q(14,21)==Q(2,3)!=Q(8,10))
M(S+r'Dele wrote $\dfrac{3}{4}=\dfrac{3+2}{4+2}=\dfrac{5}{6}$. What went wrong? Write a fraction that is equal to $\dfrac{3}{4}$.', r'Dele added. You must multiply (or divide) both by the same number: $\frac{3\times 2}{4\times 2}=\frac{6}{8}$. Other answers are possible.', Q(3,4)!=Q(5,6) and Q(3,4)==Q(6,8))
W(r'A football match lasts 90 minutes. Musa plays for 60 minutes. What fraction of the match is that? Use simplest form.', r'$\frac{2}{3}$', Q(60,90)==Q(2,3))
W(r'A baker cuts every cake into 8 equal slices. She sells 19 slices. How many cakes is that? Write a mixed number.', r'$2\frac{3}{8}$ cakes', 2+Q(3,8)==Q(19,8))
X(r'Write $\frac{16}{20}$ in simplest form.', r'$\frac{4}{5}$', Q(16,20)==Q(4,5))
X(r'Write $\frac{19}{4}$ as a mixed number.', r'$4\frac{3}{4}$', 4+Q(3,4)==Q(19,4))
X(r'Write $2\frac{5}{6}$ as an improper fraction.', r'$\frac{17}{6}$', 2+Q(5,6)==Q(17,6))

T('05-05')
R(r'Make the bottoms the same. Then add or subtract the tops. Keep the bottom.')
F(S+r'Find $\dfrac{3}{4}-\dfrac{1}{6}$.', [
 (r'\text{LCM of 4 and 6}=\blk', r'This is the new bottom.'),
 (r'\dfrac{3}{4}=\dfrac{\blk}{12}\qquad\dfrac{1}{6}=\dfrac{\blk}{12}', r'Multiply top and bottom by 3. Then by 2.'),
 (r'\dfrac{9}{12}-\dfrac{2}{12}=\dfrac{\blk}{12}', r'Subtract the tops. Keep the bottom.')], ['12','9','2','7'])
P(S+r'Shade $\dfrac{2}{8}$ of the bar. Then shade $\dfrac{3}{8}$ more. Write the sum.\\[8pt]\fbar[5.8]{0}{8}', r'$\frac{2}{8}+\frac{3}{8}=\frac{5}{8}$', Q(2,8)+Q(3,8)==Q(5,8))
P(S+r'$\dfrac{7}{9}-\dfrac{5}{9}$', r'$\frac{2}{9}$', Q(7,9)-Q(5,9)==Q(2,9))
P(S+r'$\dfrac{3}{10}+\dfrac{1}{10}$ \enspace Use simplest form.', r'$\frac{2}{5}$', Q(3,10)+Q(1,10)==Q(2,5))
P(S+r'$\dfrac{1}{4}+\dfrac{3}{8}$\\[8pt]\fbar[5.4]{1}{4}\\[6pt]\fbar[5.4]{3}{8}', r'$\frac{5}{8}$', Q(1,4)+Q(3,8)==Q(5,8))
P(S+r'$\dfrac{1}{2}+\dfrac{2}{5}$', r'$\frac{9}{10}$', H+Q(2,5)==Q(9,10))
P(S+r'$\dfrac{4}{5}-\dfrac{1}{3}$', r'$\frac{7}{15}$', Q(4,5)-Q(1,3)==Q(7,15))
P(S+r'$\dfrac{5}{6}+\dfrac{1}{2}$ \enspace Write a mixed number.', r'$1\frac{1}{3}$', Q(5,6)+H==1+Q(1,3))
P(S+r'$\dfrac{1}{2}+\dfrac{1}{5}+\dfrac{1}{10}$', r'$\frac{4}{5}$', H+Q(1,5)+Q(1,10)==Q(4,5))
M(S+r'Uche wrote $\dfrac{1}{3}+\dfrac{1}{5}=\dfrac{2}{8}$. What went wrong? Write the correct answer.', r'Do not add the bottoms. Make them the same: $\frac{5}{15}+\frac{3}{15}=\frac{8}{15}$', Q(1,3)+Q(1,5)==Q(8,15))
W(S+r'Garden soil is $\dfrac{1}{2}$ sand and $\dfrac{1}{3}$ clay. The rest is old leaves. What fraction is old leaves?', r'$\frac{1}{6}$', 1-H-Q(1,3)==Q(1,6))
W(S+r'Ife walks $\dfrac{2}{5}$ km to school. Then Ife walks $\dfrac{1}{4}$ km to the shop. How far is that in all?', r'$\frac{13}{20}$ km', Q(2,5)+Q(1,4)==Q(13,20))
X(r'Find $\frac{4}{11}+\frac{5}{11}$.', r'$\frac{9}{11}$', Q(4,11)+Q(5,11)==Q(9,11))
X(r'Find $\frac{3}{4}-\frac{2}{3}$.', r'$\frac{1}{12}$', Q(3,4)-Q(2,3)==Q(1,12))
X(r'Find $\frac{1}{6}+\frac{2}{9}$.', r'$\frac{7}{18}$', Q(1,6)+Q(2,9)==Q(7,18))

T('05-06')
R(r'Work with the wholes. Work with the fractions. If the first fraction is too small, borrow 1 whole.')
F(S+r'Find $6\dfrac{2}{7}-2\dfrac{5}{7}$.', [
 (r'6\dfrac{2}{7}=5\dfrac{\blk}{7}', r'2 sevenths is too small. Borrow 1 whole. It is 7 sevenths.'),
 (r'5-2=\blk', r'Subtract the wholes.'),
 (r'\dfrac{9}{7}-\dfrac{5}{7}=\dfrac{\blk}{7}', r'Subtract the fractions. The answer is $3\frac{4}{7}$.')], ['9','3','4'])
P(r'Write the addition and the answer.\\[8pt]'+pies((4,4),(1,4),r=.55)+r'\\[4pt]{\Large$+$}\\[2pt]'+pies((4,4),(4,4),(1,4),r=.55), r'$1\frac{1}{4}+2\frac{1}{4}=3\frac{1}{2}$', 1+Q(1,4)+2+Q(1,4)==3+H)
P(S+r'$3\dfrac{2}{9}+1\dfrac{5}{9}$', r'$4\frac{7}{9}$', 3+Q(2,9)+1+Q(5,9)==4+Q(7,9))
P(S+r'$5\dfrac{6}{7}-3\dfrac{2}{7}$', r'$2\frac{4}{7}$', 5+Q(6,7)-3-Q(2,7)==2+Q(4,7))
P(S+r'$1\dfrac{1}{3}+4\dfrac{1}{6}$', r'$5\frac{1}{2}$', 5+Q(1,3)+Q(1,6)==5+H)
P(S+r'$2\dfrac{3}{4}+1\dfrac{5}{8}$', r'$4\frac{3}{8}$', 3+Q(3,4)+Q(5,8)==4+Q(3,8))
P(S+r'$7-2\dfrac{3}{5}$', r'$4\frac{2}{5}$', 7-2-Q(3,5)==4+Q(2,5))
P(S+r'$5\dfrac{1}{8}-2\dfrac{5}{8}$', r'$2\frac{1}{2}$', 3+Q(1,8)-Q(5,8)==2+H)
P(S+r'$6\dfrac{1}{4}-3\dfrac{2}{3}$', r'$2\frac{7}{12}$', 3+Q(1,4)-Q(2,3)==2+Q(7,12))
M(S+r'Garba wrote $5-2\dfrac{1}{3}=3\dfrac{1}{3}$. What went wrong? Write the correct answer.', r'The $\frac{1}{3}$ must be taken away too. $5=4\frac{3}{3}$, and $4\frac{3}{3}-2\frac{1}{3}=2\frac{2}{3}$.', 5-2-Q(1,3)==2+Q(2,3))
W(S+r'A baby has a mass of $3\dfrac{1}{4}$ kg at birth. It gains $1\dfrac{1}{2}$ kg. What is its mass now?', r'$4\frac{3}{4}$ kg', 4+Q(1,4)+H==4+Q(3,4))
W(S+r'A carpenter has a board $4\dfrac{1}{2}$ m long. The carpenter cuts off $1\dfrac{2}{3}$ m. How much is left?', r'$2\frac{5}{6}$ m', 3+H-Q(2,3)==2+Q(5,6))
X(r'Find $2\frac{2}{5}+4\frac{1}{5}$.', r'$6\frac{3}{5}$', 6+Q(3,5)==2+Q(2,5)+4+Q(1,5))
X(r'Find $4-1\frac{3}{8}$.', r'$2\frac{5}{8}$', 4-1-Q(3,8)==2+Q(5,8))
X(r'Find $1\frac{5}{6}+2\frac{1}{3}$.', r'$4\frac{1}{6}$', 3+Q(5,6)+Q(1,3)==4+Q(1,6))

T('05-07')
R(r'Multiply the tops. Multiply the bottoms. Change mixed numbers to improper fractions first.')
F(S+r'Find $\dfrac{2}{5}\times\dfrac{3}{4}$. \; \raisebox{-.6cm}{'+area(2,5,3,4,w=3,h=1.6)+r'} \; Dark: 6 of 20 parts', [
 (r'\text{tops: }2\times 3=\blk', r'2 rows of 3 are dark.'),
 (r'\text{bottoms: }5\times 4=\blk', r'The whole is 5 rows of 4.'),
 (r'\dfrac{6}{20}=\dfrac{\blk}{10}', r'Divide top and bottom by 2.')], ['6','20','3'])
P(S+r'The dark part is $\dfrac{1}{3}$ of $\dfrac{3}{4}$. Write the multiplication and the answer.\\[6pt]'+area(1,3,3,4), r'$\frac{1}{3}\times\frac{3}{4}=\frac{1}{4}$', Q(1,3)*Q(3,4)==Q(1,4))
P(S+r'Shade the picture to show $\dfrac{1}{2}\times\dfrac{3}{5}$. Write the answer.\\[6pt]'+area(1,2,3,5,shade=False), r'3 of 10 parts: $\frac{3}{10}$', H*Q(3,5)==Q(3,10))
P(S+r'$4\times\dfrac{1}{7}$', r'$\frac{4}{7}$', 4*Q(1,7)==Q(4,7))
P(S+r'$6\times\dfrac{3}{4}$ \enspace Write a mixed number.', r'$4\frac{1}{2}$', 6*Q(3,4)==4+H)
P(S+r'$\dfrac{1}{3}\times\dfrac{2}{9}$', r'$\frac{2}{27}$', Q(1,3)*Q(2,9)==Q(2,27))
P(S+r'Cancel first: \; $\dfrac{4}{9}\times\dfrac{3}{8}$', r'$\frac{1}{6}$', Q(4,9)*Q(3,8)==Q(1,6))
P(S+r'$1\dfrac{1}{3}\times\dfrac{3}{5}$', r'$\frac{4}{5}$', (1+Q(1,3))*Q(3,5)==Q(4,5))
P(S+r'$3\dfrac{1}{2}\times 1\dfrac{3}{7}$', r'5', (3+H)*(1+Q(3,7))==5)
M(S+r'Sani wrote $2\times\dfrac{3}{7}=\dfrac{6}{14}$. What went wrong? Write the correct answer.', r'Sani multiplied the bottom too. Two lots of 3 sevenths are 6 sevenths: $\frac{6}{7}$.', 2*Q(3,7)==Q(6,7))
W(S+r'A tin holds $\dfrac{2}{5}$ kg of milk powder. How many kilograms do 8 tins hold?', r'$3\frac{1}{5}$ kg', 8*Q(2,5)==3+Q(1,5))
W(S+r'$\dfrac{3}{4}$ of the pupils walk to school. $\dfrac{2}{3}$ of those pupils walk with a friend. What fraction of all the pupils walk with a friend?', r'$\frac{1}{2}$', Q(3,4)*Q(2,3)==H)
X(r'Find $3\times\frac{2}{11}$.', r'$\frac{6}{11}$', 3*Q(2,11)==Q(6,11))
X(r'Find $\frac{5}{12}\times\frac{4}{15}$.', r'$\frac{1}{9}$', Q(5,12)*Q(4,15)==Q(1,9))
X(r'Find $2\frac{1}{2}\times\frac{1}{5}$.', r'$\frac{1}{2}$', (2+H)*Q(1,5)==H)

T('05-08')
R(r'Keep the first fraction. Change $\div$ to $\times$. Turn the second fraction upside down.')
F(S+r'Find $4\div\dfrac{2}{3}$.', [
 (r'\dfrac{4}{1}\times\dfrac{\blk}{\blk}', r'Keep 4. Change $\div$ to $\times$. Turn $\frac{2}{3}$ upside down.'),
 (r'=\dfrac{\blk}{2}', r'$4\times 3$ on top, $1\times 2$ on the bottom'),
 (r'=\blk', r'So $\frac{2}{3}$ fits in 4 this many times.')], ['3','2','12','6'])
P(r'How many halves are in 3 wholes? Cut each circle in half. Write the division.\\[8pt]'+pies((0,1),(0,1),(0,1),r=.72), r'$3\div\frac{1}{2}=6$', 3/H==6)
P(S+r'Write the reciprocal.\\[8pt](a) $\dfrac{5}{8}$ \qquad (b) 9', r'(a) $\frac{8}{5}$ \; (b) $\frac{1}{9}$', 1/Q(5,8)==Q(8,5) and 1/Q(9)==Q(1,9))
P(S+r'$5\div\dfrac{1}{3}$', r'15', 5/Q(1,3)==15)
P(S+r'$\dfrac{1}{4}\div 2$ \enspace Cut the dark part in 2.\\[8pt]\fbar[5.4]{1}{4}', r'$\frac{1}{8}$', Q(1,4)/2==Q(1,8))
P(S+r'$\dfrac{6}{7}\div 3$', r'$\frac{2}{7}$', Q(6,7)/3==Q(2,7))
P(S+r'$\dfrac{2}{5}\div\dfrac{3}{10}$ \enspace Write a mixed number.', r'$1\frac{1}{3}$', Q(2,5)/Q(3,10)==1+Q(1,3))
P(S+r'$\dfrac{3}{4}\div\dfrac{5}{8}$ \enspace Write a mixed number.', r'$1\frac{1}{5}$', Q(3,4)/Q(5,8)==1+Q(1,5))
P(S+r'$3\dfrac{1}{2}\div 1\dfrac{3}{4}$', r'2', (3+H)/(1+Q(3,4))==2)
M(S+r'Lara worked out $\dfrac{2}{3}\div\dfrac{1}{4}$ like this: \; $\dfrac{3}{2}\times\dfrac{1}{4}=\dfrac{3}{8}$. What went wrong? Write the correct answer.', r'Lara turned the first fraction. Turn only the second: $\frac{2}{3}\times\frac{4}{1}=\frac{8}{3}=2\frac{2}{3}$', Q(2,3)/Q(1,4)==2+Q(2,3) and Q(3,2)*Q(1,4)==Q(3,8))
W(S+r'A bottle holds $\dfrac{3}{4}$ liter. How many bottles can you fill from 9 liters of water?', r'12 bottles', 9/Q(3,4)==12)
W(S+r'One lap of a track is $1\dfrac{1}{4}$ km. A race is 5 km. How many laps is that?', r'4 laps', 5/(1+Q(1,4))==4)
X(r'Find $7\div\frac{1}{2}$.', r'14', 7/H==14)
X(r'Find $\frac{4}{9}\div\frac{2}{3}$.', r'$\frac{2}{3}$', Q(4,9)/Q(2,3)==Q(2,3))
X(r'Find $\frac{1}{5}\div 3$.', r'$\frac{1}{15}$', Q(1,5)/3==Q(1,15))

T('05-09')
R(r'Draw the whole as one bar. Cut it into equal parts. Find what one part is worth.')
F(S+r'Increase 48 by $\dfrac{1}{6}$. Then decrease 48 by $\dfrac{1}{6}$.\\[4pt]\hspace*{1em}'+bar((1.1,'8',D),*[(1.1,'','white')]*5,top='48'), [
 (r'48\div 6=\blk', r'One sixth of 48'),
 (r'48+8=\blk', r'Increase: add it on.'),
 (r'48-8=\blk', r'Decrease: take it away.')], ['8','56','40'])
P(S+r'35 pupils are in a class. $\dfrac{2}{5}$ can swim. How many cannot swim?\\[4pt]'+bar((1.1,'swim',D),(1.1,'swim',D),*[(1.1,'','white')]*3,top='35'), r'21 pupils', 35-Q(2,5)*35==21)
P(S+r'$\dfrac{3}{4}$ of a number is 27. Find the number.\\[4pt]'+bar(*[(1.4,'',D)]*3,(1.4,'','white'),top='?'), r'36', Q(3,4)*36==27)
P(S+r'Round to the nearest whole number.\\[8pt](a) $5\dfrac{5}{8}$ \qquad (b) $8\dfrac{2}{7}$', r'(a) 6 \; (b) 8', Q(5,8)>H and Q(2,7)<H)
P(S+r'Estimate $6\dfrac{1}{9}+2\dfrac{7}{8}$.', r'about $6+3=9$', Q(1,9)<H and Q(7,8)>H and 6+3==9)
P(S+r'Decrease 56 by $\dfrac{3}{8}$.', r'35', 56-Q(3,8)*56==35)
P(S+r'A bus fare of {\naira}1,800 goes up by $\dfrac{1}{6}$. What is the new fare?', r'{\naira}2,100', 1800+Q(1800,6)==2100)
P(S+r'Ada has 80 nuts. Ada eats $\dfrac{1}{4}$ of them. Ada gives away $\dfrac{1}{3}$ of the rest. How many are left?', r'40 nuts', 80*Q(3,4)*Q(2,3)==40)
P(S+r'Musa spends $\dfrac{4}{5}$ of his money. He has {\naira}300 left. How much did he have at first?', r'{\naira}1,500', 1500-Q(4,5)*1500==300)
M(S+r'Decrease 40 by $\dfrac{1}{5}$. Tari wrote $40-\dfrac{1}{5}=39\dfrac{4}{5}$. What went wrong? Write the correct answer.', r'Take away $\frac{1}{5}$ \emph{of 40}, not the number $\frac{1}{5}$. $40\div 5=8$ and $40-8=32$.', 40-Q(1,5)*40==32)
W(S+r'A family uses $\dfrac{1}{2}$ of a tank of water on Monday. It uses $\dfrac{2}{3}$ of the rest on Tuesday. 30 liters are left. How much was in the tank at first?', r'180 liters', 180*H*Q(1,3)==30)
W(S+r'Football boots cost {\naira}9,000. In a sale the price is cut by $\dfrac{2}{9}$. What is the sale price?', r'{\naira}7,000', 9000-Q(2,9)*9000==7000)
X(r'Increase 36 by $\frac{1}{4}$.', r'45', 36+Q(36,4)==45)
X(r'Estimate $\frac{3}{5}$ of 49.', r'about 30 ($\frac{3}{5}$ of 50)', Q(3,5)*50==30)
X(r'$\frac{3}{7}$ of a number is 21. What is the number?', r'49', Q(3,7)*49==21)

T('05-10')
R(r'First brackets. Then powers. Then $\times$ and $\div$, left to right. Last, $+$ and $-$, left to right.')
F(S+r'Find $\dfrac{1}{6}+\dfrac{2}{3}\times\dfrac{1}{2}$.', [
 (r'\dfrac{2}{3}\times\dfrac{1}{2}=\dfrac{1}{\blk}', r'Multiply first. Cancel the 2s.'),
 (r'\dfrac{1}{6}+\dfrac{1}{3}=\dfrac{1}{6}+\dfrac{\blk}{6}', r'Then add. Make the bottoms the same.'),
 (r'=\dfrac{\blk}{6}=\dfrac{1}{2}', r'Add the tops. Simplify.')], ['3','2','3'])
P(S+r'Underline the step you do first. Find the answer.\\[8pt]$\dfrac{1}{8}+\dfrac{1}{2}\times\dfrac{3}{4}$', r'multiply first; $\frac{1}{2}$', Q(1,8)+H*Q(3,4)==H)
P(S+r'$\dfrac{5}{6}-\dfrac{1}{2}\times\dfrac{1}{3}$', r'$\frac{2}{3}$', Q(5,6)-H*Q(1,3)==Q(2,3))
P(S+r'$\left(\dfrac{1}{5}+\dfrac{3}{10}\right)\times\dfrac{4}{5}$', r'$\frac{2}{5}$', (Q(1,5)+Q(3,10))*Q(4,5)==Q(2,5))
P(S+r'$\left(\dfrac{7}{8}-\dfrac{1}{4}\right)\div\dfrac{5}{4}$', r'$\frac{1}{2}$', (Q(7,8)-Q(1,4))/Q(5,4)==H)
P(S+r'$\left(\dfrac{1}{4}\right)^2+\dfrac{3}{16}$', r'$\frac{1}{4}$', Q(1,4)**2+Q(3,16)==Q(1,4))
P(S+r'$\dfrac{3}{5}$ of $\left(\dfrac{1}{3}+\dfrac{1}{2}\right)$', r'$\frac{1}{2}$', Q(3,5)*(Q(1,3)+H)==H)
P(r'Simplify: \; $'+over(r'\tfrac{2}{3}',r'\tfrac{1}{6}')+'$', r'4', Q(2,3)/Q(1,6)==4)
P(r'Simplify: \; $'+over(r'1+\tfrac{1}{5}',r'1-\tfrac{2}{5}')+'$', r'2', (1+Q(1,5))/(1-Q(2,5))==2)
M(S+r'Efe wrote $\dfrac{1}{2}+\dfrac{1}{2}\times\dfrac{1}{4}=1\times\dfrac{1}{4}=\dfrac{1}{4}$. What went wrong? Write the correct answer.', r'Efe added first. Multiply first: $\frac{1}{2}\times\frac{1}{4}=\frac{1}{8}$. Then $\frac{1}{2}+\frac{1}{8}=\frac{5}{8}$.', H+H*Q(1,4)==Q(5,8))
W(S+r'A tailor has 6 m of cloth. The tailor makes 5 caps. Each cap uses $\dfrac{3}{4}$ m. How much cloth is left?', r'$6-5\times\frac{3}{4}=2\frac{1}{4}$ m', 6-5*Q(3,4)==2+Q(1,4))
W(S+r'A nurse has $\dfrac{1}{4}$ liter of clean water. The nurse adds 2 bottles of $\dfrac{2}{5}$ liter. How much water is that?', r'$\frac{1}{4}+2\times\frac{2}{5}=1\frac{1}{20}$ liters', Q(1,4)+2*Q(2,5)==1+Q(1,20))
X(r'Find $\frac{2}{3}-\frac{1}{3}\times\frac{1}{2}$.', r'$\frac{1}{2}$', Q(2,3)-Q(1,3)*H==H)
X(r'Find $\left(\frac{3}{5}-\frac{1}{10}\right)\times\frac{2}{5}$.', r'$\frac{1}{5}$', (Q(3,5)-Q(1,10))*Q(2,5)==Q(1,5))
X(r'Find $\left(\frac{2}{3}\right)^2+\frac{1}{9}$.', r'$\frac{5}{9}$', Q(2,3)**2+Q(1,9)==Q(5,9))
