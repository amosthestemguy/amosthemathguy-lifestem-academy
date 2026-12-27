from api import *

# ---------- figures and helpers ----------
def line(a,b,st,lab,w=6.4):
    p=lambda v:w*(v-a)/(b-a); s=r'\begin{tikzpicture}[font=\footnotesize]\draw[thick,<->,>=Stealth] (-.35,0)--(%.3f,0);'%(w+.35)
    for v in range(a,b+1,st): s+=(r'\draw[thick] (%.3f,.13)--(%.3f,-.13) node[below]{$%s$};'%(p(v),p(v),v) if v in lab else r'\draw (%.3f,.08)--(%.3f,-.08);'%(p(v),p(v)))
    return s+r'\end{tikzpicture}'
def rect(r,c,u=.42,fill='black!12'): return r'\begin{tikzpicture}[x=%scm,y=%scm,baseline=(current bounding box.north)]\draw[fill=%s] (0,0) rectangle (%d,%d);\draw[step=%scm] (0,0) grid (%d,%d);\end{tikzpicture}'%(u,u,fill,c,r,u,c,r)
def table(nums,per,u=.62):
    s=r'\begin{tikzpicture}[x=%scm,y=%scm]'%(u,u)
    for i,v in enumerate(nums): s+=r'\draw (%d,%d) rectangle ++(1,-1) node[midway,font=\normalsize] {%s};'%(i%per,-(i//per),v)
    return s+r'\end{tikzpicture}'
def venn(na,nb,A,AB,B):
    return r'\begin{tikzpicture}[font=\normalsize]\draw[thick] (0,0) circle (1.35) (1.7,0) circle (1.35);\node[font=\small] at (-.5,1.6) {%s};\node[font=\small] at (2.2,1.6) {%s};\node[align=center] at (-.6,0) {%s};\node[align=center] at (.85,0) {%s};\node[align=center] at (2.3,0) {%s};\end{tikzpicture}'%(na,nb,A,AB,B)
def tree(top,l,r,rl,rr):
    "top splits into l (prime) and r; r splits into rl and rr. '' is a box to fill"
    n=lambda nm,x,y,t:r'\node[%s,minimum size=.8cm] (%s) at (%.2f,%.2f) {%s};'%('draw,circle,inner sep=0pt' if t else 'draw,inner sep=0pt',nm,x,y,t)
    return r'\begin{tikzpicture}[font=\normalsize]'+n('t',0,0,top)+n('l',-1,-1.2,l)+n('r',1,-1.2,r)+n('a',.2,-2.4,rl)+n('b',1.8,-2.4,rr)+r'\draw (t)--(l) (t)--(r) (r)--(a) (r)--(b);\end{tikzpicture}'
def fac(n): return [d for d in range(1,n+1) if n%d==0]
def prime(n): return len(fac(n))==2
def pf(n): return [p for p,e in sorted(sp.factorint(n).items()) for _ in range(e)]
lcm=math.lcm

T('04-01')
R(r'Factors come in pairs. Test 1, 2, 3 and so on. \; Multiples are the numbers in the times table.')
F(r'Find all the factors of 28.', [
 (r'1\times\blk\qquad 2\times\blk', r'Start with 1. Then test 2.'),
 (r'4\times\blk', r'3 does not work. 5 and 6 do not work. Stop at 7.'),
 (r'1,\ 2,\ 4,\ 7,\ \blk,\ 28', r'Write them in order.')], ['28','14','7','14'])
P(r'Which factor pair of 14 does each rectangle show?\\[6pt]'+rect(2,7)+r'\\[8pt]'+rect(1,14), r'$2\times 7$ and $1\times 14$', 2*7==1*14==14)
P(r'Draw jumps of 3 from 0. Write the first five multiples of 3.\\[24pt]'+line(0,15,1,(0,5,10,15)), r'3, 6, 9, 12, 15', [3*i for i in range(1,6)]==[3,6,9,12,15])
P(r'Find all the factors of 24.', r'1, 2, 3, 4, 6, 8, 12, 24', fac(24)==[1,2,3,4,6,8,12,24])
P(r'Find all the factors of 30.', r'1, 2, 3, 5, 6, 10, 15, 30', fac(30)==[1,2,3,5,6,10,15,30])
P(r'Find all the factors of 13.', r'1, 13', fac(13)==[1,13])
P(r'Write the first five multiples of 9.', r'9, 18, 27, 36, 45', [9*i for i in range(1,6)]==[9,18,27,36,45])
P(r'(a) Is 8 a factor of 72?\\[20pt](b) Is 8 a factor of 50?', r'(a) yes \; (b) no', 72%8==0 and 50%8!=0)
P(r'Find a number between 30 and 50 that is a multiple of 5 and of 8.', r'40', [n for n in range(31,50) if n%5==0 and n%8==0]==[40])
M(r'Find all the factors of 12. Uju wrote 12, 24, 36. What went wrong? Write the correct answer.', r'Those are multiples of 12. The factors divide 12: 1, 2, 3, 4, 6, 12.', fac(12)==[1,2,3,4,6,12])
W(r'32 chairs stand in equal rows. There are more than 3 rows and fewer than 10. How many rows can there be?', r'4 or 8 rows', [r for r in fac(32) if 3<r<10]==[4,8])
W(r'A patient takes a medicine every 6 hours. The first dose is at hour 0. At which hours are the next four doses?', r'hours 6, 12, 18, 24', [6*i for i in range(1,5)]==[6,12,18,24])
X(r'Find all the factors of 50.', r'1, 2, 5, 10, 25, 50', fac(50)==[1,2,5,10,25,50])
X(r'Write the first four multiples of 11.', r'11, 22, 33, 44', [11*i for i in range(1,5)]==[11,22,33,44])
X(r'Is 7 a factor of 84?', r'yes', 84%7==0)

T('04-02')
R(r'\textbf{2, 5, 10:} look at the last digit. \; \textbf{3, 9:} add the digits. \; \textbf{4:} look at the last two digits.')
F(r'Does 9 divide 4,653?', [
 (r'4+6+5+3=\blk', r'Add the digits.'),
 (r'18\div 9=\blk', r'9 divides the digit sum.'),
 (r'\text{Does 9 divide 4,653? }\blk', r'Write yes or no.')], ['18','2','yes'])
P(r'Circle the numbers that 5 divides.\\[8pt]45 \quad 52 \quad 70 \quad 83 \quad 95', r'45, 70, 95', [n for n in (45,52,70,83,95) if n%5==0]==[45,70,95])
P(r'(a) Does 2 divide 794?\\[20pt](b) Does 10 divide 794?', r'(a) yes \; (b) no', 794%2==0 and 794%10!=0)
P(r'Does 3 divide 528?\\[6pt]$5+2+8=\blk$', r'15; yes', 5+2+8==15 and 528%3==0)
P(r'Does 3 divide 713?', r'no: $7+1+3=11$', 713%3!=0 and 7+1+3==11)
P(r'Does 9 divide 2,385?', r'yes: $2+3+8+5=18$', 2385%9==0 and 2+3+8+5==18)
P(r'(a) Does 4 divide 932?\\[20pt](b) Does 4 divide 1,514?', r'(a) yes: $32\div 4=8$ \; (b) no', 932%4==0 and 1514%4!=0)
P(r'Write yes or no in each box.\\[6pt]{\renewcommand{\arraystretch}{1.5}\small\begin{tabular}{|c|*{6}{>{\centering\arraybackslash}p{.5cm}|}}\hline Divides&2&3&4&5&9&10\\\hline 120&&&&&&\\\hline 225&&&&&&\\\hline\end{tabular}}', r'120: yes to 2, 3, 4, 5, 10, no to 9; 225: yes to 3, 5, 9, no to 2, 4, 10', [d for d in (2,3,4,5,9,10) if 120%d==0]==[2,3,4,5,10] and [d for d in (2,3,4,5,9,10) if 225%d==0]==[3,5,9])
P(r'3 divides $4\blk1$. Which digits fit?', r'1, 4, 7', [d for d in range(10) if (401+10*d)%3==0]==[1,4,7])
M(r'Nkechi says, “3 divides 413, because 413 ends in 3.” What went wrong? Does 3 divide 413?', r'For 3, add the digits: $4+1+3=8$. 3 does not divide 8, so 3 does not divide 413.', 413%3!=0 and 4+1+3==8)
W(r'A factory has 3,456 bottles. It packs 9 in each carton. Are any bottles left over? Do not do the long division.', r'No. $3+4+5+6=18$, and 9 divides 18.', 3456%9==0 and 3+4+5+6==18)
W(r'From 2001 to 2099, a year is a leap year when 4 divides it. Which are leap years: 2016, 2022, 2024, 2030?', r'2016 and 2024', [y for y in (2016,2022,2024,2030) if y%4==0]==[2016,2024])
X(r'Does 9 divide 738?', r'yes: $7+3+8=18$', 738%9==0)
X(r'Does 4 divide 5,728?', r'yes: $28\div 4=7$', 5728%4==0)
X(r'5 divides $36\square$. Which digits fit?', r'0 and 5', [d for d in range(10) if (360+d)%5==0]==[0,5])

T('04-03',cols=3)
R(r'A prime number has exactly two factors: 1 and itself. \; To write a number as primes, split it until every end is prime.')
F(r'Write 90 as a product of primes.', [
 (r'90=2\times\blk', r'Start with the smallest prime, 2.'),
 (r'45=3\times\blk', r'$4+5=9$, so 3 divides 45.'),
 (r'15=3\times\blk', r'3 works again. 5 is prime. Stop.'),
 (r'90=2\times 3\times 3\times\blk', r'Write the primes in order.')], ['45','15','5','5'])
P(r'Circle the prime numbers.\\[8pt]19 \enspace 21 \enspace 31 \enspace 39 \enspace 41', r'19, 31, 41', [n for n in (19,21,31,39,41) if prime(n)]==[19,31,41])
P(r'Fill in the tree for 42.\\[6pt]'+tree('42','','6','2','')+r'\\[4pt]', r'7 and 3', 7*6==42 and 2*3==6)
P(r'(a) Is 23 prime?\\[20pt](b) Is 33 prime?', r'(a) yes \; (b) no: $33=3\times 11$', prime(23) and pf(33)==[3,11])
P(r'Is 57 prime? Add the digits first.', r'no: $57=3\times 19$', pf(57)==[3,19])
P(r'Write 20 as a product of primes.', r'$2\times 2\times 5$', pf(20)==[2,2,5])
P(r'Write 54 as a product of primes.', r'$2\times 3\times 3\times 3$', pf(54)==[2,3,3,3])
P(r'Write 132 as a product of primes.', r'$2\times 2\times 3\times 11$', pf(132)==[2,2,3,11])
P(r'Two primes add up to 24. Find all three pairs.', r'5 and 19, 7 and 17, 11 and 13', [(p,24-p) for p in range(2,13) if prime(p) and prime(24-p)]==[(5,19),(7,17),(11,13)])
M(r'Ibrahim says, “9 is prime, because 9 is odd.” What went wrong? Is 9 prime?', r'An odd number can have more than two factors. $9=3\times 3$, so 9 is not prime.', 9%2==1 and pf(9)==[3,3])
W(r'Long ago in Egypt, Eratosthenes found primes by crossing out multiples. Cross out the multiples of 2, 3, 5 and 7. Which primes are left?\\[6pt]'+table(range(71,81),5,.72), r'71, 73, 79', [n for n in range(71,81) if prime(n)]==[71,73,79])
W(r'Some cicadas (insects) in America come out of the ground every 13 years. Others come out every 17 years. Are both numbers prime?', r'Yes. 13 has only the factors 1 and 13. 17 has only 1 and 17.', prime(13) and prime(17))
X(r'Is 43 prime?', r'yes', prime(43))
X(r'Write 66 as a product of primes.', r'$2\times 3\times 11$', pf(66)==[2,3,11])
X(r'What number is $2^2\times 3\times 7$?', r'84', 2**2*3*7==84)

T('04-04',cols=3)
R(r'List the factors of both numbers. Find the ones they share. Take the biggest.')
F(r'Find the GCF of 20 and 28.', [
 (r'20:\ 1,\ 2,\ 4,\ 5,\ \blk,\ 20', r'Factors of 20'),
 (r'28:\ 1,\ 2,\ 4,\ 7,\ \blk,\ 28', r'Factors of 28'),
 (r'\text{They share 1, 2 and }\blk.', r'These are in both lists.'),
 (r'\text{GCF}=\blk', r'Take the biggest.')], ['10','14','4','4'])
P(r'Read the picture of the factors. What is the GCF of 18 and 27?\\[4pt]'+venn('18','27',r'2\\6\\18',r'1\\3\\9',r'27'), r'9', sorted(set(fac(18))&set(fac(27)))==[1,3,9] and gcd(18,27)==9)
P(r'These are prime factors. Multiply the shared ones to find the GCF.\\[4pt]'+venn('42','70','3',r'2\\7','5'), r'14', pf(42)==[2,3,7] and pf(70)==[2,5,7] and gcd(42,70)==14)
P(r'Find the GCF of 8 and 12.', r'4', gcd(8,12)==4)
P(r'Find the GCF of 21 and 35.', r'7', gcd(21,35)==7)
P(r'Find the GCF of 9 and 16.', r'1', gcd(9,16)==1)
P(r'Find the GCF of 6 and 24.', r'6', gcd(6,24)==6)
P(r'Find the GCF of 48 and 80.', r'16', gcd(48,80)==16)
P(r'Find the GCF of 30 and 45. Then write this fraction in simplest form.\\[6pt]$\dfrac{30}{45}$', r'15; $\frac{2}{3}$', gcd(30,45)==15 and Q(30,45)==Q(2,3))
M(r'Ebuka says, “2 divides 12 and 2 divides 20. So the GCF of 12 and 20 is 2.” What went wrong? Write the correct answer.', r'2 is shared, but it is not the greatest. 4 divides both too. The GCF is 4.', gcd(12,20)==4)
W(r'Euclid, a Greek teacher, found the GCF by taking the smaller number from the bigger again and again. Use this for 35 and 21.\\[5pt]$35-21=14$\\[4pt]$21-14=\blk$\\[4pt]$14-7=\blk$', r'7 and 7. The numbers are now the same, so the GCF is 7.', 21-14==7 and 14-7==7 and gcd(35,21)==7)
W(r'A nurse has 40 masks and 24 gloves. The nurse makes as many equal packs as possible. How many packs?', r'8 packs', gcd(40,24)==8)
X(r'Find the GCF of 12 and 30.', r'6', gcd(12,30)==6)
X(r'Find the GCF of 25 and 40.', r'5', gcd(25,40)==5)
X(r'Find the GCF of 42 and 56.', r'14', gcd(42,56)==14)

T('04-05',cols=3)
R(r'Go along the multiples of the bigger number. Stop at the first one that the other number divides.')
F(r'Find the LCM of 6 and 10.', [
 (r'10,\ 20,\ \blk', r'Go along the multiples of 10. 6 does not divide 10 or 20.'),
 (r'30\div 6=\blk', r'6 divides this one. Stop.'),
 (r'\text{LCM}=\blk', r'The first number in both lists')], ['30','5','30'])
P(r'Draw jumps of 3 above the line. Draw jumps of 5 below it. Where do they first meet?\\[24pt]'+line(0,15,1,(0,5,10,15),w=4.4)+r'\\[16pt]', r'15', lcm(3,5)==15)
P(r'Finish the lists. Find the LCM of 4 and 10.\\[6pt]4, 8, 12, \blk, \blk\\[6pt]10, \blk\\[6pt]LCM $=\blk$', r'16, 20; 20; LCM 20', (4*4,4*5,2*10)==(16,20,20) and lcm(4,10)==20)
P(r'Find the LCM of 4 and 7.', r'28', lcm(4,7)==28)
P(r'Find the LCM of 5 and 15.', r'15', lcm(5,15)==15)
P(r'Find the LCM of 8 and 12.', r'24', lcm(8,12)==24)
P(r'Find the LCM of 9 and 12.', r'36', lcm(9,12)==36)
P(r'These are prime factors. Multiply all of them to find the LCM.\\[4pt]'+venn('14','21','2','7','3'), r'42', pf(14)==[2,7] and pf(21)==[3,7] and lcm(14,21)==42)
P(r'Find the LCM of 4, 5 and 8.', r'40', lcm(4,5,8)==40)
M(r'Find the LCM of 10 and 15. Zara wrote $10\times 15=150$. What went wrong? Write the correct answer.', r'150 is in both lists, but it is not the first. Go along 15, 30. 10 divides 30. The LCM is 30.', lcm(10,15)==30)
W(r'Ayo takes one tablet every 8 hours and another every 12 hours. Ayo takes both now. After how many hours does Ayo next take both together?', r'24 hours', lcm(8,12)==24)
W(r'Two drummers start together. One hits a big drum every 4 beats. The other hits it every 6 beats. On which beat do they next hit together?', r'beat 12', lcm(4,6)==12)
X(r'Find the LCM of 3 and 8.', r'24', lcm(3,8)==24)
X(r'Find the LCM of 15 and 20.', r'60', lcm(15,20)==60)
X(r'Find the LCM of 9 and 45.', r'45', lcm(9,45)==45)

T('04-06')
R(r'Cutting or sharing into equal parts: use the GCF. \; Meeting again: use the LCM.')
F(r'Two ropes are 18 m and 30 m long. Cut them into equal pieces, as long as possible. How many pieces?', [
 (r'\text{GCF of 18 and 30}=\blk', r'Cut equal pieces: use the GCF. Each piece is 6 m.'),
 (r'18\div 6=\blk\qquad 30\div 6=\blk', r'Pieces from each rope'),
 (r'3+5=\blk', r'Add the pieces.')], ['6','3','5','8'])
P(r'Cut both strips into equal pieces, as long as possible. How long is one piece?\\[6pt]\begin{tikzpicture}[font=\small]\draw[thick,fill=black!12] (0,0) rectangle (3.6,.55) node[midway] {12 cm};\draw[thick,fill=black!12] (0,-.85) rectangle (6,-.3) node[midway] {20 cm};\end{tikzpicture}', r'4 cm', gcd(12,20)==4)
P(r'Square tiles cover this floor. They are as big as possible. How big is a tile?\\[6pt]\begin{tikzpicture}[font=\small]\draw[thick,fill=black!8] (0,0) rectangle (3.2,2.4);\node[above] at (1.6,2.4) {200 cm};\node[right] at (3.2,1.2) {150 cm};\end{tikzpicture}', r'50 cm by 50 cm', gcd(200,150)==50)
P(r'Two bells ring together now. They ring every 8 minutes and every 10 minutes. When do they next ring together?', r'in 40 minutes', lcm(8,10)==40)
P(r'Make equal bags from 28 red beads and 42 blue beads. What is the most bags you can make?', r'14 bags', gcd(28,42)==14)
P(r'Pens come in packs of 4. Books come in packs of 10. What is the smallest equal number of each?', r'20', lcm(4,10)==20)
P(r'Two boards are 56 cm and 72 cm. Cut equal pieces, as long as possible. How many pieces?', r'16 pieces of 8 cm', gcd(56,72)==8 and 7+9==16 and (56+72)//8==16)
P(r'Three buses leave together. They leave every 4, 5 and 10 minutes. When do they next leave together?', r'in 20 minutes', lcm(4,5,10)==20)
P(r'A basket has between 30 and 50 eggs. In 5s or in 8s, 2 eggs are left. How many eggs?', r'42 eggs', [n for n in range(31,50) if n%5==2 and n%8==2]==[42])
M(r'Two buses leave together. One leaves every 6 minutes and one every 10 minutes. Ola says they next leave together in 2 minutes. What went wrong? Write the correct answer.', r'Ola used the GCF. “Together again” needs the LCM of 6 and 10. They leave together in 30 minutes.', gcd(6,10)==2 and lcm(6,10)==30)
W(r'A clinic has 48 bandages and 64 plasters. It makes as many equal first aid kits as it can. How many kits? What is in each?', r'16 kits, with 3 bandages and 4 plasters in each', gcd(48,64)==16 and (48//16,64//16)==(3,4))
W(r'Two lights on a tower flash together. One flashes every 12 seconds, the other every 20 seconds. After how many seconds do they next flash together?', r'60 seconds', lcm(12,20)==60)
X(r'Bells ring every 4 and every 14 minutes. How often do they ring together?', r'every 28 minutes', lcm(4,14)==28)
X(r'Cut 21 m and 49 m into the longest equal pieces. How long is a piece?', r'7 m', gcd(21,49)==7)
X(r'18 red and 45 blue beads go in equal bags. What is the most bags?', r'9 bags', gcd(18,45)==9)

T('04-07')
R(r'\raggedright The exponent tells how many times to write the number: \mbox{$4^3=4\times 4\times 4$.} It is not $4\times 3$.')
F(r'What is $3^5$?', [
 (r'3^5=3\times 3\times 3\times 3\times 3', r'Five 3s are multiplied.'),
 (r'3,\ 9,\ \blk,\ \blk,\ \blk', r'Multiply by 3 each time.'),
 (r'3^5=\blk', r'It is not $3\times 5=15$.')], ['27','81','243','243'])
P(r'Write this with an exponent. How many small squares?\\[6pt]'+rect(7,7,.38), r'$7^2=49$', 7**2==49)
P(r'Draw a square around $5^2$ small squares. Shade it. How many did you shade?\\[6pt]'+rect(6,8,.45,'white'), r'a 5 by 5 square; 25', 5**2==25)
P(r'(a) $8^2$ \qquad (b) $12^2$', r'(a) 64 \; (b) 144', (8**2,12**2)==(64,144))
P(r'(a) $3^3$ \qquad (b) $7^3$', r'(a) 27 \; (b) 343', (3**3,7**3)==(27,343))
P(r'(a) $2^4$ \qquad (b) $4^4$', r'(a) 16 \; (b) 256', (2**4,4**4)==(16,256))
P(r'Which is bigger, $3^4$ or $4^3$?', r'$3^4$: 81 is bigger than 64', 3**4==81 and 4**3==64)
P(r'Find $6^2+2^3$.', r'$36+8=44$', 6**2+2**3==44)
P(r'Write 108 as primes with exponents.', r'$2^2\times 3^3$', 2**2*3**3==108)
M(r'Rukayat wrote $5^3=5\times 3=15$. What went wrong? Write the correct answer.', r'The 3 tells how many 5s to multiply. $5^3=5\times 5\times 5=125$', 5**3==125)
W(r'One germ splits into 2 every 20 minutes. Each new germ does the same. Start with 1 germ. How many are there after 3 hours?', r'9 splits: $2^9=512$ germs', Q(180,20)==9 and 2**9==512)
W(r'A cube box is 9 sugar cubes long, 9 wide and 9 high. How many sugar cubes fill it?', r'$9^3=729$ sugar cubes', 9**3==729)
X(r'What is $11^2$?', r'121', 11**2==121)
X(r'Write $10^4$ as a whole number.', r'10,000', 10**4==10000)
X(r'Find $7^2-3^2$.', r'$49-9=40$', 7**2-3**2==40)

T('04-08')
R(r'A root undoes a power. $7^2=49$, so $\sqrt{49}=7$. \; $4^3=64$, so $\sqrt[3]{64}=4$.')
F(r'A square yard has an area of 256 m$^2$. Find its side and the distance around it.', [
 (r'10\times 10=100', r'Too small. Try a bigger number.'),
 (r'16\times 16=\blk', r'This is the area.'),
 (r'\sqrt{256}=\blk', r'The side is this many meters.'),
 (r'4\times 16=\blk', r'A square has 4 equal sides.')], ['256','16','64'])
P(r'This square has 64 small squares. Find $\sqrt{64}$.\\[6pt]'+rect(8,8,.36), r'8', 8*8==64)
P(r'(a) Find $\sqrt{16}$.\\[20pt](b) Find $\sqrt{169}$.', r'(a) 4 \; (b) 13', 4**2==16 and 13**2==169)
P(r'Find $\sqrt{484}$. Use primes:\\[4pt]$484=2\times 2\times 11\times 11$', r'$2\times 11=22$', 2*2*11*11==484 and 22**2==484)
P(r'(a) Find $\sqrt[3]{1}$.\\[20pt](b) Find $\sqrt[3]{512}$.', r'(a) 1 \; (b) 8', 1**3==1 and 8**3==512)
P(r'Find $\sqrt{\dfrac{25}{49}}$.', r'$\frac{5}{7}$', Q(5,7)**2==Q(25,49))
P(r'Find $\sqrt{0.81}$.', r'0.9', Q(9,10)**2==Q(81,100))
P(r'Find $x$ when $x^2=289$.', r'17', 17**2==289)
P(r'$45=3\times 3\times 5$. Find the smallest number to multiply 45 by to make a perfect square.', r'5', min(k for k in range(1,50) if math.isqrt(45*k)**2==45*k)==5)
M(r'Bola wrote $\sqrt{100}=50$. What went wrong? Write the correct answer.', r'Bola took half of 100. Ask which number times itself makes 100. $10\times 10=100$, so $\sqrt{100}=10$.', 10**2==100 and 50**2!=100)
W(r'A square farm has an area of 625 m$^2$. How long is one side? How long is the fence around it?', r'25 m; 100 m', 25**2==625 and 4*25==100)
W(r'A water tank is a cube. It holds 8 m$^3$ of water. How deep is it?', r'2 m', 2**3==8)
X(r'Find $\sqrt{361}$.', r'19', 19**2==361)
X(r'Find $\sqrt{49}+\sqrt{9}$.', r'$7+3=10$', math.isqrt(49)+math.isqrt(9)==10)
X(r'Find $\sqrt[3]{125}-\sqrt{16}$.', r'$5-4=1$', 5**3==125 and 4**2==16 and 5-4==1)
