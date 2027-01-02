from api import *
from math import perm
f_=factorial
def fig(s): return r'\par\vspace{3pt}{\centering '+s+r'\par}'
def TK(b,o=''): return r'\begin{tikzpicture}[font=\footnotesize,line cap=round,line join=round,>=Stealth'+o+']'+b+r'\end{tikzpicture}'
def tab(h,top,k,row):
    return r'\par\vspace{3pt}{\scriptsize\setlength{\tabcolsep}{2.6pt}\renewcommand{\arraystretch}{1.25}\begin{tabular}{|l|'+'c|'*len(top)+r'}\hline '+h+'&'+'&'.join(map(str,top))+r'\\\hline '+k+'&'+'&'.join(map(str,row))+r'\\\hline\end{tabular}\par}'
def mean(xs,fs): return Q(sum(a*b for a,b in zip(xs,fs)),sum(fs))
def var(xs,fs=None):
    fs=fs or [1]*len(xs); m=mean(xs,fs); return Q(sum(b*(a-m)**2 for a,b in zip(xs,fs)))/sum(fs)
def md(xs): m=Q(sum(xs),len(xs)); return sum(abs(a-m) for a in xs)/len(xs)
def at(lo,w,fs,pos):
    """value at a position: lo = first lower boundary, w = width"""
    F0=0
    for i,g in enumerate(fs):
        if F0+g>=pos: return float(lo+w*i+Q(pos-F0,g)*w)
        F0+=g
def mode(lo,w,fs):
    i=fs.index(max(fs)); a,b=fs[i]-fs[i-1],fs[i]-fs[i+1]; return float(lo+w*i+Q(a,a+b)*w)
def cum(fs): return list(itertools.accumulate(fs))
def hist(bars,xt,ym,xl,sx=.11,sy=.36):
    s=r'\draw[black!25,thin,xstep=%scm,ystep=%scm] (0,0) grid (%.3f,%.3f);'%(5*sx,sy,bars[-1][1]*sx,ym*sy)
    for a,b,h in bars: s+=r'\filldraw[fill=black!15,semithick] (%.3f,0) rectangle (%.3f,%.3f);'%(a*sx,b*sx,h*sy)
    s+=r'\draw[semithick,->] (0,0)--(%.3f,0);\draw[semithick,->] (0,0)--(0,%.3f) node[above,font=\tiny]{Frequency density};'%(bars[-1][1]*sx+.3,ym*sy+.15)
    for t in xt: s+=r'\node[below,font=\tiny] at (%.3f,0){%d};'%(t*sx,t)
    for t in range(0,ym+1): s+=r'\node[left,font=\tiny] at (0,%.3f){%d};'%(t*sy,t)
    return TK(s+r'\node[below,font=\tiny] at (%.3f,-.25){%s};'%(bars[-1][1]*sx/2,xl))
def ogive(xm,ym,dx,dy,xl,pts=None,xt=None,sx=.085,sy=.034,xs=0):
    X=lambda v:(v-xs)*sx
    s=r'\draw[black!30,thin,xstep=%scm,ystep=%scm] (0,0) grid (%.3f,%.3f);'%(dx*sx/2,dy*sy/2,X(xm),ym*sy)
    s+=r'\draw[semithick,->] (0,0)--(%.3f,0);\draw[semithick,->] (0,0)--(0,%.3f) node[above,font=\tiny]{Cumulative frequency};'%(X(xm)+.25,ym*sy+.2)
    for i in range(int((xm-xs)/dx)+1): s+=r'\node[below,font=\tiny] at (%.3f,0){%g};'%(i*dx*sx,xs+i*dx)
    for i in range(int(ym/dy)+1): s+=r'\node[left,font=\tiny] at (0,%.3f){%d};'%(i*dy*sy,i*dy)
    if pts:
        s+=r'\draw[semithick] plot[smooth,tension=.4] coordinates {'+''.join('(%.3f,%.3f)'%(X(a),b*sy) for a,b in pts)+'};'
        s+=''.join(r'\fill (%.3f,%.3f) circle (1.2pt);'%(X(a),b*sy) for a,b in pts)
    return TK(s+r'\node[below,font=\tiny] at (%.3f,-.25){%s};'%(X(xm)/2,xl))

T('12-01',split=3)
R(r'Frequency density $=$ frequency $\div$ class width. \; Mean $=A+\dfrac{\sum fd}{\sum f}$ with $d=x-A$. \; Median $=L+\left(\dfrac{\frac N2-F}{f_m}\right)c$. \; Mode $=L+\left(\dfrac{\Delta_1}{\Delta_1+\Delta_2}\right)c$. $L$ is the lower \textbf{boundary}; $c$ is the width.')
F(r'Estimate the median.'+tab('Marks',['1--10','11--20','21--30','31--40'],'$f$',[6,10,15,9]), [
 (r'N=40,\quad \tfrac N2=\blk', r'Position of the median'),
 (r'6,\ 16,\ 31', r'Running totals: it is in 21--30.'),
 (r'L=\blk,\ F=\blk,\ f_m=15,\ c=10', r'Lower boundary; total before the class'),
 (r'20.5+\left(\tfrac{20-16}{15}\right)\times 10\approx\blk', r'To 1 decimal place')], ['20','20.5','16','23.2'])
P(r'Find the frequency densities of the classes 0--10 (frequency 20), 10--15 (frequency 25) and 15--30 (frequency 45).', r'2, 5 and 3', [20/10,25/5,45/15]==[2,5,3])
P(r'In a histogram the bar for the class 20--35 has height 2.4. Find its frequency.', r'36', Q(24,10)*15==36)
P(r'Find the total frequency.'+fig(hist([(0,5,4),(5,15,3),(15,25,1)],[0,5,15,25],4,'Time (minutes)')), r'60', 5*4+10*3+10*1==60)
P(r'Write the class boundaries, the width and the mid-value of the class 35--39.', r'34.5 and 39.5; 5; 37', (39.5-34.5,(35+39)/2)==(5,37))
P(r'Find the mean of 20, 25, 30 and 35 with frequencies 4, 6, 7 and 3. Use $A=25$.', r'27.25', mean([20,25,30,35],[4,6,7,3])==Q(109,4))
P(r'Classes with mid-values 4, 9 and 14 have frequencies 5, $k$ and 3. The mean is 8. Find $k$.', r'$k=2$', solve(20+9*x+42-8*(8+x))==[2])
P(r'Find the median when $L=39.5$, $N=60$, $F=22$, $f_m=20$ and $c=10$.', r'43.5', 39.5+(30-22)/20*10==43.5)
P(r'(JAMB style) The class 30--39 has the highest frequency, 15. The classes before and after it have frequencies 9 and 11. Find the mode.\wbopts{33.5}{34.5}{35.5}{36.0}', r'C (35.5)', mode(19.5,10,[9,15,11])==35.5)
ag=[5,9,16,7,3]
P(r'Find the mean age. Use $A=32$.'+tab('Age',['20--24','25--29','30--34','35--39','40--44'],'$f$',ag), r'31.25', mean([22,27,32,37,42],ag)==Q(125,4))
mk=[6,10,18,11,5]
P(r'(WAEC style) Calculate (a)~the median and (b)~the mode, to 1 decimal place.'+tab('Marks',['10--19','20--29','30--39','40--49','50--59'],'$f$',mk), r'(a) 34.5 (b) 34.8', at(9.5,10,mk,25)==34.5 and round(mode(9.5,10,mk),1)==34.8)
M(r'The median is in the class 20--29, with $N=30$, $F=9$ and $f_m=12$. Sade wrote: median $=20+\frac{15-9}{12}\times 10=25$. What went wrong? Write the correct median.', r'$L$ is the lower boundary, 19.5, not 20. The median is 24.5.', 19.5+6/12*10==24.5)
W(r'Waiting times at a clinic: 0--10 minutes, 12 people; 10--20 minutes, 24 people; 20--40 minutes, 30 people. A nurse draws a histogram. How high is each bar?', r'1.2, 2.4 and 1.5 (frequency density)', [12/10,24/10,30/20]==[1.2,2.4,1.5])
W(r'A farmer groups 20 yams. The mid-values are 2, 4, 6 and 8 kg. The frequencies are 3, 8, 6 and 3. Estimate the mean mass.', r'4.9 kg', mean([2,4,6,8],[3,8,6,3])==Q(49,10))
X(r'The class 40--60 has frequency 30. Find its frequency density.', r'1.5', 30/20==1.5)
X(r'Find the mode: $L=9.5$, $\Delta_1=3$, $\Delta_2=2$, $c=5$.', r'12.5', 9.5+3/5*5==12.5)
X(r'Find the mid-value of the class 45--49.', r'47', (45+49)/2==47)

T('12-02',split=3)
R(r'Mean deviation $=\dfrac{\sum|x-\bar x|}{n}$. \; Variance $=\dfrac{\sum(x-\bar x)^2}{n}$, or $\dfrac{\sum x^2}{n}-\bar x^{\,2}$. \; Standard deviation $=\sqrt{\text{variance}}$. In a table, multiply by $f$ and divide by $\sum f$.')
F(r'Find the variance and standard deviation of 2, 6, 7, 9.', [
 (r'\bar x=\tfrac{24}{4}=\blk', r'First find the mean.'),
 (r'16+0+\blk+9=\blk', r'Squares of the distances: $-4,\ 0,\ 1,\ 3$'),
 (r'\text{Variance}=\blk', r'Divide by 4, the number of values.'),
 (r'\sqrt{6.5}\approx 2.55', r'Standard deviation')], ['6','1','26','6.5'])
P(r'Find the range of 15, 8, 21, 11.', r'13', 21-8==13)
P(r'Find the mean deviation of 4, 6, 9, 13.', r'3', md([4,6,9,13])==3)
P(r'Find the variance of 2, 4, 6, 8, 10.', r'8', var([2,4,6,8,10])==8)
P(r'Find the standard deviation of 5, 5, 11, 11.', r'3', var([5,5,11,11])==9)
P(r'Find the standard deviation of 3, 6, 9, 10, 12 to 2 decimal places.', r'3.16', round(sqrt(var([3,6,9,10,12])),2)==3.16)
P(r'(JAMB style) Find the variance of 1, 4, 7.\wbopts{3}{6}{9}{18}', r'B (6)', var([1,4,7])==6)
P(r'For a set of 8 numbers, $\sum x=40$ and $\sum x^2=272$. Find the variance.', r'9', 272/8-(40/8)**2==9)
P(r'Find the mean and the variance.'+tab('$x$',[1,2,3,4],'$f$',[2,3,4,1]), r'2.4; 0.84', mean([1,2,3,4],[2,3,4,1])==Q(12,5) and var([1,2,3,4],[2,3,4,1])==Q(21,25))
P(r'The standard deviation of a set of numbers is 5. Every number is multiplied by 3 and then 4 is subtracted. Find the new standard deviation and the new variance.', r'15; 225', 5*3==15 and 15**2==225)
P(r'(WAEC style) Use mid-values to calculate the mean and the standard deviation.'+tab('Class',['1--5','6--10','11--15','16--20'],'$f$',[2,4,3,1]), r'9.5; 4.5', mean([3,8,13,18],[2,4,3,1])==Q(19,2) and var([3,8,13,18],[2,4,3,1])==Q(9,2)**2)
M(r'The mean of 1, 5, 6 is 4. Tunde wrote: mean deviation $=\frac{-3+1+2}{3}=0$. What went wrong? Write the correct mean deviation.', r'Distances are never negative. $\frac{3+1+2}{3}=2$', md([1,5,6])==2)
A1,B1=[2,4,5,6,8],[1,1,5,9,9]
W(r'Five buses of each company came late. Company $A$: 2, 4, 5, 6, 8 minutes. Company $B$: 1, 1, 5, 9, 9 minutes. Find each standard deviation to 1 decimal place. Which company is more regular?', r'$A$: 2.0, $B$: 3.6; company $A$', mean(A1,[1]*5)==mean(B1,[1]*5) and var(A1)==4 and round(sqrt(var(B1)),1)==3.6)
W(r'The temperatures in Jos at noon on five days were $22^\circ$C, $24^\circ$C, $25^\circ$C, $27^\circ$C and $27^\circ$C. Find the mean, and the standard deviation to 1 decimal place.', r'$25^\circ$C; $1.9^\circ$C', mean([22,24,25,27,27],[1]*5)==25 and round(sqrt(var([22,24,25,27,27])),1)==1.9)
X(r'Find the standard deviation of 7, 7, 7.', r'0', var([7,7,7])==0)
X(r'Find the variance of 4 and 8.', r'4', var([4,8])==4)
X(r'The variance is 16. Every number is doubled. Find the new standard deviation.', r'8', 2*sqrt(16)==8)

T('12-03',split=3)
R(r'Cumulative frequency is a running total. Plot it at the \textbf{upper class boundary}. Positions: $\frac N4$ for $Q_1$, $\frac N2$ for the median, $\frac{3N}4$ for $Q_3$, $\frac P{100}N$ for the $P$th percentile. Estimate $=L+\left(\dfrac{\text{position}-F}{f}\right)c$. Interquartile range $=Q_3-Q_1$.')
F(r'Calculate $Q_1$ to 1 decimal place.'+tab('Marks',['1--10','11--20','21--30','31--40'],'$f$',[6,14,12,8]), [
 (r'\tfrac N4=\tfrac{40}{4}=\blk', r'Position of $Q_1$'),
 (r'L=10.5,\ F=\blk,\ f=14,\ c=10', r'The 10th value is in 11--20.'),
 (r'10.5+\left(\tfrac{10-6}{14}\right)\times 10\approx\blk', r'')], ['10','6','13.4'])
P(r'The frequencies of four classes are 7, 9, 12 and 2. Write the cumulative frequencies.', r'7, 16, 28, 30', cum([7,9,12,2])==[7,16,28,30])
P(r'The cumulative frequencies of four classes are 5, 12, 26 and 40. Write the frequencies.', r'5, 7, 14, 14', cum([5,7,14,14])==[5,12,26,40])
og=[(0,0),(10,6),(20,20),(30,40),(40,60),(50,74),(60,80)]
P(r'Use the ogive to estimate $Q_1$, the median and $Q_3$.'+fig(ogive(60,80,10,20,'Time (minutes)',og,sx=.075,sy=.032)), r'20, 30 and 40 minutes', dict((b,a) for a,b in og)[20]==20 and dict((b,a) for a,b in og)[40]==30 and dict((b,a) for a,b in og)[60]==40)
P(r'In Problem 3, how many values are more than 50 minutes?', r'6', 80-74==6)
P(r'There are 120 values. At what positions are $Q_1$, the median and $Q_3$?', r'30, 60 and 90', (120/4,120/2,360/4)==(30,60,90))
P(r'(JAMB style) $Q_1=34$ and $Q_3=58$. Find the semi-interquartile range.\wbopts{12}{24}{46}{92}', r'A (12)', (58-34)/2==12)
g=[6,12,20,16,6]
P(r'Write the cumulative frequencies. Draw the ogive.'+tab('Marks',['0--9','10--19','20--29','30--39','40--49'],'$f$',g)+fig(ogive(49.5,60,10,20,'Marks',sx=.085,sy=.04,xs=-.5)), r'6, 18, 38, 54, 60; plot at 9.5, 19.5, 29.5, 39.5, 49.5, and start at $(-0.5, 0)$', cum(g)==[6,18,38,54,60])
P(r'For the marks in Problem 7, calculate the median, and then $Q_1$ and $Q_3$ to 1 decimal place.', r'25.5; 17.0 and 33.9', at(-.5,10,g,30)==25.5 and at(-.5,10,g,15)==17 and round(at(-.5,10,g,45),1)==33.9)
P(r'For the marks in Problem 7, the best 6 students get a prize. Estimate the lowest prize mark.', r'39.5', at(-.5,10,g,54)==39.5)
gt=[10,25,35,20,10]
P(r'(WAEC style) The table shows the masses of 100 goats. Calculate, to 1 decimal place, (a)~the median, (b)~the 90th percentile.'+tab('kg',['10--14','15--19','20--24','25--29','30--34'],'$f$',gt), r'(a) 21.6 kg (b) 29.5 kg', round(at(9.5,5,gt,50),1)==21.6 and at(9.5,5,gt,90)==29.5)
M(r'Ngozi draws an ogive. For the class 11--20, Ngozi plots the total at 15.5, the middle of the class. What went wrong? Where must it go?', r'A running total counts up to the end of the class. Plot it at the upper boundary, 20.5.', (20+21)/2==20.5)
W(r'200 students take an entrance test. The best 15\% get a scholarship. How many is this? At what position, counting from the lowest mark, do the scholarships start to count?', r'30 students; after the 170th value (the 85th percentile)', 200*15/100==30 and 200-30==170)
W(r'A company tests 80 phone batteries. 24 last less than 10 hours. 68 last less than 14 hours. How many last from 10 to 14 hours? What percentage is this?', r'44; 55\%', 68-24==44 and 44*100/80==55)
X(r'There are 150 values. At what position is the 40th percentile?', r'60', .4*150==60)
X(r'$Q_1=23$ and $Q_3=41$. Find the interquartile range.', r'18', 41-23==18)
X(r'Three classes have cumulative frequencies 9, 20, 32. Find the 3rd frequency.', r'12', 32-20==12)

T('12-04',split=3)
R(r'Does the order matter? \textbf{Yes:} $^nP_r=\dfrac{n!}{(n-r)!}$. \; \textbf{No:} $^nC_r=\dfrac{n!}{r!\,(n-r)!}$. \; \textbf{And}: multiply. \textbf{Or}: add. For letters that are the same, divide by the factorial of how many there are. At least one $=$ all $-$ none.')
F(r'A group of 2 teachers and 3 students is chosen from 5 teachers and 6 students. In how many ways can this be done?', [
 (r'{}^5C_2=\tfrac{5\times 4}{2\times 1}=\blk', r'Choose the teachers.'),
 (r'{}^6C_3=\tfrac{6\times 5\times 4}{3\times 2\times 1}=\blk', r'Choose the students.'),
 (r'10\times 20=\blk\text{ ways}', r'Teachers \textbf{and} students: multiply.')], ['10','20','200'])
P(r'Find $\dfrac{7!}{5!}$.', r'42', f_(7)/f_(5)==42)
P(r'Find ${}^7P_3$ and ${}^7C_3$.', r'210 and 35', (perm(7,3),comb(7,3))==(210,35))
P(r'Efe has 6 shirts and 3 pairs of trousers. In how many ways can Efe choose one of each?', r'18', 6*3==18)
P(r'In how many ways can the letters of the word ABUJA be arranged?', r'60', len(set(itertools.permutations('ABUJA')))==60)
P(r'A club of 12 members chooses a president and a secretary. In how many ways can this be done?', r'132', perm(12,2)==132)
P(r'(JAMB style) In how many ways can 7 books be chosen from 9 different books?\wbopts{36}{63}{72}{81}', r'A (36)', comb(9,7)==36)
nm=list(itertools.permutations([1,2,4,6,7,9],3))
P(r'How many 3-digit numbers can be made from 1, 2, 4, 6, 7, 9 if no digit is repeated?', r'120', len(nm)==120)
P(r'How many of the numbers in Problem 7 are odd?', r'60', sum(q[2]%2 for q in nm)==60)
P(r'${}^nC_2=36$. Find $n$.', r'$n=9$', comb(9,2)==36)
P(r'(WAEC style) A committee of 5 is chosen from 6 men and 4 women. In how many ways can it have (a)~exactly 2 women, (b)~at least one woman?', r'(a) 120 (b) 246', comb(4,2)*comb(6,3)==120 and comb(10,5)-comb(6,5)==246)
M(r'Two students are chosen from 6 to clean the board. Ife wrote: $6\times 5=30$ ways. What went wrong? Write the correct number.', r'The order does not matter. Each pair was counted twice: $30\div 2=15$ ways', comb(6,2)==15)
W(r'There are 8 teams in a football league. Each team plays every other team once. How many matches are there?', r'28', comb(8,2)==28)
W(r'A code has 2 different letters from $A$, $B$, $C$, $D$, $E$. Then it has 2 different digits from 0 to 9. How many codes are there?', r'1,800', perm(5,2)*perm(10,2)==1800)
X(r'Find $\dfrac{9!}{8!}$.', r'9', f_(9)/f_(8)==9)
X(r'In how many ways can 2 people be chosen from 7?', r'21', comb(7,2)==21)
X(r'In how many ways can the letters of NOON be arranged?', r'6', len(set(itertools.permutations('NOON')))==6)

T('12-05',split=3)
R(r'$P(\text{not }A)=1-P(A)$. \; $P(A\text{ or }B)=P(A)+P(B)-P(A\text{ and }B)$. \; Independent events: $P(A\text{ and }B)=P(A)\times P(B)$. \; $P(\text{at least one})=1-P(\text{none})$. Without replacement, the second probability changes.')
F(r'A bag holds 6 white and 4 black balls. Two are taken without replacement. Find the probability that both are white.', [
 (r'P(\text{1st white})=\tfrac{6}{10}', r'6 white among 10'),
 (r'\text{White balls left}=\blk,\quad\text{balls left}=\blk', r'One white ball is gone.'),
 (r'\tfrac{6}{10}\times\tfrac{5}{9}=\blk', r'Multiply. Give the lowest terms.')], ['5','9',r'$\frac13$'])
P(r'A bag holds 5 red, 7 blue and 8 green balls. One is taken at random. Find the probability that it is (a)~blue, (b)~not blue.', r'(a) $\frac{7}{20}$ (b) $\frac{13}{20}$', Q(7,20)+Q(13,20)==1 and 5+7+8==20)
P(r'A letter is chosen at random from the word IBADAN. Find the probability that it is A.', r'$\frac13$', Q('IBADAN'.count('A'),6)==Q(1,3))
P(r'$A$ and $B$ are mutually exclusive. $P(A)=0.25$ and $P(B)=0.4$. Find $P(A\text{ or }B)$.', r'0.65', near(.25+.4,.65))
P(r'$P(A)=0.7$, $P(B)=0.4$ and $P(A\text{ or }B)=0.9$. Find $P(A\text{ and }B)$.', r'0.2', near(.7+.4-.9,.2))
P(r'Tags are numbered 1 to 24. One is picked at random. Find the probability that the number is a multiple of 4 or of 6.', r'$\frac13$', Q(sum(i%4==0 or i%6==0 for i in range(1,25)),24)==Q(1,3))
P(r'(JAMB style) $A$ and $B$ are independent. $P(A)=\frac25$ and $P(B)=\frac34$. Find $P(A\text{ and }B)$.\wbopts{$\frac{3}{20}$}{$\frac{3}{10}$}{$\frac{7}{20}$}{$\frac{23}{20}$}', r'B ($\frac{3}{10}$)', Q(2,5)*Q(3,4)==Q(3,10))
P(r'A bag holds 3 red and 5 blue balls. A ball is taken, put back, and another is taken. Find the probability that both are red.', r'$\frac{9}{64}$', Q(3,8)**2==Q(9,64))
P(r'Repeat Problem 7, but the first ball is not put back.', r'$\frac{3}{28}$', Q(3,8)*Q(2,7)==Q(3,28))
P(r'A box holds 12 eggs. 3 of them are bad. Two are taken without replacement. Find the probability that at least one is bad.', r'$\frac{5}{11}$', 1-Q(9,12)*Q(8,11)==Q(5,11))
P(r'(WAEC style) The probabilities that Ada, Bola and Chidi solve a problem are $\frac34$, $\frac13$ and $\frac12$. They work independently. Find the probability that (a)~all three solve it, (b)~none solves it, (c)~at least one solves it.', r'(a) $\frac18$ (b) $\frac{1}{12}$ (c) $\frac{11}{12}$', Q(3,4)*Q(1,3)*Q(1,2)==Q(1,8) and Q(1,4)*Q(2,3)*Q(1,2)==Q(1,12))
M(r'A bag holds 4 red and 2 blue balls. Two are taken without replacement. Musa wrote: $P(\text{both red})=\frac46\times\frac46=\frac49$. What went wrong? Write the correct answer.', r'After one red ball is taken, 3 red are left among 5. $\frac46\times\frac35=\frac25$', Q(4,6)*Q(3,5)==Q(2,5))
W(r'The probability that a maize seed grows is 0.8. A farmer puts 2 seeds in each hole. Find the probability that at least one grows.', r'0.96', near(1-.2**2,.96))
W(r'A hospital has two generators. The probability that each one starts is 0.9 and 0.95. They are independent. Find the probability that neither starts.', r'0.005', near(.1*.05,.005))
X(r'The probability of rain is 0.28. Find the probability of no rain.', r'0.72', near(1-.28,.72))
X(r'Independent events: $P(A)=0.5$, $P(B)=0.6$. Find $P(A\text{ and }B)$.', r'0.3', near(.5*.6,.3))
X(r'A bag has 2 red and 3 blue balls. One is taken. Find $P(\text{red})$.', r'$\frac25$', Q(2,5)==1-Q(3,5))

def circ(n,ok=lambda p:True):
    """count seatings round a table: fix person 0"""
    return sum(ok((0,)+p) for p in itertools.permutations(range(1,n)))
def tog(k):
    """people 0..k-1 sit in one unbroken block"""
    def ok(p):
        n=len(p); s=[p[i]<k for i in range(n)]
        return sum(s[i] and not s[i-1] for i in range(n))==1
    return ok
T('12-06',split=3)
R(r'$n$ different objects round a circle: $(n-1)!$ ways. If the circle can be turned over (necklace, key ring): $\dfrac{(n-1)!}{2}$ ways, for 3 or more objects. \; \textbf{Together:} count them as one unit, then arrange the unit. \; \textbf{Apart:} all $-$ together.')
F(r'6 people sit round a table. Three friends must sit together. In how many ways can they sit?', [
 (r'\text{Units}=1+3=\blk', r'The friends are one unit. There are 3 others.'),
 (r'(4-1)!=\blk', r'Put the units round the circle.'),
 (r'3!=\blk', r'The friends can change places.'),
 (r'6\times 6=\blk\text{ ways}', r'Multiply.')], ['4','6','6','36'])
P(r'5 children hold hands in a circle. In how many ways can they stand?', r'24', circ(5)==24)
P(r'In how many ways can 10 people sit round a table?', r'362,880', f_(9)==362880)
P(r'In how many ways can 4 people sit at a round table if the seats are numbered?', r'24', f_(4)==24)
P(r'In how many ways can 3 different keys go on a ring?', r'1', f_(2)/2==1)
P(r'In how many ways can 8 different beads be put on a necklace?', r'2,520', f_(7)/2==2520)
P(r'(JAMB style) A number of people can sit round a table in 24 ways. How many people are there?\wbopts{4}{5}{6}{24}', r'B (5)', f_(5-1)==24)
P(r'4 people sit round a table. $A$ and $B$ sit together. In how many ways can they sit?', r'4', circ(4,tog(2))==4)
P(r'In Problem 7, $A$ and $B$ now sit apart. In how many ways can they sit?', r'2', circ(4)-circ(4,tog(2))==2)
def cpl(p):
    n=len(p); q={v:i for i,v in enumerate(p)}
    return all((q[2*i]-q[2*i+1])%n in (1,n-1) for i in range(n//2))
P(r'Four married couples sit round a table. Each couple sits together. In how many ways can they sit?', r'96', circ(8,cpl)==96)
P(r'(WAEC style) 9 students sit round a table. Four of them are prefects. Find the number of ways if (a)~the four prefects sit together, (b)~the four prefects do not all sit together.', r'(a) 2,880 (b) 37,440', circ(9,tog(4))==2880 and f_(8)-2880==37440)
M(r'6 people sit round a table. Gbenga wrote: $6!=720$ ways. What went wrong? Write the correct number.', r'Each circle was counted 6 times, once for every turn. $(6-1)!=120$ ways', circ(6)==120)
W(r'6 boys and 6 girls sit round a fire. Boys and girls alternate. In how many ways can they sit?', r'86,400', f_(5)*f_(6)==86400)
W(r'7 chiefs come to a palace. 4 of them are chosen to sit round a small table for 4. In how many ways can they be chosen and seated?', r'210', comb(7,4)*f_(3)==210)
X(r'In how many ways can 3 people sit round a table?', r'2', circ(3)==2)
X(r'In how many ways can 4 different beads be put on a necklace?', r'3', f_(3)/2==3)
X(r'In how many ways can 2 men and 2 women sit round a table, alternating?', r'2', f_(1)*f_(2)==2)
