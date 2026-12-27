from api import *
import api, re
# ---- room for tall fractions; answers keep a number and its unit together ----
def R(s): api.R(s.replace(r'\dfrac',r'\rule[-12pt]{0pt}{28pt}\dfrac'))
def F(q,steps,blanks): api.F(q,[((r'\rule[-19pt]{0pt}{37pt}' if re.search(r'\\dfrac\{[^{}]*\}\{[^{}]*\\blk',a) else r'\rule[-12pt]{0pt}{31pt}' if r'\dfrac' in a else '')+a,b) for a,b in steps],blanks)
tie=lambda a: re.sub(r'(?<=[\d$]) (?=(?:cm|mm|km|m|kg|g|L|mL|ha|h|min|p\.m\.)\b)','~',a)
def P(q,a,c): api.P(q,tie(a),c)
def M(q,a,c): api.M(q,tie(a),c)
def W(q,a,c): api.W(q,tie(a),c)
def X(q,a,c): api.X(q,tie(a),c)
# ---- figures: black and grey, to scale ----
def fig(body,s=1,k=1.35): return r'\par\smallskip\hspace*{1.9em}\begin{tikzpicture}[x='+str(round(s*k,3))+'cm,y='+str(round(s*k,3))+r'cm,line width=.7pt,font=\small,line join=round]'+body+r'\end{tikzpicture}'
def path(pts,o=''): return r'\draw['+o+']'+'--'.join('(%.4g,%.4g)'%p for p in pts)+';'
def poly(pts,o=''): return r'\draw['+o+']'+'--'.join('(%.4g,%.4g)'%p for p in pts)+'--cycle;'
def lab(*L): return ''.join(r'\node[%s,inner sep=2.5pt] at (%.4g,%.4g) {%s};'%(a,x_,y_,t) for x_,y_,a,t in L)
from collections import Counter
def tal(a,b): return r'\begin{tikzpicture}[baseline=1pt,line width=.8pt,line cap=round]'+''.join(''.join(r'\draw (%.2f,0)--+(0,.3);'%(k*.62+i*.1) for i in range(4))+r'\draw (%.2f,.03)--+(.46,.24);'%(k*.62-.08) for k in range(a))+''.join(r'\draw (%.2f,0)--+(0,.3);'%(a*.62+i*.1) for i in range(b))+r'\end{tikzpicture}'
def ftab(*rows): # first cell of each row is its name
    n=len(rows[0])-1
    return r'\par\smallskip\hspace*{1.9em}{\small\renewcommand{\arraystretch}{1.25}\setlength{\tabcolsep}{5pt}\begin{tabular}{|l|'+'c|'*n+r'}\hline '+''.join('&'.join(str(v) for v in r)+r'\\\hline ' for r in rows)+r'\end{tabular}}'
def mean(x,f): return Q(sum(Q(a)*b for a,b in zip(x,f)),sum(f))
def vals(x,f): return [a for a,b in zip(x,f) for _ in range(b)]
def axes(xs,xl,ymax,step,yl,s=.45,w=1.5,bars=None): # bar chart, or blank axes when bars is None
    n=len(xs); W_=n*w+.4; u=4/ymax
    b=''.join(r'\draw[black!30,thin] (0,%.4g)--(%.4g,%.4g);\node[left,font=\scriptsize] at (0,%.4g) {%d};'%(k*u,W_,k*u,k*u,k) for k in range(0,ymax+1,step))
    if bars: b+=''.join(r'\draw[fill=black!25] (%.4g,0) rectangle (%.4g,%.4g);'%(i*w+.45*w-.1,(i+1)*w-.05,v*u) for i,v in enumerate(bars))
    b+=r'\draw[line width=1pt] (0,4.2)--(0,0)--(%.4g,0);'%W_+''.join(r'\node[below,font=\scriptsize] at (%.4g,0) {%s};'%(i*w+.725*w-.07,t) for i,t in enumerate(xs))
    return fig(b+r'\node[rotate=90,font=\scriptsize] at (-1.05,2) {%s};'%yl,s*2,1)

T('14-01',split=3)
R(r'Go through the data \textbf{once} and make one tally stroke for each item. The fifth stroke crosses the first four. In a pictogram, use the \textbf{key}: pictures $\times$ key.')
_d=[2,3,3,4,2,3,5,4,3,2,3,4,3,2,4]; _c=Counter(_d)
F(r'These are the numbers of rooms in 15 homes: \; $2,\;3,\;3,\;4,\;2,\;3,\;5,\;4,\;3,\;2,\;3,\;4,\;3,\;2,\;4$. \; Count each number.', [
 (r'\text{2 rooms: }'+tal(0,4)+r'=\blk', r'Count the strokes.'),
 (r'\text{3 rooms: }'+tal(1,1)+r'=\blk', r'One bundle is 5.'),
 (r'\text{4 rooms: }\blk\qquad\text{5 rooms: }\blk', r'Count these in the list.'),
 (r'4+6+4+1=\blk', r'Check: there are 15 homes.')], ['4','6','4','1','15'])
assert [_c[k] for k in (2,3,4,5)]==[4,6,4,1] and len(_d)==15
P(r'What number does this tally show? \enspace '+tal(4,3), r'23', 4*5+3==23)
P(r'Show 19 with tally strokes.', r'3 bundles and 4 strokes: '+tal(3,4), 3*5+4==19)
_g=[0,2,1,1,3,2,1,0,1,2,1,3]; _k=Counter(_g)
P(r'These are the goals in 12 games: $0,2,1,1,3,2,1,0,1,2,1,3$. Fill in the table.'+ftab(['Goals',0,1,2,3],['Tally']+[r'\rule{0pt}{17pt}\rule{23pt}{0pt}']*4,['Frequency']+[r'\rule{0pt}{14pt}']*4), r'Frequency 2, 5, 3, 2', [_k[i] for i in range(4)]==[2,5,3,2])
P(r'In Problem 3, how many games had more than 1 goal?', r'5', sum(v>1 for v in _g)==5)
def pics(v): # 1 = whole circle, .5 = half
    b=''.join(r'\fill[black!55] (%.2f,0) circle(.15);'%(i*.4) for i in range(int(v)))
    if v!=int(v): b+=r'\fill[black!55] (%.2f,-.15) arc(270:90:.15)--cycle;'%(int(v)*.4)
    return r'\begin{tikzpicture}[baseline=-3pt]\path (-.15,-.2) rectangle (1.75,.2);'+b+r'\end{tikzpicture}'
_pt={'Mon':3,'Tue':2.5,'Wed':4}
P(r'The pictogram shows eggs sold. How many eggs were sold on Tuesday?'+ftab(*[[k,pics(v)] for k,v in _pt.items()])+r'\par\smallskip\hspace*{1.9em}{\small Key: \begin{tikzpicture}[baseline=-3pt]\fill[black!55] (0,0) circle(.15);\end{tikzpicture} = 4 eggs}', r'$2\frac12\times4=10$ eggs', _pt['Tue']*4==10)
P(r'In Problem 5, how many more eggs were sold on Wednesday than on Monday?', r'4 eggs', (_pt['Wed']-_pt['Mon'])*4==4)
P(r'One picture stands for 8 cans. How many pictures show 52 cans?', r'$6\frac12$ pictures', Q(52,8)==Q(13,2))
P(r'In a pictogram, 9 pictures show 45 bottles. How many bottles does one picture stand for?', r'5 bottles', Q(45,9)==5)
P(r'You ask 20 classmates how they come to school. Is the data primary or secondary? Why?', r'Primary. You collect it yourself.', 'hand: definition of primary data')
P(r'In a fair sample of 80 students, 28 walk to school. The school has 1,000 students. Estimate the number who walk.', r'About 350 students', Q(28,80)*1000==350)
M(r'One picture stands for 10 birds. Joy read $4\frac12$ pictures like this: \; $4\times10+1=41$ birds. \; What went wrong? Write the correct answer.', r'Half a picture stands for 5 birds, not 1. $4\frac12\times10=45$ birds', Q(9,2)*10==45)
W(r'A factory tests 200 light bulbs, chosen at random. 6 do not work. Estimate how many of 15,000 bulbs do not work.', r'About 450 bulbs', Q(6,200)*15000==450)
W(r'A radio station asks its listeners: ``Do you like radio more than television?\textquotedblright\ Is this a fair sample of the town? Why?', r'No. It is biased. The people who are listening already like radio.', 'hand: biased sample')
X(r'One picture stands for 4 fish. How many fish do $5\frac12$ pictures show?', r'22', Q(11,2)*4==22)
X(r'How many bundles of 5 and how many single strokes show 34?', r'6 bundles and 4 single strokes', divmod(34,5)==(6,4))
X(r'In a fair sample of 40, 10 like tea. Estimate the number in 600.', r'About 150', Q(10,40)*600==150)

T('14-02',split=2)
R(r'Read the \textbf{scale} first. ``How many more\textquotedblright\ means subtract. In a two-way table, add across for the row total and down for the column total. Pie chart angle $=$ fraction of the total $\times360^\circ$.')
F(r'A shelf has 60 books: 25 science, 20 story and 15 history. Find each angle for a pie chart.', [
 (r'\text{Science: }\dfrac{25}{\blk}\times360^\circ=\blk^\circ', r'Fraction of the total, times $360^\circ$.'),
 (r'\text{Story: }\dfrac{20}{60}\times360^\circ=\blk^\circ', r'20 books out of 60.'),
 (r'\text{History: }\dfrac{\blk}{60}\times360^\circ=\blk^\circ', r'15 books out of 60.'),
 (r'150^\circ+120^\circ+90^\circ=\blk^\circ', r'Check: a full turn.')], ['60','150','120','15','90','360'])
assert [Q(k,60)*360 for k in (25,20,15)]==[150,120,90]
_b=dict(Mon=15,Tue=25,Wed=10,Thu=30)
P(r'The bar chart shows the books borrowed from a library. How many were borrowed on Tuesday?'+axes(list(_b),'',30,5,'Books',.5,1.2,list(_b.values())), r'25', _b['Tue']==25)
P(r'Use the chart in Problem 1.\newline (a) How many more books were borrowed on Thursday than on Monday?\newline (b) How many were borrowed in the 4 days?\newline (c) What fraction were borrowed on Thursday?', r'(a) 15 (b) 80 (c) $\frac38$', _b['Thu']-_b['Mon']==15 and sum(_b.values())==80 and Q(_b['Thu'],80)==Q(3,8))
P(r'A bar chart uses 1 cm for 20 students. How tall is the bar for 90 students?', r'4.5 cm', Q(90,20)==Q(9,2))
P(r'The frequencies in a table are 14, $x$, 8 and 11. The total is 45. Find $x$.', r'12', 45-14-8-11==12)
P(r'A farm has these fields: maize 6, rice 9, yam 4, beans 7. Draw a bar chart.'+axes(['Maize','Rice','Yam','Beans'],'',10,2,'Fields',.5,1.2), r'Bars 6, 9, 4 and 7 high, with equal widths and equal gaps', 'hand: drawing')
P(r'Fill in the totals.'+ftab(['',r'\textbf{Boys}',r'\textbf{Girls}',r'\textbf{Total}'],['Swim',14,10,r'\rule{0pt}{17pt}'],['Run',11,15,r'\rule{0pt}{17pt}'],[r'\textbf{Total}',r'\rule{0pt}{17pt}','','']), r'Swim 24, Run 26; Boys 25, Girls 25; 50 altogether', (14+10,11+15,14+11,10+15,14+10+11+15)==(24,26,25,25,50))
P(r'Use the table in Problem 6. What percent of the girls swim?', r'40\%', Q(10,10+15)*100==40)
P(r'In a pie chart of 90 students, 35 like rice best. Find the angle for rice.', r'$140^\circ$', Q(35,90)*360==140)
P(r'One row of a two-way table has 17 boys, $a$ girls and a total of 31. Find $a$.', r'14', 31-17==14)
P(r'A pie chart shows 200 trees. The angle for palm trees is $72^\circ$. How many palm trees are there?', r'40', Q(72,360)*200==40)
M(r'A class has 20 boys and 30 girls. 8 of the boys wear glasses. Ivy wrote: \; $\dfrac{8}{50}=16\%$ of the boys wear glasses. \; What went wrong? Write the correct answer.', r'Ivy divided by the whole class. Use only the 20 boys: $\frac{8}{20}=40\%$', Q(8,20)*100==40 and Q(8,50)*100==16)
W(r'A hospital tests the blood of 120 donors: 60 are group O, 30 are A, 24 are B and 6 are AB. Find the four angles for a pie chart.', r'O $180^\circ$, A $90^\circ$, B $72^\circ$, AB $18^\circ$', [Q(k,120)*360 for k in (60,30,24,6)]==[180,90,72,18])
X(r'A bar chart uses 1 cm for 4 cars. How tall is the bar for 30 cars?', r'7.5 cm', Q(30,4)==Q(15,2))
X(r'9 of 45 students like tennis. Find the pie chart angle for tennis.', r'$72^\circ$', Q(9,45)*360==72)
X(r'A class has 12 boys and 18 girls. What percent are boys?', r'40\%', Q(12,30)*100==40)

T('14-03',split=2)
R(r'In a table, mean $=\dfrac{\text{sum of all the }f\times x}{\text{sum of all the }f}$. \; Mode: the highest frequency. \; Range $=$ largest $-$ smallest. \; Total $=$ mean $\times$ how many. An \textbf{outlier} pulls the mean.')
F(r'Find the mean mark.'+ftab(['Mark $x$',1,2,3,4],['Frequency $f$',3,6,7,4]), [
 (r'3\times1+6\times2+7\times3+4\times\blk', r'Multiply each mark by its frequency.'),
 (r'=3+12+\blk+16=\blk', r'Add.'),
 (r'3+6+7+4=\blk', r'Add the frequencies.'),
 (r'52\div20=\blk', r'Divide.')], ['4','21','52','20','2.6'])
assert mean([1,2,3,4],[3,6,7,4])==Q(52,20)==Q(26,10)
P(r'Find the mean.'+ftab(['$x$',1,2,3],['$f$',4,3,3]), r'1.9', mean([1,2,3],[4,3,3])==Q(19,10))
P(r'Use the table in Problem 1. Find the mode and the median.', r'Mode 1; median 2', statistics.mode(vals([1,2,3],[4,3,3]))==1 and statistics.median(vals([1,2,3],[4,3,3]))==2)
P(r'Find the mean number of goals.'+ftab(['Goals $x$',0,1,2,3],['Games $f$',5,8,4,3]), r'1.25 goals', mean([0,1,2,3],[5,8,4,3])==Q(5,4))
P(r'Find the mean.'+ftab(['$x$',10,20,30],['$f$',2,5,3]), r'21', mean([10,20,30],[2,5,3])==21)
P(r'Find the range of 34, 19, 27, 41 and 22.', r'22', max(34,19,27,41,22)-min(34,19,27,41,22)==22)
P(r'Name the outlier. Then find the median: \; 12, 14, 13, 45, 11.', r'45; median 13', statistics.median([12,14,13,45,11])==13)
P(r'Find the mean of 10, 12, 11, 13 and 54. Then find the mean without the outlier.', r'20; 11.5', Q(10+12+11+13+54,5)==20 and Q(10+12+11+13,4)==Q(23,2))
P(r'The mean of 5 numbers is 12. The mean of 15 other numbers is 16. Find the mean of all 20 numbers.', r'15', Q(5*12+15*16,20)==15)
P(r'The mean of 6 numbers is 20. One more number joins, and the mean becomes 22. Find the new number.', r'34', 7*22-6*20==34)
P(r'The mean of this table is 2.2. Find $k$.'+ftab(['$x$',1,2,3],['$f$',3,'$k$',5]), r'$k=2$', solve(Eq(3+2*x+15,Rational(22,10)*(8+x)),x)==[2])
M(r'The values 1, 2, 3 have frequencies 2, 3, 5. Leo wrote: \; mean $=\dfrac{2+6+15}{3}=7.67$. \; What went wrong? Write the correct answer.', r'Leo divided by the 3 columns. Divide by the sum of the frequencies, 10. $23\div10=2.3$', mean([1,2,3],[2,3,5])==Q(23,10))
W(r"A nurse counts a patient's heart beats in five different minutes: 72, 74, 71, 173, 73. One reading is a mistake. Which one? Find the mean without it.", r'173; mean 72.5', Q(72+74+71+73,4)==Q(145,2))
W(r'Each week, four workers earn \ifng{\naira 40,000}{\$600} each and the manager earns \ifng{\naira 240,000}{\$2,100}. Find the mean and the median. Which describes the pay better?', r'\ifng{Mean \naira 80,000; median \naira 40,000}{Mean \$900; median \$600}. The median: the outlier pulls the mean up.', Q(4*600+2100,5)==900 and Q(4*40000+240000,5)==80000)
X(r'Find the range of 17, 9, 25 and 14.', r'16', max(17,9,25,14)-min(17,9,25,14)==16)
X(r'The mean of 7 numbers is 12. Find their total.', r'84', 7*12==84)
X(r'Find the median of 8, 3, 15, 6, 9, 10.', r'8.5', statistics.median([8,3,15,6,9,10])==8.5)

T('14-04',split=3)
R(r'\textbf{Boundary}: halfway between two classes. \; Width $=$ upper boundary $-$ lower boundary. \; Midpoint $=\dfrac{\text{first}+\text{last}}{2}$. To estimate the mean, use the midpoints as $x$.')
F(r'Estimate the mean mark.'+ftab(['Marks','1--5','6--10','11--15'],['Midpoint $x$',3,r'\rule{0pt}{16pt}\rule{26pt}{0pt}',13],['Frequency $f$',4,10,6]), [
 (r'\dfrac{6+10}{2}=\blk', r'The missing midpoint.'),
 (r'4\times3+10\times\blk+6\times13=\blk', r'Frequency times midpoint. Add.'),
 (r'170\div\blk=\blk', r'Divide by the sum of the frequencies.')], ['8','8','170','20','8.5'])
assert mean([3,8,13],[4,10,6])==Q(17,2)
P(r'The classes are 21--30, 31--40, 41--50. Find the boundaries of 31--40.', r'30.5 and 40.5', (Q(30+31,2),Q(40+41,2))==(Q(61,2),Q(81,2)))
P(r'Find the midpoint of the class 60--69.', r'64.5', Q(60+69,2)==Q(129,2))
P(r'Find the width of the class 20--24, if the next class is 25--29.', r'5', Q(24+25,2)-Q(19+20,2)==5)
P(r'Lengths are in the classes 4.0--4.4, 4.5--4.9, 5.0--5.4. Find the boundaries and the midpoint of 4.5--4.9.', r'4.45 and 4.95; 4.7', Q(44+45,20)==Q(445,100) and Q(49+50,20)==Q(495,100) and Q(45+49,20)==Q(47,10))
_m=[2,14,9,21,17,6,11,25,13,8,19,10]
P(r'These are the masses of 12 dogs in kg: $2,14,9,21,17,6,$ $11,25,13,8,19,10$. Fill in the table.'+ftab(['Mass (kg)','1--10','11--20','21--30'],['Frequency',r'\rule{0pt}{18pt}','','']), r'5, 5, 2', [sum(l<=v<=l+9 for v in _m) for l in (1,11,21)]==[5,5,2])
_f=[4,7,6,3]; _mid=[Q(11,2)+10*i for i in range(4)]
_ax=''.join(r'\draw[black!30,thin] (0,%.3g)--(4.3,%.3g);\node[left,font=\scriptsize] at (0,%.3g) {%d};'%(k*.4,k*.4,k*.4,k) for k in range(0,9))+r'\draw[line width=1pt] (0,3.4)--(0,0)--(4.5,0);'+''.join(r'\draw (%.3g,0)--+(0,-.1) node[below,font=\scriptsize]{%s.5};'%(.15+i,i*10) for i in range(5))
P(r'Draw a histogram of these marks.'+ftab(['Marks','1--10','11--20','21--30','31--40'],['$f$']+_f)+fig(_ax,1,1), r'Bars 4, 7, 6 and 3 high. They touch at 10.5, 20.5 and 30.5.', 'hand: drawing')
P(r'Use Problem 6. Name the modal class. Which class has the median?', r'Both are 11--20.', max(_f)==_f[1] and _f[0]<10 and _f[0]+_f[1]>=11 and sum(_f)==20)
P(r'Use Problem 6. What percent of the students scored more than 20?', r'45\%', Q(_f[2]+_f[3],sum(_f))*100==45)
P(r'Use Problem 6. Find the four midpoints.', r'5.5, 15.5, 25.5, 35.5', [Q(10*i+1+10*i+10,2) for i in range(4)]==_mid)
P(r'Use Problem 6. Estimate the mean mark.', r'$390\div20=19.5$', mean(_mid,_f)==Q(39,2))
M(r'The classes are 10--14, 15--19, 20--24. Sara wrote: \; the width of 15--19 is $19-15=4$. \; What went wrong? Write the correct answer.', r'Use the boundaries, 14.5 and 19.5. The width is $19.5-14.5=5$', Q(19+20,2)-Q(14+15,2)==5)
_bf=[4,13,20,10,3]; _bm=[Q(22,10)+Q(i,2) for i in range(5)]
W(r'The table shows the masses of 50 new babies. A baby under 2.5 kg may need extra care. What percent is that? Then estimate the mean mass.'+ftab(['Mass (kg)','2.0--2.4','2.5--2.9','3.0--3.4','3.5--3.9','4.0--4.4'],['Babies']+_bf), r'8\%; $157.5\div50=3.15$ kg', sum(_bf)==50 and Q(4,50)*100==8 and mean(_bm,_bf)==Q(315,100))
X(r'Find the midpoint of the class 24--30.', r'27', Q(24+30,2)==27)
X(r'The classes are 1--8, 9--16, 17--24. Find the boundaries of 9--16.', r'8.5 and 16.5', (Q(8+9,2),Q(16+17,2))==(Q(17,2),Q(33,2)))
X(r'Find the width of the class 10--14, if the next class is 15--19.', r'5', Q(14+15,2)-Q(9+10,2)==5)

T('14-05',split=3)
R(r'$A\cap B$: in \textbf{both}. \; $A\cup B$: in $A$ \textbf{or} $B$ or both. \; $A^\prime$: in $U$, but not in $A$. \; $n(A\cup B)=n(A)+n(B)-n(A\cap B)$. In a Venn diagram, fill in the \textbf{middle first}.')
def venn(la,lb,s=1,extra=''): return fig(r'\draw (-2.6,-1.45) rectangle (2.6,1.6);\draw (-.65,0) circle(1.15);\draw (.65,0) circle(1.15);\node[font=\small] at (-1.75,1.1) {%s};\node[font=\small] at (1.75,1.1) {%s};\node[font=\small] at (-2.35,1.35) {$U$};'%(la,lb)+extra,s,1)
F(r'In a class of 36 students, 20 play soccer, 15 play volleyball and 7 play both. How many play neither?', [
 (r'\text{Soccer only: }20-\blk=\blk', r'Take off those who play both.'),
 (r'\text{Volleyball only: }15-7=\blk', r'Take off those who play both.'),
 (r'13+7+8=\blk', r'All who are inside the circles.'),
 (r'36-28=\blk', r'Neither: outside.')], ['7','13','8','28','8'])
assert 36-(20+15-7)==8
st=lambda s: r'$\{'+','.join(str(v) for v in sorted(s))+r'\}$'
_A={1,2,3,5,8}; _B={2,4,6,8}
P(r'List the set of factors of 15.', st({1,3,5,15}), {k for k in range(1,16) if 15%k==0}=={1,3,5,15})
P(r'$A=\{1,2,3,5,8\}$ and $B=\{2,4,6,8\}$. Find $A\cap B$.', r'$\{2,8\}$', _A&_B=={2,8})
P(r'Use the sets in Problem 2. Find $A\cup B$.', r'$\{1,2,3,4,5,6,8\}$', _A|_B=={1,2,3,4,5,6,8})
P(r'$U=\{1,2,3,\ldots,9\}$ and $E$ is the set of even numbers in $U$. List $E^\prime$.', r'$\{1,3,5,7,9\}$', {k for k in range(1,10) if k%2}=={1,3,5,7,9})
P(r'How many subsets does $\{2,4,6,8,10\}$ have?', r'32', 2**len({2,4,6,8,10})==32)
P(r'$n(A)=24$, $n(B)=17$ and $n(A\cap B)=8$. Find $n(A\cup B)$.', r'33', 24+17-8==33)
_U=set(range(1,11)); _a={k for k in _U if k%2==0}; _b3={k for k in _U if k%3==0}
P(r'$U=\{1,2,3,\ldots,10\}$. $A$ is the even numbers and $B$ is the multiples of 3. Write each number in its place.'+venn('$A$','$B$',1.2), r'$A$ only: 2, 4, 8, 10. Both: 6. $B$ only: 3, 9. Outside: 1, 5, 7', _a-_b3=={2,4,8,10} and _a&_b3=={6} and _b3-_a=={3,9} and _U-_a-_b3=={1,5,7})
_v=dict(a=7,b=5,c=6,ab=4,ac=3,bc=2,abc=1,o=2)
P(r'The diagram shows how many students take Art ($A$), Biology ($B$) and Chemistry ($C$).\newline (a) How many take Art?\newline (b) How many take exactly two?'+fig(r'\draw (-2.5,-2.5) rectangle (2.5,2.15);\draw (-.65,.45) circle(1.2);\draw (.65,.45) circle(1.2);\draw (0,-.7) circle(1.2);\node at (-1.95,1.6) {$A$};\node at (1.95,1.6) {$B$};\node at (1.4,-1.7) {$C$};'+''.join(r'\node at (%s) {%d};'%(p,_v[k]) for k,p in dict(a='-1.2,.75',b='1.2,.75',c='0,-1.35',ab='0,1',ac='-.75,-.3',bc='.75,-.3',abc='0,.05',o='-2.1,-2.15').items()),.82,1), r'(a) 15 (b) 9', _v['a']+_v['ab']+_v['ac']+_v['abc']==15 and _v['ab']+_v['ac']+_v['bc']==9)
P(r'$n(A\cup B)=40$, $n(A)=28$ and $n(B)=21$. Find $n(A\cap B)$.', r'9', 28+21-40==9)
P(r'Of 70 shoppers, 45 buy bread, 38 buy milk and 10 buy neither. How many buy both?', r'$83-60=23$', 45+38-(70-10)==23)
M(r'18 students play chess, 14 draw and 6 do both. Ola wrote: \; $18+14=32$ students do at least one. \; What went wrong? Write the correct answer.', r'The 6 who do both were counted twice. Subtract them once: $32-6=26$', 18+14-6==26)
W(r'A clinic sees 60 patients. 35 have a fever, 28 have a cough and 15 have both. How many have neither? How many have only a fever?', r'12; 20', 60-(35+28-15)==12 and 35-15==20)
W(r'Each of 50 nurses speaks \ifng{Hausa or Yoruba}{English or Spanish} or both. 34 speak \ifng{Hausa}{English} and 27 speak \ifng{Yoruba}{Spanish}. How many speak both?', r'11', 34+27-50==11)
X(r'List the set of prime numbers less than 12.', r'$\{2,3,5,7,11\}$', list(sp.primerange(2,12))==[2,3,5,7,11])
X(r'Find $\{1,4,9\}\cup\{4,8\}$.', r'$\{1,4,8,9\}$', {1,4,9}|{4,8}=={1,4,8,9})
X(r'$n(A)=12$, $n(B)=9$, $n(A\cap B)=4$. Find $n(A\cup B)$.', r'17', 12+9-4==17)

T('14-06',split=3)
R(r'$P(\text{event})=\dfrac{\text{number of ways it can happen}}{\text{total number of outcomes}}$. \; $P(\text{not }A)=1-P(A)$. \; Expected number $=$ probability $\times$ number of tries.')
F(r'A bag has 4 wood beads, 5 glass beads and 3 clay beads. One is picked at random. Find the probability that it is not glass.', [
 (r'4+5+3=\blk', r'Total number of beads.'),
 (r'P(\text{glass})=\dfrac{\blk}{\blk}', r'Glass beads over the total.'),
 (r'P(\text{not glass})=1-\dfrac{5}{12}=\dfrac{\blk}{12}', r'Subtract from 1.')], ['12','5','12','7'])
assert 1-Q(5,4+5+3)==Q(7,12)
def spin(labs,r=1.15):
    n=len(labs); return fig(r'\draw (0,0) circle(%s);'%r+''.join(r'\draw (0,0)--(%.4g:%s);\node[font=\small] at (%.4g:%s) {%s};'%(90-360*i/n,r,90-360*(i+.5)/n,.68*r,t) for i,t in enumerate(labs))+r'\draw[line width=1.4pt,-Stealth] (0,0)--(65:%s);\fill (0,0) circle(2pt);'%(.5*r),1,1)
P(r'A bag has 3 wood beads and 7 glass beads. One is picked at random. Find $P(\text{wood})$.', r'$\frac{3}{10}$', Q(3,3+7)==Q(3,10))
P(r'A letter is picked at random from the word SCIENCE. Find $P(\text{C})$.', r'$\frac27$', Q('SCIENCE'.count('C'),len('SCIENCE'))==Q(2,7))
P(r'Tiles are numbered 1 to 12. One is picked at random. Find the probability of a multiple of 5.', r'$\frac16$', Q(sum(k%5==0 for k in range(1,13)),12)==Q(1,6))
P(r'The spinner has 8 equal parts. Find the probability of a number greater than 5.'+spin(range(1,9)), r'$\frac38$', Q(sum(k>5 for k in range(1,9)),8)==Q(3,8))
P(r'Use the spinner in Problem 4. Find $P(9)$. Then find the probability of a number less than 9.', r'0; 1', sum(k==9 for k in range(1,9))==0 and Q(sum(k<9 for k in range(1,9)),8)==1)
P(r'The probability that a train is late is 0.35. Find the probability that it is not late.', r'0.65', 1-Q(35,100)==Q(65,100))
P(r'A box has 30 mangoes, and 6 are bad. One is picked at random. Find the probability that it is not bad.', r'$\frac45$', 1-Q(6,30)==Q(4,5))
P(r'The probability that a seed grows is $\frac45$. About how many of 450 seeds do we expect to grow?', r'About 360', Q(4,5)*450==360)
P(r'A bag has 9 wood beads and some clay beads. $P(\text{wood})=\frac38$. How many beads are clay?', r'$24-9=15$', 9/Q(3,8)-9==15)
P(r'Tiles are numbered 1 to 20. One is picked at random. Find the probability of a multiple of 4 or of 7.', r'$\frac{7}{20}$', Q(sum(k%4==0 or k%7==0 for k in range(1,21)),20)==Q(7,20))
M(r'A bowl has 3 ripe fruits and 5 unripe fruits. Emeka wrote: \; $P(\text{ripe})=\dfrac35$. \; What went wrong? Write the correct answer.', r'Divide by all the fruits, not by the unripe ones. $3+5=8$, so $P(\text{ripe})=\frac38$', Q(3,3+5)==Q(3,8))
W(r'In one town the probability that a person has blood group O is 0.45. About how many of 800 blood donors are group O? About how many are not?', r'About 360; about 440', Q(45,100)*800==360 and 800-360==440)
W(r'The probability that a machine part is faulty is $\frac{1}{50}$. A factory makes 3,000 parts. About how many good parts do we expect?', r'About 2,940', 3000*(1-Q(1,50))==2940)
X(r'The probability of rain is 0.2. Find the probability of no rain.', r'0.8', 1-Q(2,10)==Q(8,10))
X(r'A letter is picked at random from BANANA. Find $P(\text{A})$.', r'$\frac12$', Q('BANANA'.count('A'),6)==Q(1,2))
X(r'$P(\text{win})=\frac25$. A team plays 30 games. About how many wins do we expect?', r'About 12', Q(2,5)*30==12)

T('14-07',split=2)
R(r'Relative frequency $=\dfrac{\text{number of times it happened}}{\text{number of trials}}$. \; \textbf{Or} (cannot happen together): add. \; \textbf{And} (independent events): multiply.')
F(r'A coin is tossed. A spinner with equal parts 1, 2, 3 is spun. Find the probability of a tail and an odd number.', [
 (r'2\times3=\blk', r'Number of outcomes.'),
 (r'\text{T1, T}\blk', r'Tail and an odd number: 2 ways.'),
 (r'\dfrac{\blk}{6}=\dfrac{1}{\blk}', r'Ways over outcomes. Simplify.')], ['6','3','2','3'])
_s=[(c,k) for c in 'HT' for k in (1,2,3)]; assert Q(sum(c=='T' and k%2 for c,k in _s),len(_s))==Q(1,3)
P(r'A spinner lands on A 36 times in 80 spins. Find the relative frequency of A.', r'0.45', Q(36,80)==Q(45,100))
P(r'A player makes 21 of 30 free throws. Estimate the probability of making the next one.', r'0.7', Q(21,30)==Q(7,10))
P(r'In a test, 57 of 60 lamps work. About how many of 1,200 lamps will work?', r'About 1,140', Q(57,60)*1200==1140)
P(r'Ali tosses a coin 10 times and gets 6 heads. Mei tosses it 500 times and gets 255 heads. Which gives the better estimate of $P(\text{heads})$? Why?', r'Mei: $\frac{255}{500}=0.51$. There are more trials.', Q(255,500)==Q(51,100) and 500>10)
_t=[(a,b) for a in range(1,5) for b in range(1,5)]; pr2=lambda f: Q(sum(bool(f(a,b)) for a,b in _t),16)
_cell=r'\rule{0pt}{16pt}\rule{16pt}{0pt}'
P(r'Two spinners each have equal parts 1, 2, 3, 4. Fill in the table of sums.'+ftab(['$+$',1,2,3,4],*[[k]+[(k+j if k==1 and j<3 else _cell) for j in range(1,5)] for k in range(1,5)]), r'Rows: 2, 3, 4, 5; 3, 4, 5, 6; 4, 5, 6, 7; 5, 6, 7, 8', [[a+b for b in range(1,5)] for a in range(1,5)]==[[2,3,4,5],[3,4,5,6],[4,5,6,7],[5,6,7,8]])
P(r'Use the table in Problem 5.\newline (a) Find the probability that the sum is 5.\newline (b) Find the probability that the sum is at least 7.', r'(a) $\frac{4}{16}=\frac14$ (b) $\frac{3}{16}$', pr2(lambda a,b:a+b==5)==Q(1,4) and pr2(lambda a,b:a+b>=7)==Q(3,16))
P(r'Dana comes to school one way each day. $P(\text{bus})=0.35$ and $P(\text{walk})=0.4$. Find $P(\text{bus or walk})$.', r'0.75', Q(35,100)+Q(4,10)==Q(3,4))
P(r'A coin is tossed. A letter is picked at random from A, B, C, D, E. Find the probability of a head and a vowel.', r'$\frac12\times\frac25=\frac15$', Q(1,2)*Q(sum(c in 'AEIOU' for c in 'ABCDE'),5)==Q(1,5))
P(r'Three coins are tossed. Find the probability of three heads.', r'$\frac18$', Q(sum(''.join(p)=='HHH' for p in itertools.product('HT',repeat=3)),8)==Q(1,8))
P(r'Three coins are tossed. Find the probability of at least one tail.', r'$1-\frac18=\frac78$', Q(sum('T' in p for p in itertools.product('HT',repeat=3)),8)==Q(7,8))
M(r'$P(\text{rain on Saturday})=0.4$ and $P(\text{rain on Sunday})=0.3$. The events are independent. Nia wrote: \; $P(\text{rain on both days})=0.4+0.3=0.7$. \; What went wrong? Write the correct answer.', r'``Both\textquotedblright\ means ``and\textquotedblright, so multiply. $0.4\times0.3=0.12$', Q(4,10)*Q(3,10)==Q(12,100))
W(r'A hospital has two generators. They fail with probability 0.05 and 0.04, and they are independent. Find the probability that both fail.', r'0.002', Q(5,100)*Q(4,100)==Q(2,1000))
W(r'In 1866 Gregor Mendel wrote about his pea plants. In one test $\frac14$ of the plants should be short. He grew 1,064 plants, and 277 were short. How many short plants should we expect?', r'266. His 277 is close.', Q(1,4)*1064==266)
X(r'A spinner lands on B 12 times in 40 spins. Estimate $P(\text{B})$.', r'0.3', Q(12,40)==Q(3,10))
X(r'Two coins are tossed. Find the probability of two tails.', r'$\frac14$', Q(1,2)**2==Q(1,4))
X(r'Independent: $P(A)=\frac13$, $P(B)=\frac14$. Find $P(A\text{ and }B)$.', r'$\frac{1}{12}$', Q(1,3)*Q(1,4)==Q(1,12))
