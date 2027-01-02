from api import *
import datetime
# ---- NL: new line under the question, lined up with it.  BIG: larger boxes for the whole sheet (goes in F) ----
NL=r'\par\vspace{8pt}\hangindent=1.9em\hangafter=0\noindent '
BIG=r'\renewcommand{\wbblank}{\raisebox{-5pt}{\fboxsep0pt\fboxrule.6pt\fbox{\rule{0pt}{19pt}\rule{40pt}{0pt}}}}'
# ---- pictures: black and grey, drawn to scale ----
def tk(s,o=''): return r'\begin{tikzpicture}[font=\small,line join=round,%s]%s\end{tikzpicture}'%(o,s)
def pc(s,o=''): return r'\par\vspace{5pt}{\centering '+tk(s,o)+r'\par}'
def ruler(n,a=None,b=None):
    s=r'\draw[fill=black!6] (-.2,0) rectangle (%g,.85);'%(n+.3)
    for m in range(n*10+1): s+=r'\draw[line width=%s] (%g,.85)--++(0,-%s);'%(('.7pt',m/10,'.34') if m%10==0 else ('.25pt',m/10,'.24' if m%5==0 else '.14'))
    for m in range(n+1): s+=r'\node at (%d,.27) {%d};'%(m,m)
    if a is not None: s+=r'\draw[fill=black!45] (%g,.98) rectangle (%g,1.25);'%(a,b)
    return s
def dial(top,step,v):
    k=top//step; s=r'\draw[thick] (0,0) circle (1.45);'
    for i in range(1,k+1): s+=r'\draw[thick] (%g:1.45)--(%g:1.25);\node[font=\scriptsize] at (%g:1.0) {%d};'%((90-360*i/k,)*3+(i*step%top,))
    return s+r'\draw[line width=1.8pt,-{Stealth}] (0,0)--(%g:.72);\fill (0,0) circle (.07);\node at (0,-.42) {g};'%(90-360*v/top)
def jug(top,step,v):
    s=r'\fill[black!28] (0,0) rectangle (1.7,%g);\draw[thick] (-.08,2.55)--(0,2.45)--(0,0)--(1.7,0)--(1.7,2.55);'%(2.4*v/top)
    for i in range(1,top//step+1): s+=r'\draw (1.7,%g)--++(-.3,0);\node[right] at (1.72,%g) {%s mL};'%(2.4*i*step/top,2.4*i*step/top,f'{i*step:,}'.replace(',','{,}'))
    return s
def therm(top,v=None):
    y=.075; s=''
    if v is not None: s+=r'\fill[black!55] (-.13,-.3) rectangle (.13,%g);'%(v*y)
    s+=r'\draw[thick,fill=black!55] (0,-.42) circle (.27);\fill[black!55] (-.125,-.3) rectangle (.125,%g);\draw[thick] (-.13,-.18)--(-.13,%g) arc(180:0:.13)--(.13,-.18);'%((v or 0)*y,top*y+.12)
    for t in range(0,top+1,2): s+=r'\draw (.13,%g)--++(%g,0);'%(t*y,.3 if t%10==0 else .15)+(r'\node[right] at (.43,%g) {%d};'%(t*y,t) if t%10==0 else '')
    return s+r'\node[right] at (.95,%g) {$^\circ$C};'%(top*y)
def clk(h=None,m=0,r=1.2):
    s=r'\draw[very thick] (0,0) circle (%g);'%r
    for k in range(1,13): s+=r'\node[font=\sffamily\scriptsize\bfseries] at (%g:%g) {%d};'%(90-30*k,r*.79,k)
    for k in range(60): s+=r'\draw[very thin] (%g:%g)--(%g:%g);'%(6*k,r*(.9 if k%5==0 else .95),6*k,r)
    if h is not None: s+=r'\draw[line width=3pt,line cap=round] (0,0)--(%g:%g);\draw[line width=1.2pt,line cap=round] (0,0)--(%g:%g);'%(90-30*h-m/2,r*.42,90-6*m,r*.66)
    return s+r'\fill (0,0) circle (.06);'
def clks(L): return r'\par\vspace{5pt}{\centering '+r'\qquad '.join(tk(clk(*a)) for a in L)+r'\par}'
def tline(start,L,labels=True):
    s=r'\draw[thick] (0,.12)--(0,-.12) node[below] {%s};'%start; x0=0
    for l,t,e in L:
        s+=r'\draw[thick] (%g,0)--(%g,0);\draw[-{Stealth}] (%g,.15) to[bend left=40] node[midway,above] {%s} (%g,.15);\draw[thick] (%g,.12)--(%g,-.12) node[below] {%s};'%(x0,x0+l,x0,t,x0+l,x0+l,x0+l,e); x0+=l
    return s
def nl(a,b,w=.55): return ''.join(r'\draw (%g,.1)--(%g,-.1) node[below,font=\scriptsize] {$%d$};'%((i-a)*w,(i-a)*w,i) for i in range(a,b+1))+r'\draw[thick,<->,>=Stealth] (-.35,0)--(%g,0);'%((b-a)*w+.35)
def mins(a,b):
    "minutes from a to b, 24-hour clock, next day if b is earlier"
    f=lambda t:int(t.split(':')[0])*60+int(t.split(':')[1]); return (f(b)-f(a))%1440
MM,CM,MT,KM=1,10,1000,1000000   # millimeters in each unit

T('12-01')
R(r'1 cm = 10 mm. \; 1 m = 100 cm. \; 1 km = 1,000 m. \; Big unit to small unit: \textbf{multiply}. Small unit to big unit: \textbf{divide}.')
F(BIG+r'Change 4 m 26 cm to centimeters.', [
 (r'4\times 100=\blk', r'Change the meters first.'),
 (r'\blk+26=\blk', r'Add the extra centimeters.'),
 (r'4\text{ m }26\text{ cm}=\blk\text{ cm}', r'Write the answer.')], ['400','400','426','426'])
P(r'How long is the grey pencil?'+pc(ruler(7,1,6))+NL+r'\blk\ cm', r'5 cm', 6-1==5)
P(r'How long is the grey strip in mm?'+pc(ruler(7,0,5.3))+NL+r'\blk\ mm', r'53 mm', Q(53,10)*CM==53*MM)
P(r'Use your ruler. Start at the dot. Draw a line 6 cm 4 mm long.'+pc(r'\fill (0,0) circle (.07);\path (0,-.5) rectangle (7,.5);'), r'A straight line 6.4 cm (64 mm) long', 6*CM+4*MM==64)
P(r'Write mm, cm, m or km.'+NL+r'(a) a coin is 2 \blk\ thick'+NL+r'(b) a tree is 9 \blk\ high'+NL+r'(c) a road is 130 \blk\ long', r'(a) mm (b) m (c) km', 'hand: sensible units')
P(r'Fill in the boxes.'+NL+r'8 cm = \blk\ mm'+NL+r'6 m = \blk\ cm'+NL+r'3 km = \blk\ m', r'80; 600; 3,000', 8*CM==80*MM and 6*MT==600*CM and 3*KM==3000*MT)
P(r'Fill in the boxes.'+NL+r'90 mm = \blk\ cm'+NL+r'400 cm = \blk\ m'+NL+r'4,500 m = \blk\ km', r'9; 4; 4.5', 90*MM==9*CM and 400*CM==4*MT and 4500*MT==Q(9,2)*KM)
P(r'5 m 7 cm = \blk\ cm', r'507 cm', 5*MT+7*CM==507*CM)
P(r'Which is longer, 2 m or 190 cm? By how much?', r'2 m, by 10 cm', 2*MT-190*CM==10*CM)
M(r'Chidi wrote: \; 3 m 5 cm = 35 cm. \; What went wrong? Write the correct answer.', r'3 m is 300 cm, not 30 cm. $300+5=305$ cm', 3*MT+5*CM==305*CM and 3*MT+5*CM!=35*CM)
W(r'A carpenter cuts a 3 m plank into shelves 40 cm long. How many shelves? How much wood is left?', r'7 shelves; 20 cm left', divmod(3*MT,40*CM)==(7,20*CM))
W(r'A nurse measures Ada. Last year: 1 m 18 cm. This year: 1 m 24 cm. How many cm did Ada grow?', r'6 cm', (MT+24*CM)-(MT+18*CM)==6*CM)
X(r'Change 7 m to centimeters.', r'700 cm', 7*MT==700*CM)
X(r'Change 60 mm to centimeters.', r'6 cm', 60*MM==6*CM)
X(r'Change 2 m 9 cm to centimeters.', r'209 cm', 2*MT+9*CM==209*CM)

T('12-02')
R(r'1 kg = 1,000 g. \; 1 L = 1,000 mL. \; Big unit to small unit: \textbf{multiply}. Small unit to big unit: \textbf{divide}.')
F(BIG+r'A bag of beans is 3 kg 40 g. Write it in grams.', [
 (r'3\times 1{,}000=\blk', r'Change the kilograms first.'),
 (r'\blk+40=\blk', r'Add the extra grams.'),
 (r'\text{mass}=\blk\text{ g}', r'Write the answer.')], ['3,000','3,000','3,040','3,040'])
P(r'Read the scale.'+pc(dial(1000,100,600))+NL+r'\blk\ g', r'600 g', 1000//10*6==600)
P(r'How much water is in the jug?'+pc(jug(1000,200,600))+NL+r'\blk\ mL', r'600 mL', 1000//5*3==600)
P(r'Read the thermometer. Each small mark is 2 degrees.'+pc(therm(40,18))+NL+r'\blk\,$^\circ$C', r'18\,$^\circ$C', 10+4*2==18)
P(r'Shade the thermometer to show 32\,$^\circ$C.'+pc(therm(40)), r'Shade up to 1 small mark above 30', 30+1*2==32)
P(r'Fill in the boxes.'+NL+r'4 kg = \blk\ g'+NL+r'6 L = \blk\ mL', r'4,000; 6,000', 4*1000==4000 and 6*1000==6000)
P(r'Fill in the boxes.'+NL+r'9,000 g = \blk\ kg'+NL+r'3,500 mL = \blk\ L', r'9; 3.5', Q(9000,1000)==9 and Q(3500,1000)==Q(7,2))
P(r'2 L 75 mL = \blk\ mL', r'2,075 mL', 2*1000+75==2075)
P(r'It is 4\,$^\circ$C. It falls 6 degrees. Draw the jump. What is it now?'+pc(nl(-4,6)), r'$-2$\,$^\circ$C', 4-6==-2)
M(r'Musa wrote: \; 2 kg + 500 g = 502 g. \; What went wrong? Write the correct answer.', r'The units are different. 2 kg is 2,000 g. $2{,}000+500=2{,}500$ g', 2*1000+500==2500!=502)
W(r'A nurse mixes a health drink in 1~L of clean water. A cup holds 200~mL. How many cups?', r'5 cups', Q(1000,200)==5)
W(r'A shop has a 50 kg bag of rice. It fills packs of 2 kg. How many packs?', r'25 packs', Q(50,2)==25)
X(r'Change 6 kg to grams.', r'6,000 g', 6*1000==6000)
X(r'Change 4,000 mL to liters.', r'4 L', Q(4000,1000)==4)
X(r'It is 3\,$^\circ$C. It falls 5 degrees. What is it now?', r'$-2$\,$^\circ$C', 3-5==-2)

def cal(name,y,m):
    first=(datetime.date(y,m,1).weekday()+1)%7; n=((datetime.date(y+m//12,m%12+1,1))-datetime.date(y,m,1)).days
    s=r'\node[font=\sffamily\small\bfseries] at (3.5,1.5) {%s};'%name+''.join(r'\node[font=\sffamily\scriptsize\bfseries] at (%g,.55) {%s};'%(i+.5,d) for i,d in enumerate(['Su','Mo','Tu','We','Th','Fr','Sa']))
    for d in range(1,n+1): p=d+first-1; s+=r'\node at (%g,%g) {%d};'%(p%7+.5,-(p//7)-.5,d)
    rows=(n+first-1)//7+1
    return s+r'\draw[black!40,very thin] (0,0) grid (7,%d);\draw (0,0) rectangle (7,%d);'%(-rows,-rows)
T('12-03')
R(r'Short hand: the hour. Long hand: the minutes. Count in fives. \; 60 minutes = 1 hour. \; 24 hours = 1 day. \; 7 days = 1 week.')
F(BIG+r'What time is it?\qquad\raisebox{-.45\height}{'+tk(clk(2,35))+'}', [
 (r'\text{hour}=\blk', r'The short hand is between 2 and 3.'),
 (r'\blk\times 5=\blk', r'Which number is the long hand at?'),
 (r'\text{time}=\blk:\blk', r'Hour first, then minutes')], ['2','7','35','2','35'])
P(r'What time is it?'+clks([(9,0),(4,30)])+NL+r'\blkl\quad\blkl', r'9:00 and 4:30', 6*5==30)
P(r'What time is it?'+clks([(8,15),(2,45)])+NL+r'\blkl\quad\blkl', r'8:15 and 2:45', 3*5==15 and 9*5==45)
P(r'Draw the hands. Left: 5:00. Right: 10:30.'+clks([(),()]), r'5:00: short hand at 5, long hand at 12. 10:30: short hand halfway from 10 to 11, long hand at 6', Q(30,5)==6)
P(r'Draw the hands. Left: 1:20. Right: 7:50.'+clks([(),()]), r'1:20: short hand a little past 1, long hand at 4. 7:50: short hand near 8, long hand at 10', Q(20,5)==4 and Q(50,5)==10)
P(r'It is 3:45. What time will it be 30 minutes later?'+pc(tline('3:45',[(2.2,'15 min','4:00'),(2.2,r'\blk\ min',r'\blk')])), r'4:15', mins('3:45','4:15')==30)
P(r'Fill in the boxes.'+NL+r'2 h 25 min = \blk\ min'+NL+r'4 weeks = \blk\ days'+NL+r'2 days = \blk\ hours', r'145; 28; 48', 2*60+25==145 and 4*7==28 and 2*24==48)
P(r'Use the calendar. What day is 17 June 2026?'+pc(cal('June 2026',2026,6),'x=.66cm,y=.5cm,step=1'), r'Wednesday', datetime.date(2026,6,17).weekday()==2)
P(r'Use the calendar in question 7.'+NL+r'What is the date of the last Friday in June?'+NL+r'How many Mondays are there?', r'26 June; 5 Mondays', datetime.date(2026,6,26).weekday()==4 and 26+7>30 and sum(datetime.date(2026,6,d).weekday()==0 for d in range(1,31))==5)
M(r'The clock shows 6:50. Zainab says it is 7:50, because the short hand is near 7. What went wrong?', r'The short hand has not reached 7 yet, so the hour is still 6. The time is 6:50.', mins('6:50','7:00')==10)
W(r'Bread goes into the oven at 10:25. It bakes for 40 minutes. When is it ready?', r'11:05', mins('10:25','11:05')==40)
W(r'Is 2036 a leap year? How many days has February 2036?', r'Yes ($2036\div4=509$); 29 days', 2036%4==0 and (datetime.date(2036,3,1)-datetime.date(2036,2,1)).days==29)
X(r'How many minutes are in 3 hours 10 minutes?', r'190 minutes', 3*60+10==190)
X(r'It is 5:50. What time will it be 20 minutes later?', r'6:10', mins('5:50','6:10')==20)
X(r'How many days are in September and October together?', r'61 days', 30+31==61)

T('12-04')
R(r'From 1:00 p.m. on, \textbf{add 12} to the hour. To go back, \textbf{take away 12}. \; \textbf{How long?} Go to the next hour, then go on.')
F(BIG+r'A lesson starts at 10:45 and ends at 12:20. How long is it?'+pc(tline('10:45',[(1.5,'?','11:00'),(3,'?','12:00'),(1.8,'?','12:20')])), [
 (r'\text{10:45 to 11:00: }\blk\text{ min}', r'Go to the next hour.'),
 (r'\text{11:00 to 12:00: }\blk\text{ h}', r'Whole hours'),
 (r'\text{12:00 to 12:20: }\blk\text{ min}', r'Then the rest'),
 (r'\blk\text{ h }\blk\text{ min}', r'Add the minutes.')], ['15','1','20','1','35'])
P(r'Write on the 24-hour clock.'+NL+r'3:20 p.m. = \blkl'+NL+r'9:10 p.m. = \blkl', r'15:20; 21:10', 3+12==15 and 9+12==21)
P(r'Write with a.m. or p.m.'+NL+r'14:05 = \blkl'+NL+r'20:30 = \blkl', r'2:05 p.m.; 8:30 p.m.', 14-12==2 and 20-12==8)
P(r'It is evening. Write the time on the 24-hour clock.'+clks([(8,25)])+NL+r'\blkl', r'20:25', 8+12==20 and 5*5==25)
P(r'Write on the 24-hour clock.'+NL+r'7:05 a.m. = \blkl'+NL+r'12:40 a.m. = \blkl', r'07:05; 00:40', mins('00:00','00:40')==40 and mins('00:00','07:05')==425)
P(r'How long is it from 8:40 to 10:25? Fill in the line.'+pc(tline('8:40',[(1.7,r'\blk','9:00'),(2.4,r'\blk','10:00'),(2,r'\blk','10:25')])), r'1 h 45 min', mins('8:40','10:25')==105)
P(r'A football match starts at 16:30. It lasts 1 h 50 min. When does it end?', r'18:20', mins('16:30','18:20')==110)
P(r'Read the timetable. How long does Bus 2 take from Ojota to Berger?'+NL+r'{\small\renewcommand{\arraystretch}{1.4}\begin{tabular}{|l|c|c|c|}\hline &Ojota&Ketu&Berger\\\hline Bus 1&07:10&07:25&07:50\\\hline Bus 2&08:35&08:50&09:20\\\hline\end{tabular}}', r'45 min', mins('08:35','09:20')==45)
P(r'This clock is 15 minutes fast. What is the real time?'+clks([(4,20)])+NL+r'\blkl', r'4:05', mins('4:05','4:20')==15)
M(r'How long is it from 9:40 to 11:10? Emeka wrote $11.10-9.40=1.70$, so 1 h 70 min. What went wrong? Write the correct answer.', r'An hour has 60 minutes, not 100. 20 min + 1 h + 10 min = 1 h 30 min', mins('9:40','11:10')==90)
W(r'A nurse works from 21:45 to 06:15 the next day. How long is that?', r'8 h 30 min', mins('21:45','06:15')==8*60+30)
W(r'Kemi must be at the clinic at 9:10. The trip takes 35 minutes. When must Kemi leave?', r'8:35', mins('8:35','9:10')==35)
X(r'Write 5:15 p.m. on the 24-hour clock.', r'17:15', 5+12==17)
X(r'How long is it from 7:50 to 9:05?', r'1 h 15 min', mins('7:50','9:05')==75)
X(r'Write 18:45 with a.m. or p.m.', r'6:45 p.m.', 18-12==6)
