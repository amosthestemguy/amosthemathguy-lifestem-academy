from api import *
# ---- NL: new line under the question, lined up with it.  BIG: larger boxes for the whole sheet (goes in F) ----
NL=r'\par\vspace{8pt}\hangindent=1.9em\hangafter=0\noindent '
BIG=r'\renewcommand{\wbblank}{\raisebox{-5pt}{\fboxsep0pt\fboxrule.6pt\fbox{\rule{0pt}{19pt}\rule{40pt}{0pt}}}}'
D=r'^\circ'
# ---- pictures: black and grey, drawn to scale; u = cm on paper for each unit ----
def tk(s,o=''): return r'\begin{tikzpicture}[font=\small,line join=round,step=1,%s]%s\end{tikzpicture}'%(o,s)
def pc(s,u=1,o=''): return r'\par\vspace{5pt}{\centering '+tk(s,'x=%gcm,y=%gcm,%s'%(u,u,o))+r'\par}'
def si(q,f): return r'\begin{minipage}[c]{.5\linewidth}\raggedright '+q+r'\end{minipage}\hfill\begin{minipage}[c]{.46\linewidth}'+f.replace(r'\vspace{5pt}','',1)+r'\end{minipage}'
CB=r'\renewcommand{\wbblank}{\raisebox{-5pt}{\fboxsep0pt\fboxrule.6pt\fbox{\rule{0pt}{19pt}\rule{25pt}{0pt}}}}'
def sm(q,f): return r'\begin{minipage}[t]{.52\linewidth}\raggedright '+q+r'\strut\end{minipage}\hfill\begin{minipage}[t]{.36\linewidth}\vspace{-6pt}'+f.replace(r'\vspace{5pt}','',1)+r'\end{minipage}'
def poly(pts,g=12,o='thick'): return r'\draw[%s,fill=black!%d] '%(o,g)+'--'.join('(%.4g,%.4g)'%p for p in pts)+'--cycle;'
def nd(x,y,t,a=''): return r'\node[%s] at (%.4g,%.4g) {%s};'%(a,x,y,t)
def ln(x1,y1,x2,y2,o='thick'): return r'\draw[%s] (%.4g,%.4g)--(%.4g,%.4g);'%(o,x1,y1,x2,y2)
def rect(x,y,w,h,g=0,o='thick'): return r'\draw[%s,fill=black!%d] (%.4g,%.4g) rectangle +(%.4g,%.4g);'%(o,g,x,y,w,h)
def tab(cols,rows): return r'\par\vspace{5pt}{\centering\renewcommand{\arraystretch}{1.35}\begin{tabular}{%s}\hline '%cols+r' \\ \hline '.join(' & '.join(map(str,r)) for r in rows)+r' \\ \hline\end{tabular}\par}'
def tally(n):
    s=''
    for i in range(n): b,k=divmod(i,5); s+=ln(b*1.0+k*.17,0,b*1.0+k*.17,.62,'line width=1pt') if k<4 else ln(b*1.0-.12,.08,b*1.0+.63,.54,'line width=1pt')
    return s
def tl(n): return tk(tally(n),'baseline=4pt,x=.8cm,y=.62cm')
CIR=r'\tikz[baseline=-3pt]{\draw[thick,fill=black!30] (0,0) circle (.2);}'
HCIR=r'\tikz[baseline=-3pt]{\draw[thick,fill=black!30] (0,-.2) arc[start angle=270,end angle=90,radius=.2]--cycle;}'
SQR=r'\tikz[baseline=-3pt]{\draw[thick,fill=black!30] (-.17,-.17) rectangle (.17,.17);}'
def bars(names,vals,top,step,u=.95,h=2.6,show=True,ylab=''):
    n=len(names); f=h/top; s=''.join(r'\draw[black!25,very thin] (0,%.3g)--(%.3g,%.3g);'%(v*f,n*u+.15,v*f) for v in range(top+1))
    for v in range(0,top+1,step): s+=r'\draw[black!35,thin] (0,%.3g)--(%.3g,%.3g);\node[left,font=\footnotesize,inner sep=2pt] at (0,%.3g) {%d};'%(v*f,n*u+.15,v*f,v*f,v)
    if show: s+=''.join(rect(i*u+.22,0,u-.32,v*f,30) for i,v in enumerate(vals))
    s+=''.join(nd(i*u+.22+(u-.32)/2,0,a,r'below,font=\footnotesize,text height=1.4ex,text depth=.3ex') for i,a in enumerate(names))
    return pc(s+r'\draw[thick] (0,%.3g)--(0,0)--(%.3g,0);'%(h+.15,n*u+.15))
def graph(xs,ys,xt,yt,xl,yl,w=5,h=2.6,show=True):
    X=lambda v:(v-xt[0])*w/(xt[-1]-xt[0]); Y=lambda v:(v-yt[0])*h/(yt[-1]-yt[0]); s=''
    for v in xt: s+=r'\draw[black!30,thin] (%.4g,0)--(%.4g,%g);\node[below,font=\footnotesize,inner sep=2pt] at (%.4g,0) {%s};'%(X(v),X(v),h,X(v),v)
    for v in yt: s+=r'\draw[black!30,thin] (0,%.4g)--(%g,%.4g);\node[left,font=\footnotesize,inner sep=2pt] at (0,%.4g) {%s};'%(Y(v),w,Y(v),Y(v),v)
    s+=r'\draw[thick] (0,%g)--(0,0)--(%g,0);'%(h,w)+nd(w/2,-.38,xl,r'below,font=\footnotesize,inner sep=1pt')+nd(-.15,h+.2,yl,r'above right,font=\footnotesize,inner sep=1pt')
    if show: s+=r'\draw[line width=1.3pt] '+'--'.join('(%.4g,%.4g)'%(X(a),Y(b)) for a,b in zip(xs,ys))+';'+''.join(r'\fill (%.4g,%.4g) circle (2pt);'%(X(a),Y(b)) for a,b in zip(xs,ys))
    return pc(s)
def pie(parts,r=1.25,x=0): # parts = (degrees, shade, label), clockwise from the top
    s='';a=90
    for d,g,l in parts:
        s+=r'\draw[thick,fill=black!%d] (0,0)--(%g:%g) arc[start angle=%g,end angle=%g,radius=%g]--cycle;\node[font=\footnotesize,align=center] at (%g:%g) {%s};'%(g,a,r,a,a-d,r,a-d/2,r*.62,l); a-=d
    return r'\begin{scope}[shift={(%g,0)}]%s\end{scope}'%(x,s)
def venn(A,B,a,ab,b,out='',u=1): return pc(r'\draw[thick] (-2.7,-1.35) rectangle (2.7,1.6);\fill[black!12] (-.72,-.05) circle (1.12) (.72,-.05) circle (1.12);\begin{scope}\clip (-.72,-.05) circle (1.12);\fill[black!28] (.72,-.05) circle (1.12);\end{scope}\draw[thick] (-.72,-.05) circle (1.12) (.72,-.05) circle (1.12);'+nd(-1.55,1.28,A)+nd(1.55,1.28,B)+nd(-1.15,-.05,a)+nd(0,-.05,ab)+nd(1.15,-.05,b)+nd(2.4,-1.08,out),u)
def vb(): return r'\tikz[baseline=-3pt]{\draw[fill=white] (-.27,-.24) rectangle (.27,.24);}'
med=lambda L:(lambda s,n:s[n//2] if n%2 else Q(s[n//2-1]+s[n//2],2))(sorted(L),len(L))
mode=lambda L:max(set(L),key=L.count)
rng=lambda L:max(L)-min(L)
def balls(b,g,w):
    n=b+g+w; f=[75]*b+[32]*g+[0]*w
    return pc(''.join(r'\draw[thick,fill=black!%d] (%g,%g) circle (.21);'%(c,(i%6)*.55,-(i//6)*.55) for i,c in enumerate(f))+r'\draw[thick,rounded corners=6pt] (-.4,-%g) rectangle (3.15,.4);'%(.4+.55*((n-1)//6)))
def spin(n,sh_,r=1.1): return pc(''.join(r'\draw[thick,fill=black!%d] (0,0)--(%g:%g) arc[start angle=%g,end angle=%g,radius=%g]--cycle;'%(38 if i in sh_ else 0,90-360*i/n,r,90-360*i/n,90-360*(i+1)/n,r) for i in range(n))+r'\draw[line width=1.5pt,-{Stealth}] (0,0)--(68:.75);\fill (0,0) circle (.07);')

T('15-01')
R(r'Tally: every fifth mark goes across. \; Look at the \textbf{key}: one picture can mean many things.')
F(BIG+si(r'Each square means 5 books. How many more books in box B?',tab('|l|l|',[('A',SQR*4),('B',SQR*6)])), [
 (r'\text{A: }4\times5=\blk', r'4 pictures, 5 books each'),
 (r'\text{B: }6\times5=\blk', r'6 pictures, 5 books each'),
 (r'\text{B}-\text{A}=\blk', r'How many more')], ['20','30','10'])
P(r'Write the number.'+NL+tl(12)+r'\quad\blk'+NL+tl(19)+r'\quad\blk', r'12; 19', 2*5+2==12 and 3*5+4==19)
P(r'Draw the tally marks.'+tab('|c|p{4cm}|',[('7',r'\rule{0pt}{16pt}'),('16',r'\rule{0pt}{16pt}')]), r'7: one bundle of five and 2. 16: three bundles and 1', divmod(7,5)==(1,2) and divmod(16,5)==(3,1))
L1='goat cow goat hen goat hen cow goat hen goat'.split()
P(r'Count the animals. Finish the table.'+NL+r'goat, cow, goat, hen, goat, hen, cow, goat, hen, goat'+tab('|l|p{2.2cm}|c|',[('goat','',r'\blk'),('cow','',r'\blk'),('hen','',r'\blk')]), r'goat 5, cow 2, hen 3', (L1.count('goat'),L1.count('cow'),L1.count('hen'))==(5,2,3))
P(r'Each circle means 4 eggs.'+tab('|l|l|',[('Monday',CIR*2+HCIR),('Tuesday',CIR*3)])+NL+r'Monday \blk'+NL+r'Tuesday \blk', r'10; 12', Q(5,2)*4==10 and 3*4==12)
P(r'How many children like yam? How many more like rice than beans?'+bars(['rice','yam','beans'],[8,5,3],8,2,1.3,2.4), r'5; 5 more', 8-3==5)
P(r'Draw the bars. Mon 6, Tue 9, Wed 4.'+bars(['Mon','Tue','Wed'],[],10,2,1.3,3,False), r'Bars reach 6, 9 and 4.', 'hand: a drawing')
P(r'Tolu counts 6 cars, 9 buses and 5 bikes. How many in all?', r'20', 6+9+5==20)
P(r'10 out of 25 children walk to school. What percentage is that?', r'40\%', Q(10,25)*100==40)
M(r'One picture means 3 cups. There are 5 pictures. Rita says that is 5 cups. What went wrong? Write the correct answer.', r'Rita did not use the key. $5\times3=15$ cups', 5*3==15)
W(sm(r'A nurse tallies malaria tests. How many more people had no malaria?',tab('|l|l|',[('malaria',tl(11)),('no malaria',tl(18))])), r'$18-11=7$', 18-11==7)
X(r'One picture means 4 books. A row shows 9 pictures. How many books?', r'36', 9*4==36)
X(r'Draw tally marks for 17. How many full bundles of five?', r'3 bundles, and 2 more marks', divmod(17,5)==(3,2))
X(r'6 out of 20 eggs are cracked. What percentage is that?', r'30\%', Q(6,20)*100==30)

T('15-02')
R(r'Block diagram: one square means one thing. \; Two-way table: rows go across, columns go down. Totals go at the edge.')
F(BIG+si(r'Fill in the totals of this table.',tab('|l|c|c|c|',[('','art','music','total'),('boys','14','10',r'$a$'),('girls','11','9',r'$b$'),('total','25','19',r'$c$')])), [
 (r'a=14+\blk=24', r'Add across.'),
 (r'b=\blk+9=\blk', r'Add across again.'),
 (r'c=24+20=\blk', r'Check: $25+19$ is the same.')], ['10','11','20','44'])
def block(names,vals,h,fill=True): return pc(r'\draw[black!45,thin] (0,0) grid[xstep=1,ystep=1] (%d,%d);'%(len(names),h)+(''.join(rect(i,j,1,1,28,'thin') for i,v in enumerate(vals) for j in range(v)) if fill else '')+r'\draw[thick] (0,0)--(%d,0);'%len(names)+''.join(nd(i+.5,0,a,r'below,font=\footnotesize,text height=1.4ex,text depth=.3ex') for i,a in enumerate(names)),.42,'x=1.25cm')
P(r'One block is one farmer.'+block(['maize','yam','rice'],[5,3,6],6)+NL+r'farmers: \blk'+NL+r'fraction that grow rice: \blk', r'14; $\frac{6}{14}=\frac37$', 5+3+6==14 and Q(6,14)==Q(3,7))
P(r'Shade the blocks.'+NL+r'goats 4, sheep 2, cows 5'+block(['goats','sheep','cows'],[],6,False), r'Columns 4, 2 and 5 blocks high', 'hand: a drawing')
P(r'A diagram has 22 blocks. Three columns have 6, 7 and 4. How many blocks are in the last column?', r'5', 22-6-7-4==5)
P(r'Fill in the totals.'+tab('|l|c|c|c|',[('','bus','walk','total'),('boys','8','12',r'\blk'),('girls','7','13',r'\blk'),('total',r'\blk',r'\blk',r'\blk')]), r'boys 20, girls 20; bus 15, walk 25; all 40', (8+12,7+13,8+7,12+13,40)==(20,20,15,25,40))
P(r'Use the table in problem 4. What fraction of the children go by bus?', r'$\frac{15}{40}=\frac38$', Q(15,40)==Q(3,8))
P(r'Write the missing numbers.'+tab('|l|c|c|c|',[('','tea','milk','total'),('men','9',r'\blk','16'),('women',r'\blk','8','20'),('total','21',r'\blk','36')]), r'men, milk 7; women, tea 12; milk total 15', 16-9==7 and 20-8==12 and 7+8==15 and 21+15==36 and 9+12==21)
P(r'A class has 28 children. 15 are girls. 9 girls and 5 boys wear glasses. How many boys do not wear glasses?', r'$28-15=13$ boys; $13-5=8$', 28-15-5==8)
P(r'Look at this table.'+tab('|l|c|c|',[('','swims','cannot swim'),('Primary 3','6','14'),('Primary 4','11','9')])+NL+r'How many children cannot swim? \blk', r'23', 14+9==23)
M(sm(r'What fraction of the \textbf{girls} like art? Musa wrote $\frac{6}{20}$. What went wrong? Write the correct answer.',tab('|l|c|c|c|',[('','art','music','total'),('boys','5','5','10'),('girls','6','4','10'),('total','11','9','20')])), r'Musa divided by all the children. There are 10 girls: $\frac{6}{10}=\frac35$', Q(6,10)==Q(3,5) and 5+5+6+4==20)
W(r'60 people come to a clinic. 20 adults and 18 children get a vaccine. How many people do not get one?', r'22', 60-20-18==22)
X(r'18 blocks are in 3 columns. Two columns have 7 and 5. How many in the third?', r'6', 18-7-5==6)
X(r'A class has 30 children. 16 are boys. How many are girls?', r'14', 30-16==14)
X(r'Two row totals are 15 and 20. One column total is 12. Find the other.', r'23', 15+20-12==23)

T('15-03')
R(r'Line up: it rises. Line down: it falls. Flat line: no change. \; A steeper line means a faster change.')
F(BIG+si(r'When does the temperature rise most?',graph([8,10,12,14],[22,26,32,30],[8,10,12,14],[20,24,28,32],'hour','$^\\circ$C',3.6,1.9)), [
 (r'26-22=\blk', r'From 8 to 10'),
 (r'32-26=\blk', r'From 10 to 12'),
 (r'30-32=\blk', r'From 12 to 14. It falls.'),
 (r'\text{Most from }\blk\text{ to }\blk', r'The steepest line up')], ['4','6','$-2$','10','12'])
G2=graph([1,2,3,4,5],[10,15,25,20,30],[1,2,3,4,5],[0,10,20,30],'week','cars sold',4.6,2.3)
P(r'Read the graph.'+G2+NL+r'cars in week 3: \blk'+NL+r'falls: week \blk\ to \blk', r'25; from week 3 to week 4', [i+1 for i in range(4) if [10,15,25,20,30][i+1]<[10,15,25,20,30][i]]==[3])
P(r'Draw the line graph. A plant is 3, 5, 8 and 10 cm tall in weeks 1, 2, 3 and 4.'+graph([],[],[0,1,2,3,4],[0,2,4,6,8,10],'week','cm',4.4,2.6,False), r'Points (1, 3), (2, 5), (3, 8), (4, 10), joined with straight lines', 'hand: a drawing')
P(r'A tank has 30 litres at 9:00 and 50 litres at 10:00. It fills at one speed. How much is in it at 9:30?', r'40 litres', Q(30+50,2)==40)
P(r'A candle is 20 cm tall. It loses 3 cm each hour. How tall is it after 4 hours?', r'8 cm', 20-3*4==8)
P(r'Bola walks to a farm and back. The graph shows how far Bola is from home.'+graph([0,30,50,80],[0,3,3,0],[0,10,20,30,40,50,60,70,80],[0,1,2,3],'minutes','km',5.4,1.8)+NL+r'How far is the farm? \blk\ km'+NL+r'How long is the rest? \blk\ min', r'3 km; $50-30=20$ minutes', 50-30==20)
P(r'Look at problem 5. Bola takes 30 minutes to walk 3 km. How fast is that in km each hour?', r'6 km each hour', 3*Q(60,30)==6)
P(r'Which is best? Write L for line graph or B for bar chart.'+NL+r'(a) the height of a baby each month \blk'+NL+r'(b) the pets of five friends \blk', r'(a) L (it changes with time) (b) B', 'hand: choose the chart')
P(r'A line graph shows 12, 18, 15, 25. Which step is the biggest rise? How big is it?', r'From 15 to 25. It is 10.', max(18-12,15-18,25-15)==10)
M(r'A graph shows how far Seun is from home. The line is flat for 10 minutes. Musa says Seun walks on a flat road. What went wrong?', r'Flat means the distance does not change. Seun has stopped.', 'hand: meaning of a flat line')
wt=[Q(4),Q('5.2'),Q(6),Q('6.5')]
W(r'A baby weighs 4 kg, 5.2 kg, 6 kg and 6.5 kg in months 0, 1, 2 and 3. In which month does the baby gain most? How much?', r'In the first month: 1.2 kg', [b-a for a,b in zip(wt,wt[1:])].index(max(b-a for a,b in zip(wt,wt[1:])))==0 and wt[1]-wt[0]==Q('1.2'))
W(r'A phone starts at 100\%. It loses 8\% each hour. What does it show after 5 hours?', r'60\%', 100-8*5==60)
X(r'A tank has 10 litres. It gains 4 litres a minute. How much after 5 minutes?', r'30 litres', 10+4*5==30)
X(r'A line on a graph goes down. Is the number growing or shrinking?', r'shrinking', 'hand: meaning of the line')
X(r'A plant is 9 cm, then 13 cm, then 15 cm tall. What is the biggest rise?', r'4 cm', max(13-9,15-13)==4)

T('15-04')
R(r'The whole circle is $360^\circ$ and all the people. \; Fraction of the people = fraction of the circle.')
F(BIG+r'20 children vote. 7 choose yam. How big is the yam slice?', [
 (r'360\div20=\blk', r'Degrees for one child'),
 (r'7\times\blk=\blk', r'Degrees for 7 children'),
 (r'\text{yam slice}=\blk\,{}^\circ', r'Draw it with a protractor.')], ['18','18','126','126'])
P(r'48 people choose a drink.'+pc(pie([(180,14,'tea'),(90,34,'milk'),(90,0,'juice')],1.15))+NL+r'tea \blk\quad milk \blk', r'24; 12', 48*Q(180,360)==24 and 48*Q(90,360)==12)
P(r'What fraction of the circle is each slice?'+NL+r'$90^\circ$ \blk'+NL+r'$120^\circ$ \blk'+NL+r'$30^\circ$ \blk', r'$\frac14$; $\frac13$; $\frac1{12}$', [Q(a,360) for a in(90,120,30)]==[Q(1,4),Q(1,3),Q(1,12)])
P(r'Find $x$.'+pc(pie([(110,14,r'$110^\circ$'),(95,30,r'$95^\circ$'),(85,6,r'$85^\circ$'),(70,20,'$x$')],1.2)), r'$70^\circ$', 360-110-95-85==70)
P(r'54 people are asked. The slice for \textbf{bus} is $80^\circ$. How many people take the bus?', r'12', 54*Q(80,360)==12)
P(r'12 friends: 6 football, 4 running, 2 swimming. Each mark on the circle is for one friend. Draw the pie chart.'+pc(r'\draw[thick] (0,0) circle (1.35);\fill (0,0) circle (.05);'+''.join(r'\draw[thin] (%d:1.2)--(%d:1.35);'%(30*i,30*i) for i in range(12))), r'Slices of 6, 4 and 2 marks: $180^\circ$, $120^\circ$, $60^\circ$', [30*k for k in(6,4,2)]==[180,120,60] and 6+4+2==12)
P(r'15 out of 45 shops sell bread. How big is the bread slice?', r'$120^\circ$', Q(15,45)*360==120)
P(r'A slice of $40^\circ$ is 8 people. How many people in all?', r'$360\div40=9$; $9\times8=72$', Q(360,40)*8==72)
P(r'Change to degrees.'+NL+r'10\% \blk$\,^\circ$'+NL+r'45\% \blk$\,^\circ$', r'$36^\circ$; $162^\circ$', Q(10,100)*360==36 and Q(45,100)*360==162)
M(r'36 people are asked. The slice for \textbf{yes} is $90^\circ$. Efe says 90 people said yes. What went wrong? Write the correct answer.', r'$90^\circ$ is an angle, not people. $\frac{90}{360}=\frac14$, and $\frac14$ of 36 is 9.', 36*Q(90,360)==9)
W(r'Ada sleeps 9 hours and is at school 6 hours each day. How big are these two slices of a 24-hour pie chart?', r'sleep $135^\circ$; school $90^\circ$', Q(9,24)*360==135 and Q(6,24)*360==90)
W(r'A family spends \naira90,000. The slice for food is $160^\circ$. How much is spent on food?', r'\naira40,000', 90000*Q(160,360)==40000)
X(r'Three slices of a pie chart are $100^\circ$, $150^\circ$, $60^\circ$. Find the last.', r'$50^\circ$', 360-310==50)
X(r'5 out of 30 children choose maths. How many degrees is the slice?', r'$60^\circ$', Q(5,30)*360==60)
X(r'A slice is $36^\circ$. What percentage of the circle is it?', r'10\%', Q(36,360)*100==10)

def towers(v): return pc(''.join(rect(i*1.3,j,1,1,24,'thin') for i,k in enumerate(v) for j in range(k))+r'\draw[thick] (-.3,0)--(%g,0);'%(1.3*len(v)),.4,'x=.62cm')
T('15-05')
R(r'Mean = total $\div$ how many. Share the total out equally. \; Total = mean $\times$ how many.')
F(BIG+r'Find the mean of 6, 9, 2, 7.', [
 (r'6+9+2+7=\blk', r'Find the total.'),
 (r'\text{There are }\blk\text{ numbers}', r'Count them.'),
 (r'\blk\div4=\blk', r'Share equally.')], ['24','4','24','6'])
P(r'Make the towers level. How high is each?'+towers([2,5,8]), r'5', Q(2+5+8,3)==5)
P(r'Find the mean of 8, 12, 10, 6.', r'9', Q(36,4)==9 and 8+12+10+6==36)
P(r'Find the mean of 9, 0, 3, 8, 5. Count the zero too.', r'5', Q(9+0+3+8+5,5)==5)
P(r'Find the mean of 1.4, 2.6 and 2.', r'2', (Q('1.4')+Q('2.6')+2)/3==2)
P(r'The mean of 8 numbers is 7. Find the total.', r'56', 7*8==56)
P(r'The mean of 6, 10 and $x$ is 9. Find $x$.', r'$27-16=11$', 9*3-6-10==11)
P(r'Four friends have a mean of 8 books. A fifth friend has 13 books. Find the new mean.', r'$(32+13)\div5=9$', Q(4*8+13,5)==9)
P(r'A team plays 10 games. Find the mean number of goals.'+tab('|l|c|c|c|c|',[('goals','0','1','2','3'),('games','3','4','2','1')]), r'$(0+4+4+3)\div10=1.1$', 3+4+2+1==10 and Q(0*3+1*4+2*2+3*1,10)==Q('1.1'))
M(r'Find the mean of 4, 0, 8. Joy wrote $12\div2=6$. What went wrong? Write the correct answer.', r'Joy did not count the zero. There are 3 numbers. $12\div3=4$', Q(4+0+8,3)==4)
W(r'Rain falls on five days: 12 mm, 0 mm, 20 mm, 8 mm, 10 mm. Find the mean.', r'10 mm', Q(12+0+20+8+10,5)==10)
W(r'A nurse counts a heartbeat three times: 84, 90 and 87. Find the mean.', r'87', Q(84+90+87,3)==87)
X(r'Find the mean of 7, 11 and 12.', r'10', Q(7+11+12,3)==10)
X(r'The mean of 5 numbers is 14. Find their total.', r'70', 14*5==70)
X(r'The mean of 3, 9 and $x$ is 8. Find $x$.', r'12', 24-12==12)

T('15-06')
R(r'Median: put in order, take the middle. \; Mode: the one you see most. \; Range: biggest take away smallest.')
A1=[11,4,8,15,6]
F(BIG+r'Find the median and the range of 11, 4, 8, 15, 6.', [
 (r'4,\ \blk,\ 8,\ \blk,\ 15', r'Put them in order first.'),
 (r'\text{median}=\blk', r'The middle one. Two on each side'),
 (r'\text{range}=15-4=\blk', r'Biggest take away smallest')], ['6','11','8','11'])
P(r'Find the median of 12, 5, 9, 3, 10.'+NL+r'order: \blkl', r'3, 5, 9, 10, 12; median 9', med([12,5,9,3,10])==9)
P(r'Find the mode of 3, 7, 5, 7, 2, 7, 5.', r'7', mode([3,7,5,7,2,7,5])==7)
P(r'Find the range of 22, 35, 28, 31.', r'13', rng([22,35,28,31])==13)
P(r'Find the median of 4, 11, 7, 2, 9, 14. Two numbers are in the middle.', r'$(7+9)\div2=8$', med([4,11,7,2,9,14])==8)
B1=[1,3,3,6,12]
P(r'Find all four for 1, 3, 3, 6, 12.'+NL+r'mean \blk\quad median \blk'+NL+r'mode \blk\quad range \blk', r'5; 3; 3; 11', Q(sum(B1),5)==5 and med(B1)==3 and mode(B1)==3 and rng(B1)==11)
P(r'The chart shows ages in a club.'+bars(['8','9','10','11'],[3,5,4,2],6,2,1,2.3)+NL+r'mode \blk\quad range \blk', r'9; 3', mode([8]*3+[9]*5+[10]*4+[11]*2)==9 and 11-8==3)
P(r'The biggest number is 40. The range is 17. Find the smallest number.', r'23', 40-17==23)
P(r'One number is far from the rest. Circle it: 15, 17, 16, 62, 14.', r'62', max([15,17,16,62,14],key=lambda v:abs(v-med([15,17,16,62,14])))==62)
M(r'Find the median of 8, 3, 10, 1, 6. Chidi took the middle one, 10. What went wrong? Write the correct answer.', r'Chidi did not put them in order. 1, 3, 6, 8, 10: the median is 6.', med([8,3,10,1,6])==6)
W(r'A shop sells shoes in sizes 38, 40, 41, 40, 39, 40, 42. Which size should it buy most? Is that the mode or the median?', r'Size 40. It is the mode.', mode([38,40,41,40,39,40,42])==40)
W(r'Five stalls sell a basket of tomatoes for \naira500, \naira550, \naira500, \naira600 and \naira5,000. Find the median price.', r'\naira550. The \naira5,000 price does not change it.', med([500,550,500,600,5000])==550)
X(r'Find the median of 13, 6, 9, 2, 11.', r'9', med([13,6,9,2,11])==9)
X(r'Find the range of 57, 19, 44, 37.', r'38', rng([57,19,44,37])==38)
X(r'Find the mode of 5, 8, 2, 8, 9, 8.', r'8', mode([5,8,2,8,9,8])==8)

T('15-07')
R(r'Chance = ways you want $\div$ all the ways. \; 0 means impossible. 1 means certain. \; Chance of \textbf{not} = $1-$ chance.')
F(BIG+si(r'A bag has black, grey and white balls. You take one without looking. Find the chance of grey.',balls(4,3,5)), [
 (r'4+3+5=\blk', r'All the balls'),
 (r'\text{grey balls}=\blk', r'The ones you want'),
 (r'\text{chance}=\dfrac{3}{12}=\dfrac{1}{\blk}', r'Grey over all. Then simplify.')], ['12','3','4'])
P(r'Write I for impossible, E for even chance or C for certain.'+NL+r'\blk\ Friday comes after Thursday.'+NL+r'\blk\ A goat reads a book.'+NL+r'\blk\ A new baby is a girl.', r'C; I; E', 'hand: everyday chances')
P(r'You take one ball. Find each chance.'+balls(5,0,3)+NL+r'black \blk\quad white \blk', r'$\frac58$; $\frac38$', Q(5,8)+Q(3,8)==1)
P(r'Mark each chance on the line.'+NL+r'A = $\frac12$, \; B = $\frac14$, \; C = 1'+pc(r'\draw[thick] (0,0)--(8,0);'+''.join(ln(i,-.25 if i%4==0 else -.15,i,.25 if i%4==0 else .15) for i in range(9))+nd(0,-.3,'0','below')+nd(8,-.3,'1','below'),.72), r'B at mark 2, A at mark 4, C at mark 8 (of 8)', Q(1,4)*8==2 and Q(1,2)*8==4)
P(r'You drop a seed on a square without looking. Shade squares so the chance of a shaded one is $\frac25$.'+pc(r'\draw[thick] (0,0) grid (5,2);',.75), r'Shade any 4 squares.', Q(2,5)*10==4)
P(r'You take one letter of the word KADUNA. Find the chance of A.', r'$\frac26=\frac13$', Q('KADUNA'.count('A'),6)==Q(1,3))
P(r'The arrow spins. Find each chance.'+spin(8,[0,3,5])+NL+r'grey \blk\quad white \blk', r'$\frac38$; $\frac58$', Q(3,8)+Q(5,8)==1)
P(r'Balls are numbered 1 to 12. You take one. Find the chance that it is in the 4 times table.', r'4, 8, 12: $\frac3{12}=\frac14$', Q(sum(k%4==0 for k in range(1,13)),12)==Q(1,4))
P(r'A box has 40 pens. The chance of a black pen is $\frac38$. How many pens are black?', r'15', 40*Q(3,8)==15)
M(r'A bag has 2 black balls and 3 white balls. Idris says the chance of black is $\frac23$. What went wrong? Write the correct answer.', r'Idris divided by the white balls, not by all 5. The chance is $\frac25$.', Q(2,2+3)==Q(2,5))
W(r'The chance of rain today is $\frac7{10}$. What is the chance of no rain?', r'$\frac3{10}$', 1-Q(7,10)==Q(3,10))
W(r'In a factory, 1 bulb in every 50 is bad. How many bad bulbs do you expect in 400?', r'8', 400*Q(1,50)==8)
X(r'A bag has 3 black and 4 white balls. Find the chance of white.', r'$\frac47$', Q(4,3+4)==Q(4,7))
X(r'The chance of rain is $\frac49$. Find the chance of no rain.', r'$\frac59$', 1-Q(4,9)==Q(5,9))
X(r'You take one letter of PENCIL. Find the chance of E.', r'$\frac16$', Q('PENCIL'.count('E'),6)==Q(1,6))

T('15-08')
R(r'Venn diagram: fill the middle (both) first. \; Then take away. \; Count what is outside too.')
F(BIG+si(r'A class has 28 children. 15 like maths, 17 like science and 6 like both. Fill in the diagram.',venn('maths','science','','','','',.85)), [
 (r'\text{maths only}=15-6=\blk', r'Put 6 in the middle first.'),
 (r'\text{science only}=17-6=\blk', r'Take away the 6 again.'),
 (r'9+6+11=\blk', r'All inside the circles'),
 (r'28-26=\blk', r'These go outside.')], ['9','11','26','2'])
P(r'Read the diagram.'+venn('drum','flute','6','2','5','4',.85)+NL+r'both \blk\quad drum only \blk'+NL+r'all children \blk', r'2; 6; 17', 6+2+5+4==17)
E1=[k for k in range(1,11) if k%2==0]; E2=[k for k in range(1,11) if k>5]
P(r'Write the numbers 1 to 10 in the right places.'+venn('even','more than 5','','','','',1.12), r'even only 2, 4; both 6, 8, 10; more than 5 only 7, 9; outside 1, 3, 5', set(E1)&set(E2)=={6,8,10} and set(E1)-set(E2)=={2,4} and set(E2)-set(E1)=={7,9})
P(r'25 people: 14 eat rice, 10 eat beans, 4 eat both. How many eat neither?', r'$14+10-4=20$; $25-20=5$', 25-(14+10-4)==5)
P(r'30 people all speak Hausa or English. 22 speak Hausa. 18 speak English. How many speak both?', r'$22+18-30=10$', 22+18-30==10)
P(r'A bag has 3 black, 2 grey and 4 white balls. Find the chance of black \textbf{or} grey.', r'$\frac39+\frac29=\frac59$', Q(3,9)+Q(2,9)==Q(5,9))
P(r'Pick one shirt and one pair of shorts. Write all six ways.'+NL+r'shirts A, B; \; shorts 1, 2, 3'+NL+r'A1, A2,'+NL+r'\blk, \blk, \blk, \blk'+NL+r'chance of A1: \blk', r'A3, B1, B2, B3; $\frac16$', len(list(itertools.product('AB','123')))==6)
P(r'Two baskets have mangoes. $\frac13$ are ripe in one. $\frac14$ are ripe in the other. Take one from each. Find the chance that both are ripe.', r'$\frac13\times\frac14=\frac1{12}$', Q(1,3)*Q(1,4)==Q(1,12))
P(r'A bag has 1 black ball and 2 white balls. Take one. Put it back. Take one again. Find the chance of black both times.', r'$\frac13\times\frac13=\frac19$', Q(1,3)**2==Q(1,9))
M(sm(r'12 play football. 9 play tennis. 4 of them play both. Bisi filled in this diagram. What went wrong? Write the correct numbers.',venn('football','tennis','12','4','9','',.75)), r'Bisi counted the 4 twice. Football only is $12-4=8$. Tennis only is $9-4=5$. Both is 4.', 12-4==8 and 9-4==5)
W(r'A clinic sees 40 patients. 23 cough, 18 have a fever and 10 have both. How many have neither?', r'$23+18-10=31$; $40-31=9$', 40-(23+18-10)==9)
X(r'10 people drink tea. 7 drink milk. 3 of them drink both. How many drink only tea?', r'7', 10-3==7)
X(r'You have 4 shirts and 2 caps. How many ways can you pick one of each?', r'8', 4*2==8)
X(r'Two chances are $\frac12$ and $\frac15$. Multiply them.', r'$\frac1{10}$', Q(1,2)*Q(1,5)==Q(1,10))
