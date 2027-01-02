from api import *
from collections import Counter
from itertools import accumulate, permutations
def rd(v,shown,d): return near(v,shown,.5*10**-d)
med,mean=statistics.median,lambda L: Q(sum(L),len(L))
def quart(L):
    L=sorted(L); h=len(L)//2; return med(L[:h]),med(L),med(L[-h:])
def five(L): return (min(L),)+tuple(quart(L))+(max(L),)
def pvar(L): return sum((v-mean(L))**2 for v in L)/len(L)
def svar(L): return sum((v-mean(L))**2 for v in L)/(len(L)-1)
def cls(L,edges,w): return [sum(e<=v<e+w for v in L) for e in edges]
FR=lambda a,b: r'\vcenter{\vskip3pt\hbox{$\dfrac{%s}{%s}$}\vskip3pt}'%(a,b)
FIG=lambda s: r'\par\vspace{4pt}{\centering '+s+r'\par}'
def tab(rows,st=1.3):
    n=len(rows[0]); return r'{\small\renewcommand{\arraystretch}{%s}\begin{tabular}{|%s}\hline '%(st,'c|'*n)+r'\\\hline '.join('&'.join(str(c) for c in r) for r in rows)+r'\\\hline\end{tabular}}'
def stem(rows,w=''): return r'{\small\renewcommand{\arraystretch}{1.25}\begin{tabular}{r|l}\textbf{Stem}&\textbf{Leaf}'+w+r'\\\hline '+r'\\'.join(f'{a}&'+r'\;\;'.join(str(v) for v in b) for a,b in rows)+r'\end{tabular}}'
def hist(labels,ymax,step,xl,bars=(),u=1.15,v=.4):
    n=len(labels); s=r'\begin{tikzpicture}[x=%scm,y=%scm,font=\scriptsize]'%(u,v)
    for k in range(0,ymax+1,step): s+=r'\draw[black!30,thin](0,%d)--(%d,%d);\node[left] at (0,%d){%d};'%(k,n,k,k,k)
    for i,b in enumerate(bars): s+=r'\draw[black,semithick,fill=black!18](%d,0) rectangle (%d,%d);'%(i,i+1,b)
    s+=r'\draw[semithick](0,%s)--(0,0)--(%s,0);'%(ymax+.4,n+.1)
    for i,l in enumerate(labels): s+=r'\draw(%d,0)--(%d,-.15);\node[below] at (%s,0){%s};'%(i+1,i+1,i+.5,l)
    return s+r'\node at (%s,%s){%s};\node[rotate=90] at (-.75,%s){Frequency};\end{tikzpicture}'%(n/2,-.75/v,xl,ymax/2)
def boxp(f,a,b,st,w=6,lab='',y=.35):
    X=lambda t: (t-a)*w/(b-a); g=lambda t:'%.3f'%X(t); mn,q1,q2,q3,mx=f
    s=r'\begin{tikzpicture}[font=\scriptsize]\draw[thin](%s,-.35)--(%s,-.35);'%(g(a),g(b))
    for t in range(a,b+1,st): s+=r'\draw(%s,-.42)--(%s,-.28);\node[below] at (%s,-.4){%d};'%(g(t),g(t),g(t),t)
    return s+bx(f,g,y)+r'\end{tikzpicture}'
def bx(f,g,y,lab=''):
    mn,q1,q2,q3,mx=f; l,h=y-.27,y+.27
    return r'\draw[semithick](%s,%s)--(%s,%s)(%s,%s)--(%s,%s)(%s,%s)--(%s,%s)(%s,%s)--(%s,%s);\draw[semithick,fill=black!10](%s,%s)rectangle(%s,%s);\draw[very thick](%s,%s)--(%s,%s);'%(g(mn),y,g(q1),y,g(q3),y,g(mx),y,g(mn),y-.13,g(mn),y+.13,g(mx),y-.13,g(mx),y+.13,g(q1),l,g(q3),h,g(q2),l,g(q2),h)+lab
def two(f1,f2,a,b,st,w=9):
    g=lambda t:'%.3f'%((t-a)*w/(b-a)); s=r'\begin{tikzpicture}[font=\scriptsize]\draw[thin](%s,-.35)--(%s,-.35);'%(g(a),g(b))
    for t in range(a,b+1,st): s+=r'\draw(%s,-.42)--(%s,-.28);\node[below] at (%s,-.4){%d};'%(g(t),g(t),g(t),t)
    return s+bx(f1,g,1.15,r'\node[left] at (-.2,1.15){A};')+bx(f2,g,.35,r'\node[left] at (-.2,.35){B};')+r'\end{tikzpicture}'
def bell(labels,l=None,r=None):
    s=r'\begin{tikzpicture}[x=.88cm,y=1.35cm,font=\scriptsize]'
    if l is not None: s+=r'\fill[black!22](%s,0)--plot[domain=%s:%s,samples=60](\x,{exp(-\x*\x/2)})--(%s,0)--cycle;'%(l,l,r,r)
    s+=r'\draw[semithick]plot[domain=-3.5:3.5,samples=90](\x,{exp(-\x*\x/2)});\draw(-3.6,0)--(3.6,0);\draw[densely dotted](0,0)--(0,1);'
    for i,t in enumerate(labels): s+=r'\draw(%d,.04)--(%d,-.04)node[below]{%s};'%(i-3,i-3,t)
    return s+r'\end{tikzpicture}'
def axes(xm,ym,ys,pts=(),u=.62,v=.3):
    s=r'\begin{tikzpicture}[x=%scm,y=%scm,font=\scriptsize]\draw[black!30,thin,xstep=1,ystep=%d](0,0)grid(%d,%d);\draw[semithick,->,>=Stealth](0,0)--(%s,0)node[right]{$x$};\draw[semithick,->,>=Stealth](0,0)--(0,%s)node[above]{$y$};'%(u,v,ys,xm,ym,xm+.6,ym+1.2)
    for i in range(1,xm+1): s+=r'\node[below] at (%d,0){%d};'%(i,i)
    for i in range(ys,ym+1,ys): s+=r'\node[left] at (0,%d){%d};'%(i,i)
    for p in pts: s+=r'\fill(%s,%s)circle(1.7pt);'%p
    return s+r'\end{tikzpicture}'
def cov(p): mx_,my=mean([a for a,_ in p]),mean([b for _,b in p]); return sum((a-mx_)*(b-my) for a,b in p)

T('13-102',split=2)
R(r'Relative frequency $=\frac{\text{frequency}}{\text{total}}$. All the relative frequencies add to 1, or 100\%. Cumulative frequency is the running total.')
F(r'The frequencies of A, B and C are 6, 9 and 15. Find the relative frequencies and the cumulative frequencies.', [
 (r'6+9+15=\blk', r'Find the total first.'),
 (r'\text{A: }6\div\blk=0.20,\quad\text{B: }9\div 30=\blk', r'Frequency divided by total.'),
 (r'\text{C: }15\div 30=\blk', r'Check: the three must add to 1.'),
 (r'6,\quad 6+9=\blk,\quad 15+15=\blk', r'Running total. The last one is the total.')], ['30','30','0.30','0.50','15','30'])
L=[4,6,5,4,7,4,6,5,6,4]; K=Counter(L)
P(r'Finish the frequency table: \newline $4, 6, 5, 4, 7, 4, 6, 5, 6, 4$'+FIG(tab([['Value','Tally','Frequency']]+[[v,r'\rule{1.6cm}{0pt}',''] for v in(4,5,6,7)],1.5)), '4: 4; \\; 5: 2; \\; 6: 3; \\; 7: 1', [K[v] for v in(4,5,6,7)]==[4,2,3,1])
P(r'Use your table from problem 1. What percent of the values are 6?', r'30\%', Q(L.count(6),len(L))==Q(30,100))
P(r'12 of 48 trees are oak trees. Find the relative frequency as a percent.', r'25\%', Q(12,48)==Q(25,100))
P(r'The frequencies are 8, 12, and 20. Find each relative frequency as a percent.', r'20\%, 30\%, 50\%', [Q(100*f,40) for f in(8,12,20)]==[20,30,50] and 8+12+20==40)
P(r'Three relative frequencies are 0.45, 0.2, and 0.25. Find the fourth.', '0.1', near(1-.45-.2-.25,.1))
P(r'A value has relative frequency 0.24 in a list of 75 numbers. Find its frequency.', '18', Q(24,100)*75==18)
P(r'The frequencies are $5, 9, 4, 12$. Find the cumulative frequencies.', '5, 14, 18, 30', list(accumulate([5,9,4,12]))==[5,14,18,30])
P(r'The cumulative frequencies are $3, 11, 16, 25$. Find the frequencies.', '3, 8, 5, 9', list(accumulate([3,8,5,9]))==[3,11,16,25])
P(r'Group in classes. Finish the table: \newline $13, 6, 24, 18, 2, 11, 27, 15, 9, 20$'+FIG(tab([['Class','Frequency'],['0--9',''],['10--19',''],['20--29','']],1.4)), '3, 4, 3', cls([13,6,24,18,2,11,27,15,9,20],(0,10,20),10)==[3,4,3])
P(r'The frequencies are $7, x, 2x, 8$. The total is 45. Find $x$.', '$x=10$', solve(7+x+2*x+8-45)==[10])
M(r'A box has 6 ripe mangoes and 14 green mangoes. A student says the relative frequency of ripe is $\frac{6}{14}$. What went wrong? Write the correct answer as a percent.', r'The bottom number must be the total: $6+14=20$. $\frac{6}{20}=30\%$', Q(6,6+14)==Q(30,100))
W(r'40 people give blood. 18 have type O, 12 have type A, 8 have type B and 2 have type AB. Find each relative frequency as a percent.', r'O 45\%, A 30\%, B 20\%, AB 5\%', [Q(100*f,40) for f in(18,12,8,2)]==[45,30,20,5] and 18+12+8+2==40)
W(r'An inspector tests 250 bike helmets. The relative frequency of a failed test is 0.08. How many helmets failed? How many passed?', '20 failed, 230 passed', 250*Q(8,100)==20 and 250-20==230)
X(r'15 of 60 seats are empty. Find the relative frequency of empty seats.', '0.25', Q(15,60)==Q(1,4))
X(r'The frequencies are $4, 7, 9$. Find the cumulative frequencies.', '4, 11, 20', list(accumulate([4,7,9]))==[4,11,20])
X(r'The relative frequencies are $0.3$, $0.45$ and $x$. Find $x$.', '$x=0.25$', near(1-.3-.45,.25))

T('13-103',split=2)
R(r'$5\,|\,2$ means 52: stem 5, leaf 2. Put the leaves in order. Do not skip a stem. In a histogram, the height of a bar is the number of values in the class.')
D=[21,25,30,34,38,46]
F(r'Find the median and the range. \quad\raisebox{-.45\height}{'+stem([(2,(1,5)),(3,(0,4,8)),(4,(6,))])+'}', [
 (r'2+3+1=\blk', r'Count the leaves: this many values.'),
 (r'21,\;25,\;\mathbf{30},\;\blk,\;38,\;46', r'Write the values. Two are in the middle.'),
 (r'(30+34)\div 2=\blk', r'Median: the mean of the middle two.'),
 (r'46-\blk=\blk', r'Range: highest minus lowest.')], ['6','34','32','21','25'])
assert med(D)==32 and max(D)-min(D)==25 and len(D)==6
P(r'List the values in $6\,|\,0\;3\;3\;9$.', '60, 63, 63, 69', [60+l for l in(0,3,3,9)]==[60,63,63,69])
P(r'What value is $11\,|\,7$? Find the class width of the classes 0--7, 8--15, 16--23.', '117; 8', 11*10+7==117 and 8-0==16-8==8)
L=[42,37,55,31,48,42,39]
P(r'Finish the stem-and-leaf plot: \newline $42, 37, 55, 31, 48, 42, 39$'+FIG(stem([(3,()),(4,()),(5,())],r'\rule{2.5cm}{0pt}')), r'$3\,|\,1\;7\;9$; \; $4\,|\,2\;2\;8$; \; $5\,|\,5$', sorted(L)==[31,37,39,42,42,48,55])
L=[20,26,41,45,29]
P(r'Make a stem-and-leaf plot: \newline $20, 26, 41, 45, 29$'+FIG(stem([(r'\phantom{4}',())]*3,r'\rule{2.5cm}{0pt}')), r'$2\,|\,0\;6\;9$; \; $3\,|\,$ (no leaves); \; $4\,|\,1\;5$', sorted(L)==[20,26,29,41,45])
L=[52,67,71,58,75,63,78,84,72,69,74,66]
P(r'Draw a histogram: \; $52, 67, 71, 58, 75, 63, 78, 84, 72, 69, 74, 66$'+FIG(hist(['50--59','60--69','70--79','80--89'],6,1,'Score')), 'bar heights 2, 4, 5, 1', cls(L,(50,60,70,80),10)==[2,4,5,1])
H=[5,9,12,4]
P(r'Use this histogram. How many values are in the data?'+FIG(hist(['0--9','10--19','20--29','30--39'],12,2,'Value',H,v=.2)), '30', sum(H)==30)
P(r'Use the histogram in problem 6. How many values are less than 20?', '14', sum(H[:2])==14)
P(r'Use the histogram in problem 6. Find the relative frequency of the tallest bar.', r'0.4, or 40\%', Q(max(H),sum(H))==Q(4,10))
L=[52,56,61,64,64,68,70]
P(r'A plot has the rows $5\,|\,2\;6$, \; $6\,|\,1\;4\;4\;8$, \; $7\,|\,0$. Find the median and the range.', 'median 64, range 18', med(L)==64 and max(L)-min(L)==18)
P(r'Find the bar heights for the classes 0--4, 5--9, 10--14: \; $3, 11, 6, 9, 14, 0, 7, 5, 12$', '2, 4, 3', cls([3,11,6,9,14,0,7,5,12],(0,5,10),5)==[2,4,3])
M(r'For the data $35, 32, 38, 32$, a student writes $3\,|\,2\;5\;8$. What went wrong? Write the correct plot.', r'32 is there two times, so it needs two leaves: $3\,|\,2\;2\;5\;8$', sorted(v-30 for v in(35,32,38,32))==[2,2,5,8])
L=[72,68,81,75,90,66,84,78,72,95]
W(r'A nurse counts the heartbeats of 10 people in one minute: \; $72, 68, 81, 75, 90, 66, 84, 78, 72, 95$. Make a stem-and-leaf plot. Find the median.', r'$6\,|\,6\;8$; \; $7\,|\,2\;2\;5\;8$; \; $8\,|\,1\;4$; \; $9\,|\,0\;5$; median 76.5', sorted(L)==[66,68,72,72,75,78,81,84,90,95] and med(L)==76.5)
X(r'What value is $9\,|\,3$ in a stem-and-leaf plot?', '93', 9*10+3==93)
X(r'Find the range of $4\,|\,1\;5\;8$.', '7', 48-41==7)
X(r'Find the class width of the classes 20--24, 25--29, 30--34.', '5', 25-20==5)

T('13-104',split=3)
R(r'Mean: sum $\div$ count. \; Median: order first, then the middle. \; Mode: most often. \; Range: highest $-$ lowest. \; Sum $=$ mean $\times$ count.')
F(r'The mean of 88, 76, 93 and $x$ is 84. Find $x$.', [
 (r'84\times\blk=\blk', r'The sum of all four numbers.'),
 (r'88+76+93=\blk', r'The sum of the three known numbers.'),
 (r'x=\blk-257=\blk', r'Subtract.')], ['4','336','257','336','79'])
assert mean([88,76,93,79])==84
def mode(L): c=Counter(L); t=max(c.values()); return sorted(k for k in c if c[k]==t) if t>1 else []
rg=lambda L:max(L)-min(L)
P(r'Find the mean: \; $7, 11, 4, 10$', '8', mean([7,11,4,10])==8)
P(r'Find the mean: \; $-4, 3, 0, 9, 2$', '2', mean([-4,3,0,9,2])==2)
P(r'Find the median: \; $16, 9, 12, 5, 20$', '12', med([16,9,12,5,20])==12)
P(r'Find the median: \; $23, 8, 15, 30, 11, 14$', '14.5', med([23,8,15,30,11,14])==14.5)
P(r'Find the mode and the range: \; $6, 2, 9, 2, 6, 13$', 'modes 2 and 6; range 11', mode([6,2,9,2,6,13])==[2,6] and rg([6,2,9,2,6,13])==11)
P(r'Find the mode and the range: \; $-5, 8, 1, 4$', 'no mode; range 13', mode([-5,8,1,4])==[] and rg([-5,8,1,4])==13)
L=[9,15,6,9,11]
P(r'Find the mean, median, mode, and range: \newline $9, 15, 6, 9, 11$', 'mean 10, median 9, mode 9, range 9', (mean(L),med(L),mode(L),rg(L))==(10,9,[9],9))
L=[30,28,31,29,92]
P(r'Find the mean and the median: \; $30, 28, 31, 29, 92$. Which is better for a typical value?', 'mean 42, median 30; the median', (mean(L),med(L))==(42,30))
P(r'The mean of $65$, $80$, $71$, and $x$ is $75$. Find $x$.', '$x=84$', mean([65,80,71,84])==75)
P(r'The mean of five numbers is 14. One is removed. The mean of the other four is 12. Find the number removed.', '22', 5*14-4*12==22)
P(r'15 numbers have mean 40. Another 25 numbers have mean 48. Find the mean of all 40.', '45', Q(15*40+25*48,40)==45)
P(r'The mean of three tests is 78. What score on the fourth test makes the mean 80?', '86', 4*80-3*78==86)
M(r'For the mean of $6, 0, 9, 5$, a student writes $\frac{6+9+5}{3}=6\frac23$. What went wrong? Write the correct answer.', r'0 is a number in the list. Count it. $\frac{20}{4}=5$', mean([6,0,9,5])==5)
L=[180,190,200,210,820]
W(r'Five houses on a street sold for \$180,000, \$190,000, \$200,000, \$210,000 and \$820,000. Find the mean and the median. Which is a typical price?', r'mean \$320,000, median \$200,000; the median', (mean(L),med(L))==(320,200))
W(r'Amara runs 6 km a day for 5 days. How many km in all must Amara run on the next 2 days to reach 44 km for the week?', '14 km', 44-5*6==14)
X(r'Find the mean: \; $13, 7, 10, 18$', '12', mean([13,7,10,18])==12)
X(r'Find the median: \; $9, 2, 17, 6$', '7.5', med([9,2,17,6])==7.5)
X(r'The mean of 6 numbers is 15. Find their sum.', '90', 6*15==90)

T('13-105',split=3)
R(r'Order the data. $Q_2$ is the median. $Q_1$ and $Q_3$ are the medians of the lower and upper halves (leave out the middle number of an odd count). $\text{IQR}=Q_3-Q_1$. Fences: $Q_1-1.5(\text{IQR})$ and $Q_3+1.5(\text{IQR})$.')
F(r'Find the quartiles and the IQR: \; $3, 5, 8, 10, 13, 15, 20$', [
 (r'Q_2=\blk', r'7 values: the 4th is the median.'),
 (r'Q_1=\blk', r'Lower half: 3, 5, 8.'),
 (r'Q_3=\blk', r'Upper half: 13, 15, 20.'),
 (r'\text{IQR}=\blk-5=\blk', r'$Q_3-Q_1$')], ['10','5','15','15','10'])
assert quart([3,5,8,10,13,15,20])==(5,10,15)
P(r'Find $Q_1$, $Q_2$, $Q_3$: \; $4, 7, 9, 12, 16, 18, 25$', '7, 12, 18', quart([4,7,9,12,16,18,25])==(7,12,18))
P(r'Find $Q_1$, $Q_2$, $Q_3$ and the IQR: \newline $2, 6, 8, 11, 15, 17, 19, 30$', '7, 13, 18; IQR 11', quart([2,6,8,11,15,17,19,30])==(7,13,18) and 18-7==11)
P(r'Find $Q_1$, $Q_2$, $Q_3$: \; $25, 5, 45, 15, 35$', '10, 25, 40', quart([25,5,45,15,35])==(10,25,40))
def fen(a,b): return a-Q(3,2)*(b-a),b+Q(3,2)*(b-a)
P(r'$Q_1=20$, $Q_3=32$. Find the two fences.', '2 and 50', fen(20,32)==(2,50))
P(r'$Q_1=15$, $Q_3=25$. Is 42 an outlier? Why?', 'Yes. The upper fence is 40.', fen(15,25)[1]==40<42)
L=[10,31,33,34,36,38,39]
P(r'Find any outliers: \; $10, 31, 33, 34, 36, 38, 39$', '10 (the fences are 20.5 and 48.5)', fen(*quart(L)[::2])==(20.5,48.5) and [v for v in L if v<20.5 or v>48.5]==[10])
P(r'Give the five-number summary: \newline $8, 11, 13, 17, 20, 22, 27$', '8, 11, 17, 22, 27', five([8,11,13,17,20,22,27])==(8,11,17,22,27))
P(r'Draw a box-and-whisker plot above the line: \newline $2, 5, 6, 9, 11, 14, 17, 19$'+r'\par\vspace{1.3cm}{\centering\numline[.56]{0}{20}{2}\par}', '2, 5.5, 10, 15.5, 19', five([2,5,6,9,11,14,17,19])==(2,5.5,10,15.5,19))
f=(5,15,20,35,45)
P(r'Use this plot. Find the median, the range, and the IQR.'+FIG(boxp(f,0,50,10)), 'median 20, range 40, IQR 20', f[2]==20 and f[4]-f[0]==40 and f[3]-f[1]==20)
P(r'Use the plot in problem 9. About what percent of the data is greater than 35? Greater than 15?', r'25\%; 75\%', f[3]==35 and f[1]==15 and (25*1,25*3)==(25,75))
M(r'For $3, 8, 1, 6, 9$, a student writes $Q_2=1$. What went wrong? Write the correct $Q_1$, $Q_2$ and $Q_3$.', r'The student did not put the data in order: $1, 3, 6, 8, 9$. $Q_1=2$, $Q_2=6$, $Q_3=8.5$', quart([3,8,1,6,9])==(2,6,8.5))
f1,f2=(4,6,8,10,15),(3,7,8,13,20)
W(r'The plots show how many minutes ambulances from Stations A and B take to arrive. Find the median and the IQR of each one. Which station is steadier?'+FIG(two(f1,f2,0,20,2)), 'A: median 8, IQR 4. B: median 8, IQR 6. Station A is steadier.', (f1[2],f1[3]-f1[1],f2[2],f2[3]-f2[1])==(8,4,8,6))
X(r'$Q_1=18$ and $Q_3=31$. Find the IQR.', '13', 31-18==13)
X(r'Find $Q_1$, $Q_2$ and $Q_3$: \; $1, 4, 7, 9, 12$', '2.5, 7, 10.5', quart([1,4,7,9,12])==(2.5,7,10.5))
X(r'$Q_1=10$ and $Q_3=16$. Find the upper fence.', '25', fen(10,16)[1]==25)

T('13-106',split=2)
R(r'(1) Mean. (2) Deviations. (3) Square them. (4) Add. (5) Divide: by $n$ for a population, by $n-1$ for a sample. (6) Square root. Steps 1 to 5 give the variance.')
F(r'Find the population variance and standard deviation: \; $2, 5, 8, 9$', [
 (r'\bar x=24\div 4=\blk', r'The mean first.'),
 (r'-4,\;-1,\;2,\;\blk', r'Subtract the mean from each value.'),
 (r'16+1+4+\blk=30', r'Square each one. Add.'),
 (r'\sigma^2=30\div\blk=\blk', r'Population: divide by $n$.'),
 (r'\sigma\approx\blk', r'Square root. Round to 2 decimals.')], ['6','3','9','4','7.5','2.74'])
assert pvar([2,5,8,9])==7.5 and rd(sqrt(7.5),2.74,2)
bt=lambda L: FIG(tab([['$x$',r'$x-\bar x$',r'$(x-\bar x)^2$']]+[[v,r'\rule{1.1cm}{0pt}',''] for v in L]+[['','Sum','']],1.3))
P(r'Find the population variance and $\sigma$: \newline $5, 7, 12$'+bt((5,7,12)), r'$\sigma^2=\frac{26}{3}\approx 8.67$, $\sigma\approx 2.94$', pvar([5,7,12])==Q(26,3) and rd(sqrt(26/3),2.94,2))
P(r'Find the population variance and $\sigma$: \newline $1, 4, 6, 9$'+bt((1,4,6,9)), r'$\sigma^2=8.5$, $\sigma\approx 2.92$', pvar([1,4,6,9])==8.5 and rd(sqrt(8.5),2.92,2))
P(r'Find the population variance and $\sigma$: \newline $6, 7, 10, 11, 16$', r'$\sigma^2=12.4$, $\sigma\approx 3.52$', pvar([6,7,10,11,16])==Q(124,10) and rd(sqrt(12.4),3.52,2))
P(r'Find the sample variance and $s$: \; $5, 7, 12$', r'$s^2=13$, $s\approx 3.61$', svar([5,7,12])==13 and rd(sqrt(13),3.61,2))
P(r'Find the sample variance and $s$: \; $2, 3, 7, 8$', r'$s^2=\frac{26}{3}\approx 8.67$, $s\approx 2.94$', svar([2,3,7,8])==Q(26,3) and rd(sqrt(26/3),2.94,2))
P(r'Find the sample variance and $s$: \; $1, 6, 7, 7, 9$', '$s^2=9$, $s=3$', svar([1,6,7,7,9])==9)
P(r'The variance of some lengths is 81 cm$^2$. Find $\sigma$.', '9 cm', sqrt(81)==9)
P(r'Find $\sigma$: \; $4, 4, 4, 4, 4$', '0', pvar([4]*5)==0)
sh=lambda L,k,c:[k*v+c for v in L]; L0=[42,58]
P(r'A set has mean 50 and $\sigma=8$. Add 12 to every value. Find the new mean and $\sigma$.', r'mean 62, $\sigma=8$', mean(L0)==50 and pvar(L0)==64 and mean(sh(L0,1,12))==62 and pvar(sh(L0,1,12))==64)
P(r'A set has mean 50 and $\sigma=8$. Multiply every value by 2. Find the new mean, $\sigma$, and variance.', r'mean 100, $\sigma=16$, variance 256', mean(sh(L0,2,0))==100 and pvar(sh(L0,2,0))==256==16**2)
M(r'For the population $1, 5, 6$, a student adds the deviations: $-3+1+2=0$. So the student writes $\sigma=0$. What went wrong? Write the correct answer.', r'Square each deviation before you add: $9+1+4=14$. $\sigma^2=\frac{14}{3}\approx 4.67$, $\sigma\approx 2.16$', pvar([1,5,6])==Q(14,3) and rd(sqrt(14/3),2.16,2))
A,B=[60,62,64],[50,62,74]
W(r'Two swimmers each swim three laps. Times in seconds: swimmer A $60, 62, 64$; swimmer B $50, 62, 74$. Find the mean and the population $\sigma$ of each one. Who is more consistent?', r'Both means are 62 s. A: $\sigma\approx 1.63$ s. B: $\sigma\approx 9.80$ s. Swimmer A is more consistent.', mean(A)==mean(B)==62 and rd(sqrt(pvar(A)),1.63,2) and rd(sqrt(pvar(B)),9.80,2))
X(r'The variance is 64. Find $\sigma$.', '8', sqrt(64)==8)
X(r'Find the population $\sigma$: \; $3, 3, 9, 9$', '3', pvar([3,3,9,9])==9)
X(r'Two values are a sample: 4 and 10. Find the sample variance.', '18', svar([4,10])==18)

T('13-107',split=3)
R(r'$z=\frac{x-\bar x}{\sigma}$ and $x=\bar x+z\sigma$. In a normal distribution, about 68\% of the data is within $1\sigma$ of the mean, 95\% within $2\sigma$, and 99.7\% within $3\sigma$.')
F(r'$x=57$, $\bar x=45$, $\sigma=8$. Find $z$.', [
 ('z='+FR(r'57-\blk',r'\blk'), r'Value minus mean, over $\sigma$.'),
 ('z='+FR(r'\blk',r'8')+r'=\blk', r'57 is this many standard deviations above the mean.')], ['45','8','12','1.5'])
assert Q(57-45,8)==1.5
Z=lambda v,m,s: Q(v-m,1)/Q(s)
P(r'$x=74$, $\bar x=62$, $\sigma=4$. Find $z$.', '3', Z(74,62,4)==3)
P(r'$x=31$, $\bar x=40$, $\sigma=6$. Find $z$.', '$-1.5$', Z(31,40,6)==-1.5)
P(r'$z=2.5$, $\bar x=80$, $\sigma=6$. Find $x$.', '95', 80+2.5*6==95)
P(r'$z=-1$, $\bar x=15$, $\sigma=2.5$. Find $x$.', '12.5', 15-2.5==12.5)
P(r'Biology: score 81, $\bar x=75$, $\sigma=4$. Chemistry: score 88, $\bar x=80$, $\sigma=10$. Which score is better compared to the class?', r'Biology ($z=1.5$; Chemistry has $z=0.8$)', Z(81,75,4)==1.5 and Z(88,80,10)==Q(8,10))
P(r'Bags of rice are normal with $\bar x=50$ kg and $\sigma=2$ kg. Write the 7 numbers under the marks. The mean goes in the middle.'+FIG(bell(['']*7)+r'\vspace{12pt}'), '44, 46, 48, 50, 52, 54, 56', [50+2*k for k in range(-3,4)]==[44,46,48,50,52,54,56])
W_=lambda k:{1:68,2:95,3:Q(997,10)}[k]
def below(k): return 50+(1 if k>0 else -1)*Q(W_(abs(k)))/2 if k else 50
P(r'Use the bags in problem 6. About what percent are between 46 kg and 54 kg?', r'95\%', Z(46,50,2)==-2 and Z(54,50,2)==2 and below(2)-below(-2)==95)
P(r'Use the bags in problem 6. About 99.7\% of the bags are between what two weights?', '44 kg and 56 kg', (50-3*2,50+3*2)==(44,56))
P(r'Use the bags in problem 6. About what percent are heavier than 52 kg?', r'16\%', Z(52,50,2)==1 and 100-below(1)==16)
P(r'Use the bags in problem 6. About what percent are between 46 kg and 52 kg?', r'81.5\%', below(1)-below(-2)==81.5)
M(r'Scores are normal with $\bar x=70$ and $\sigma=5$. A student says 32\% of the scores are above 75, because $100\%-68\%=32\%$. What went wrong? Write the correct answer.', r'32\% is on both sides, below 65 and above 75. One side is half: 16\%', Z(75,70,5)==1 and Q(100-68,2)==16)
W(r'Weights of newborn babies are normal with $\bar x=3.4$ kg and $\sigma=0.5$ kg. A baby weighs 2.4 kg. Find $z$. About what percent of babies are lighter?', r'$z=-2$; 2.5\%', near((2.4-3.4)/.5,-2) and below(-2)==2.5)
W(r'The life of a lamp battery is normal with $\bar x=400$ hours and $\sigma=30$ hours. About what percent of the batteries last longer than 340 hours?', r'97.5\%', Z(340,400,30)==-2 and 100-below(-2)==97.5)
X(r'$x=36$, $\bar x=30$, $\sigma=4$. Find $z$.', '1.5', Z(36,30,4)==1.5)
X(r'$z=-2$, $\bar x=50$, $\sigma=7$. Find $x$.', '36', 50-2*7==36)
X(r'About what percent of normal data is within $1\sigma$ of the mean?', r'68\%', rd(100*math.erf(1/sqrt(2)),68,0))

T('13-108',split=3)
R(r'Multiply the number of choices. Order matters: ${}_nP_r=\frac{n!}{(n-r)!}$. Order does not matter: $\binom nr=\frac{n!}{r!\,(n-r)!}$. Repeated letters: divide by the factorial of each repeat.')
F(r'How many teams of 3 can be chosen from 9 people?', [
 (r'\binom{9}{r},\quad r=\blk', r'A team has no order: use a combination.'),
 (FR(r'9\times 8\times\blk',r'3\times 2\times 1'), r'3 factors on top, $3!$ below.'),
 (FR(r'\blk',r'6')+r'=\blk', r'Divide.')], ['3','7','504','84'])
assert comb(9,3)==84==504//6
P(r'4 roads go from Ada to Bell. 7 roads go from Bell to Clay. How many ways from Ada to Clay?', '28', 4*7==28)
P(r'A license plate is 3 letters, then 2 digits. Repeats are allowed. How many plates?', '1,757,600', 26**3*10**2==1757600)
P(r'A code is 3 letters. No letter repeats. How many codes?', '15,600', 26*25*24==15600)
P(r'Find $\dfrac{8!}{6!}$.', '56', factorial(8)//factorial(6)==56)
P(r'Find ${}_7P_3$.', '210', math.perm(7,3)==210)
P(r'11 people. Choose a leader and a driver. How many ways?', '110', math.perm(11,2)==110)
P(r'10 swimmers. In how many orders can they finish first, second, and third?', '720', math.perm(10,3)==720)
P(r'Find $\dbinom{11}{3}$.', '165', comb(11,3)==165)
P(r'8 plants. Choose 4 for a test. How many ways?', '70', comb(8,4)==70)
P(r'9 soccer teams. Each team plays every other team one time. How many games?', '36', comb(9,2)==36)
P(r'How many arrangements of the letters in APPLE?', '60', len(set(permutations('APPLE')))==60)
P(r'How many arrangements of the letters in COFFEE?', '180', len(set(permutations('COFFEE')))==180)
M(r'6 people. Choose 2 to wash the dishes. A student writes ${}_6P_2=30$. What went wrong? Write the correct answer.', r'Both people do the same job, so order does not matter. $\binom62=15$', comb(6,2)==15 and math.perm(6,2)==30)
W(r'DNA uses 4 letters: A, C, G, T. A ``word'+"''"+r' in DNA is 3 letters long. Repeats are allowed. How many words are there?', '64', 4**3==64)
W(r'A doctor has 5 patients. In how many orders can the doctor see them? How many orders are there if one very sick patient must be first?', '120; 24', factorial(5)==120 and factorial(4)==24)
X(r'Find ${}_7P_2$.', '42', math.perm(7,2)==42)
X(r'10 people. Choose 2 to help. How many ways?', '45', comb(10,2)==45)
X(r'In how many orders can 4 people stand in a line?', '24', factorial(4)==24)

T('13-109',split=3)
R(r'$P(\text{event})=\frac{\text{outcomes we want}}{\text{all outcomes}}$. \; $P(\text{not }A)=1-P(A)$. \; $P(A\text{ or }B)=P(A)+P(B)-P(A\text{ and }B)$: subtract the overlap one time.')
F(r'Tiles are numbered 1 to 10. Pick one. Find $P(\text{even or greater than }7)$.', [
 (r'\text{even: }2,4,6,8,10\;\longrightarrow\;\blk\text{ of 10}', r'Count the even numbers.'),
 (r'\text{greater than 7: }8,9,10\;\longrightarrow\;\blk\text{ of 10}', r'Count the numbers greater than 7.'),
 (r'\text{both: }8,10\;\longrightarrow\;\blk\text{ of 10}', r'The overlap was counted twice.'),
 (FR('5','10')+'+'+FR('3','10')+'-'+FR(r'\blk','10')+'='+FR(r'\blk','10')+'='+FR('3','5'), r'Add. Subtract the overlap once.')], ['5','3','2','2','6'])
pr=lambda n,f: Q(sum(bool(f(k)) for k in range(1,n+1)),n)
assert pr(10,lambda k:k%2==0 or k>7)==Q(3,5)
P(r'A bag has 5 red and 7 blue marbles. Find $P(\text{blue})$.', r'$\frac{7}{12}$', Q(7,5+7)==Q(7,12))
P(r'Tiles are numbered 1 to 12. Pick one. Find $P(\text{multiple of }4)$.', r'$\frac14$', pr(12,lambda k:k%4==0)==Q(1,4))
P(r'Pick one letter from the word SCIENCE. Find $P(\text{vowel})$.', r'$\frac37$', Q(sum(c in 'AEIOU' for c in 'SCIENCE'),7)==Q(3,7))
P(r'$P(A)=0.62$. Find $P(\text{not }A)$.', '0.38', near(1-.62,.38))
P(r'A bag has 3 green, 8 white, and 4 black marbles. Find $P(\text{not white})$.', r'$\frac{7}{15}$', 1-Q(8,15)==Q(7,15))
P(r'$P(A)=0.45$, $P(B)=0.35$, $P(A\text{ and }B)=0.15$. Find $P(A\text{ or }B)$.', '0.65', near(.45+.35-.15,.65))
spin=r'\begin{tikzpicture}[font=\small]\draw[semithick](0,0)circle(1.15);'+''.join(r'\draw(0,0)--(%s:1.15);\node at (%s:.82){%d};'%(90-45*i,67.5-45*(i-0),i+1) for i in range(8))+r'\draw[very thick,-Stealth](0,0)--(48:.6);\fill(0,0)circle(2pt);\end{tikzpicture}'
P(r'Spin the spinner. Find $P(3\text{ or }6)$ and $P(\text{even or less than }4)$.'+FIG(spin), r'$\frac14$ and $\frac34$', pr(8,lambda k:k in(3,6))==Q(1,4) and pr(8,lambda k:k%2==0 or k<4)==Q(3,4))
P(r'Two spinners each have equal parts 1, 2, 3, 4. Finish the table of sums.'+FIG(tab([['$+$',1,2,3,4]]+[[i]+[r'\rule{.45cm}{0pt}']*4 for i in range(1,5)],1.45)), 'row 1: 2, 3, 4, 5; row 2: 3, 4, 5, 6; row 3: 4, 5, 6, 7; row 4: 5, 6, 7, 8', [[i+j for j in range(1,5)] for i in range(1,5)]==[[2,3,4,5],[3,4,5,6],[4,5,6,7],[5,6,7,8]])
S2=[i+j for i in range(1,5) for j in range(1,5)]
P(r'Use the table in problem 8. Find $P(\text{sum is }5)$.', r'$\frac14$', Q(S2.count(5),16)==Q(1,4))
P(r'Use the table in problem 8. Find $P(\text{sum is at least }7)$ and $P(\text{sum is not }2)$.', r'$\frac{3}{16}$ and $\frac{15}{16}$', Q(sum(s>=7 for s in S2),16)==Q(3,16) and 1-Q(S2.count(2),16)==Q(15,16))
M(r'A class has 30 students. 12 take art. 10 take music. 4 take both. A student writes $P(\text{art or music})=\frac{12}{30}+\frac{10}{30}=\frac{22}{30}$. What went wrong? Write the correct answer.', r'The 4 who take both were counted twice. $\frac{12}{30}+\frac{10}{30}-\frac{4}{30}=\frac{18}{30}=\frac35$', Q(12+10-4,30)==Q(3,5))
W(r'In one city, 44\% of people have blood type O, 42\% have A, 10\% have B and 4\% have AB. Pick one person. Find $P(\text{O or B})$ and $P(\text{not AB})$.', r'54\% and 96\%', 44+10==54 and 100-4==96 and 44+42+10+4==100)
W(r'A factory tests 500 lamps. 12 do not work. Pick one of these lamps. Find the probability that it works. Write a decimal.', '0.976', 1-Q(12,500)==Q(976,1000))
X(r'A bag has 2 red and 8 blue marbles. Find $P(\text{red})$.', r'$\frac15$', Q(2,10)==Q(1,5))
X(r'$P(A)=0.27$. Find $P(\text{not }A)$.', '0.73', near(1-.27,.73))
X(r'Tiles are numbered 1 to 9. Pick one. Find $P(\text{odd})$.', r'$\frac59$', pr(9,lambda k:k%2)==Q(5,9))

T('13-110',split=3)
R(r'``And'+"''"+r' means multiply. Independent: $P(A)\cdot P(B)$. Dependent: $P(A)\cdot P(B\,|\,A)$. \; $P(B\,|\,A)=\frac{P(A\text{ and }B)}{P(A)}$: look only at the $A$ group. \; $P(\text{at least one})=1-P(\text{none})$.')
F(r'A bag has 5 red and 3 blue marbles. Draw two without replacement. Find $P(\text{both red})$.', [
 (r'P(\text{1st red})='+FR('5',r'\blk'), r'5 of all the marbles are red.'),
 (r'P(\text{2nd red})='+FR(r'\blk',r'\blk'), r'One red is gone. Both numbers go down by 1.'),
 (FR('5','8')+r'\cdot'+FR('4','7')+'='+FR('20',r'\blk')+'='+FR(r'\blk','14'), r'Multiply. Simplify.')], ['8','4','7','56','5'])
assert Q(5,8)*Q(4,7)==Q(20,56)==Q(5,14)
P(r'A spinner has 4 equal parts: 1, 2, 3, 4. Spin it two times. Find $P(\text{both are }1)$.', r'$\frac{1}{16}$', Q(1,4)**2==Q(1,16))
P(r'$A$ and $B$ are independent. $P(A)=0.8$, $P(B)=0.25$. Find $P(A\text{ and }B)$.', '0.2', Q(8,10)*Q(1,4)==Q(2,10))
def dr(bag,test,repl=False):
    o=list(itertools.product(range(len(bag)),repeat=2)) if repl else list(permutations(range(len(bag)),2))
    return Q(sum(test(bag[i],bag[j]) for i,j in o),len(o))
P(r'A bag has 3 red and 2 blue marbles. Draw one, put it back, and draw again. Find $P(\text{both red})$.', r'$\frac{9}{25}$', dr('RRRBB',lambda a,b:a+b=='RR',True)==Q(9,25))
P(r'A bag has 3 red and 2 blue marbles. Draw two without replacement. Find $P(\text{both red})$.', r'$\frac{3}{10}$', dr('RRRBB',lambda a,b:a+b=='RR')==Q(3,10))
P(r'A box has 7 good lamps and 2 broken lamps. Take two without replacement. Find $P(\text{both good})$.', r'$\frac{7}{12}$', dr('G'*7+'XX',lambda a,b:a+b=='GG')==Q(7,12))
P(r'A box has 4 blue and 3 black pens. Take two without replacement. Find $P(\text{one of each color})$.', r'$\frac47$', dr('UUUUKKK',lambda a,b:a!=b)==Q(4,7))
P(r'$P(A\text{ and }B)=0.18$ and $P(A)=0.6$. Find $P(B\,|\,A)$.', '0.3', Q(18,100)/Q(6,10)==Q(3,10))
P(r'Find $P(\text{bus}\,|\,\text{Grade 9})$.'+FIG(tab([['','Bus','Walk','Total'],['Grade 9',24,16,40],['Grade 10',15,25,40],['Total',39,41,80]],1.15)), r'$\frac35$', 24+16==40 and 15+25==40 and 24+15==39 and Q(24,40)==Q(3,5))
P(r'Use the table in problem 8. Find $P(\text{Grade 9}\,|\,\text{bus})$.', r'$\frac{8}{13}$', Q(24,39)==Q(8,13))
P(r'Flip a coin 5 times. Find $P(\text{at least one head})$.', r'$\frac{31}{32}$', 1-Q(1,2)**5==Q(31,32))
M(r'A coin lands heads 3 times in a row. A student says tails is now more likely on the next flip. What went wrong? Write the correct probability of tails.', r'The flips are independent. The first 3 flips do not change the next one. $P(\text{tails})=\frac12$', Q(1,2)**4/Q(1,2)**3==Q(1,2))
W(r'150 people do not have the flu, and 50 people do. A test is positive for 6 of the 150 and for 45 of the 50. Find $P(\text{flu}\,|\,\text{positive})$.', r'$\frac{45}{51}=\frac{15}{17}$', Q(45,45+6)==Q(15,17))
W(r'Two water pumps work independently with probabilities 0.95 and 0.8. Find the probability that at least one works.', '0.99', 1-Q(5,100)*Q(2,10)==Q(99,100))
X(r'Flip a coin 2 times. Find $P(\text{at least one head})$.', r'$\frac34$', 1-Q(1,2)**2==Q(3,4))
X(r'$P(A\text{ and }B)=0.1$ and $P(A)=0.4$. Find $P(B\,|\,A)$.', '0.25', Q(1,10)/Q(4,10)==Q(1,4))
X(r'A bag has 2 red and 2 blue tiles. Draw two, no replacement. Find $P(\text{both red})$.', r'$\frac16$', dr('RRBB',lambda a,b:a+b=='RR')==Q(1,6))

T('13-111',split=2)
R(r'Points go up: positive correlation, $r>0$. Points go down: negative, $r<0$. The size of $r$ tells how strong. A line from two points: $m=\frac{y_2-y_1}{x_2-x_1}$, then use $y=mx+b$ to find $b$.')
F(r'The line passes through $(2,9)$ and $(6,21)$. Find its equation.', [
 ('m='+FR('21-9',r'6-\blk')+r'=\blk', r'Slope.'),
 (r'9=3(\blk)+b', r'Use the point $(2,9)$.'),
 (r'b=\blk', r'Subtract 6.'),
 (r'y=\blk x+\blk', r'Put $m$ and $b$ in.')], ['2','3','2','3','3','3'])
assert Q(21-9,6-2)==3 and 9-3*2==3
p1=[(1,2),(2,3),(3,5),(4,6),(5,9)]; p2=[(1,9),(2,7),(3,6),(4,4),(5,1)]
P(r'Draw a scatter plot. Describe the correlation: \newline $(1,2)$, $(2,3)$, $(3,5)$, $(4,6)$, $(5,9)$'+FIG(axes(6,10,2)), 'positive (the points go up)', cov(p1)>0)
P(r'Describe the correlation. Then write the five points.'+FIG(axes(6,10,1,p2)), r'negative; $(1,9)$, $(2,7)$, $(3,6)$, $(4,4)$, $(5,1)$', cov(p2)<0)
P(r'Describe $r=-0.88$.', 'strong negative correlation', -1<=-0.88<0 and abs(-0.88)>.8)
P(r'Which is stronger, $r=0.65$ or $r=-0.75$?', '$r=-0.75$', abs(-.75)>abs(.65))
P(r'$y=4.5x+10$. Predict $y$ when $x=6$. Find $x$ when $y=55$.', '37; 10', 4.5*6+10==37 and 4.5*10+10==55)
P(r'$y=-3x+60$, where $x$ is hours and $y$ is gallons in a tank. What does the slope mean? What does the 60 mean?', 'The tank loses 3 gallons each hour. It had 60 gallons at the start.', (-3*1+60)-(-3*0+60)==-3 and -3*0+60==60)
ln2=lambda a,b:(Q(b[1]-a[1],b[0]-a[0]), a[1]-Q(b[1]-a[1],b[0]-a[0])*a[0])
P(r'Find the line through $(1,5)$ and $(4,17)$.', '$y=4x+1$', ln2((1,5),(4,17))==(4,1))
P(r'Find the line through $(2,30)$ and $(7,10)$. Predict $y$ when $x=5$.', '$y=-4x+38$; 18', ln2((2,30),(7,10))==(-4,38) and -4*5+38==18)
P(r'Data has $x$ from 2 to 12. A line predicts $y$ at $x=7$. Interpolation or extrapolation?', 'interpolation (7 is inside the data)', 2<7<12)
P(r'A graph starts at 80. It shows 84, then 90. Find the real percent increase. Round to 2 decimals.', r'7.14\%', rd(100*6/84,7.14,2))
M(r'For children from 2 to 10 years old, $y=2.5x+30$ gives the height in inches at age $x$. A student writes: at age 30, the height is $2.5(30)+30=105$ inches. What went wrong?', 'Age 30 is outside the data (2 to 10). This is extrapolation. The line cannot be trusted there: 105 inches is almost 9 feet, and people stop growing.', 2.5*30+30==105 and 105/12<9 and not 2<=30<=10)
W(r'In 1897 Amos Dolbear wrote about crickets as thermometers. A short form of the rule is $T=n+40$. $n$ is the number of chirps in 15 seconds, and $T$ is in ${}^\circ$F. Find $T$ for 32 chirps. How many chirps at $80\,{}^\circ$F?', r'$72\,{}^\circ$F; 40 chirps', 32+40==72 and 80-40==40)
W(r'More fire trucks at a fire goes with more damage: $r=0.9$. Do fire trucks cause the damage? Explain.', 'No. A bigger fire needs more trucks and also does more damage. Correlation is not causation.', 'hand: reasoning in words')
X(r'Describe $r=0.91$.', 'strong positive correlation', .8<.91<=1)
X(r'$y=2x+15$. Predict $y$ when $x=8$.', '31', 2*8+15==31)
X(r'Find the line through $(1,6)$ and $(3,14)$.', '$y=4x+2$', ln2((1,6),(3,14))==(4,2))
