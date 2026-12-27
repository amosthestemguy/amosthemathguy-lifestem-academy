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
def ra(x_,y_,d,sx=1,sy=1): return path([(x_+sx*d,y_),(x_+sx*d,y_+sy*d),(x_,y_+sy*d)],'thin')
def sector(r,a,s,rl,al): return fig(r'\draw[thin,dashed,black!50] (0,0) circle(%s);\draw[fill=black!10] (0,0)--(0:%s) arc(0:%s:%s)--cycle;\draw[thin] (0:%s) arc(0:%s:%s);\node[font=\footnotesize] at (%s:%s) {%s};'%(r,r,a,r,.25*r,a,.25*r,a/2,.48*r,al)+lab((r/2,0,'below',rl)),s)
def shoelace(p): return abs(sum(p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p))))/2
def per(p): return sum(math.dist(p[i],p[(i+1)%len(p)]) for i in range(len(p)))
def cyl(r,h,s,rl,hl): return fig(r'\draw (0,%s) ellipse (%s and %s);\draw (-%s,%s)--(-%s,0) arc(180:360:%s and %s)--(%s,%s);\draw[dashed,thin] (%s,0) arc(0:180:%s and %s);\draw[thin] (0,%s)--(%s,%s);\fill (0,%s) circle(1pt);'%(h,r,.28*r,r,h,r,r,.28*r,r,h,r,r,.28*r,h,r,h,h)+lab((r/2,h+.24*r,'above',rl),(r,h/2,'right',hl)),s)
H7=Q(22,7); PI=Q(314,100)
def C(r,p=H7): return 2*p*r
def A(r,p=H7): return p*r*r
U7=r'Use $\pi=\frac{22}{7}$.'; U3=r'Use $\pi=3.14$.'
def hm(h,m=0): return 60*h+m

T('12-01',split=3)
R(r'Big unit to small unit: \textbf{multiply}. Small unit to big unit: \textbf{divide}. Change to the same unit before you compare, add or subtract.')
F(r'A bag of flour is 2 kg 350 g. A bag of sugar is 1,800 g. Find the total mass in kilograms.', [
 (r'2\text{ kg}=\blk\text{ g}', r'1 kg = 1,000 g'),
 (r'2{,}000+350=\blk\text{ g}', r'The flour in grams.'),
 (r'2{,}350+1{,}800=4{,}150\text{ g}', r'Same unit, so add.'),
 (r'4{,}150\div\blk=\blk\text{ kg}', r'Small unit to big unit: divide.')], ['2,000','2,350','1,000','4.15'])
assert Q(2350+1800,1000)==Q(415,100)
P(r'Change 8 m to centimeters.', r'800 cm', 8*100==800)
P(r'Change 14 cm to millimeters.', r'140 mm', 14*10==140)
P(r'Change 9,000 g to kilograms.', r'9 kg', Q(9000,1000)==9)
P(r'Change 62 mm to centimeters.', r'6.2 cm', Q(62,10)==Q(31,5))
P(r'Change 3.4 L to mL.', r'3,400 mL', Q(34,10)*1000==3400)
P(r'Change 5 km 80 m to meters.', r'5,080 m', 5*1000+80==5080)
P(r'Which is heavier: 2.3 kg or 2,090 g? By how many grams?', r'2.3 kg, by 210 g', Q(23,10)*1000-2090==210)
P(r'How long is the nail?'+fig(r'\draw (0,0) rectangle (10.7,.9);\foreach \i in {0,...,10}{\draw (\i+.2,.9)--+(0,-.35) node[below,font=\scriptsize,inner sep=1pt]{\i};}\foreach \i in {0,...,9}{\draw[thin] (\i+.7,.9)--+(0,-.2);}\draw[fill=black!25] (2.7,1.15)--(2.95,1.25)--(9.1,1.25)--(9.1,1.45)--(9.2,1.45)--(9.2,.95)--(9.1,.95)--(9.1,1.05)--(2.95,1.05)--cycle;\draw[thin,dashed,black!60] (2.7,1.15)--(2.7,.9);\node[font=\scriptsize] at (11.15,.45) {cm};',.62,1), r'6.5 cm', Q(9)-Q(5,2)==Q(13,2))
P(r'How much water is in the jug?'+fig(r'\fill[black!18] (0,0) rectangle (1.5,1.5);\draw (0,2.7)--(0,0)--(1.5,0)--(1.5,2.7);\foreach \i in {1,...,5}{\draw (1.5,\i*.5)--+(-.3,0);}\draw (0,1.5)--(1.5,1.5);\node[right,font=\scriptsize] at (1.5,2.5) {1,000 mL};\node[right,font=\scriptsize] at (1.5,0) {0};\draw (0,2.2) .. controls (-.7,2.3) and (-.7,.7) .. (0,.8);',1,1.1), r'600 mL', Q(1000,5)*3==600)
P(r'Read the thermometer.'+fig(r'\fill[black!45] (0,-.09) rectangle (2.4,.09);\draw (-.45,0) circle(.28);\fill[black!45] (-.45,0) circle(.27);\draw (-.2,.09)--(5.4,.09) arc(90:-90:.09)--(-.2,-.09);\foreach \i in {0,...,25}{\draw[thin] (\i*.2,-.09)--+(0,-.12);}\foreach \i in {0,...,5}{\draw (\i,-.09)--+(0,-.24) node[below,font=\scriptsize]{\pgfmathtruncatemacro{\v}{\i*10}\v};}\node[font=\scriptsize] at (5.75,-.5) {$^\circ$C};',1,1), r'$24\,^\circ$C', 20+2*Q(10,5)==24)
M(r'Kemi wrote: \; 3 m 5 cm $=35$ cm. \; What went wrong? Write the correct answer.', r'3 m is 300 cm, not 30 cm. $300+5=305$ cm', 3*100+5==305)
W(r'A child takes 5 mL of medicine 3 times a day. The bottle holds 0.1 L. For how many full days does the bottle last?', r'6 full days', int(Q(1,10)*1000/(5*3))==6)
W(r'A window has 2 rows of 3 square panes. Count squares of every size. How many are there?'+fig(r'\draw[step=1] (0,0) grid (3,2);',.6), r'$6+2=8$ squares', sum((3-k)*(2-k) for k in range(2))==8)
X(r'Change 7.5 km to meters.', r'7,500 m', Q(75,10)*1000==7500)
X(r'Change 450 cm to meters.', r'4.5 m', Q(450,100)==Q(9,2))
X(r'You buy a fence to go round a farm. Do you need its perimeter or area?', r'Perimeter', 'hand: meaning of perimeter')

T('12-02',split=3)
R(r'From 1 p.m. on, \textbf{add 12} to the hour. From 13{:}00 on, \textbf{subtract 12} and write p.m. To find how long, count on to the next full hour first.')
F(r'How long is it from 08{:}35 to 14{:}20?', [
 (r'\text{08{:}35 to 09{:}00}=\blk\text{ min}', r'Count on to the next full hour.'),
 (r'\text{09{:}00 to 14{:}00}=\blk\text{ h}', r'Count the full hours.'),
 (r'\text{14{:}00 to 14{:}20}=\blk\text{ min}', r'Count the minutes left.'),
 (r'\blk\text{ h}\ \blk\text{ min}', r'Add the three parts.')], ['25','5','20','5','45'])
assert hm(14,20)-hm(8,35)==hm(5,45)
P(r'Write 4{:}25 p.m. in 24-hour time.', r'16{:}25', 4+12==16)
P(r'Write 8{:}10 a.m. in 24-hour time.', r'08{:}10', 'hand: a.m., write four digits')
P(r'Write 19{:}50 in 12-hour time.', r'7{:}50 p.m.', 19-12==7)
P(r'Write 12{:}40 a.m. in 24-hour time.', r'00{:}40', 12-12==0)
P(r'How long is it from 10{:}50 to 15{:}05?', r'4 h 15 min', hm(15,5)-hm(10,50)==hm(4,15))
P(r'A bus leaves at 13{:}45. The trip takes 3 h 40 min. When does it arrive?', r'17{:}25', hm(13,45)+hm(3,40)==hm(17,25))
P(r'How long is it from 22{:}25 to 06{:}10 the next day?', r'7 h 45 min', hm(24)-hm(22,25)+hm(6,10)==hm(7,45))
P(r'It is 11{:}00 in Lagos. Beijing is 7 hours ahead. What time is it in Beijing?', r'18{:}00', 11+7==18)
P(r'It is 02{:}30 in London. New York is 5 hours behind. What time is it in New York?', r'21{:}30 the day before', (hm(2,30)-hm(5))%hm(24)==hm(21,30))
P(r'A clock is set right at 9{:}00 a.m. It loses 4 minutes each hour. What does it show at 4{:}00 p.m.?', r'3{:}32 p.m.', hm(16)-4*(16-9)==hm(15,32))
M(r'Ada found the time from 09{:}50 to 11{:}20 like this: \; $11.20-9.50=1.70$, so 1 h 70 min. What went wrong? Write the correct answer.', r'An hour has 60 minutes, not 100. 10 min + 1 h + 20 min $=$ 1 h 30 min', hm(11,20)-hm(9,50)==hm(1,30))
W(r'Which bus is faster, and by how much?\par\smallskip{\centering\small\renewcommand{\arraystretch}{1.2}\begin{tabular}{|l|c|c|}\hline &\textbf{Bus A}&\textbf{Bus B}\\\hline \ifng{Kano}{Denver}&06{:}40&13{:}50\\\hline \ifng{Kaduna}{Vail}&09{:}25&16{:}20\\\hline\end{tabular}\par}', r'Bus B, by 15 min', (hm(9,25)-hm(6,40))-(hm(16,20)-hm(13,50))==15)
W(r'A plane leaves New York at 19{:}30 and flies for 7 hours to London. London is 5 hours ahead. What time is it in London when the plane lands?', r'07{:}30 the next day', (hm(19,30)+hm(7)+hm(5))%hm(24)==hm(7,30))
X(r'Write 5{:}05 p.m. in 24-hour time.', r'17{:}05', 5+12==17)
X(r'How long is it from 07{:}40 to 10{:}15?', r'2 h 35 min', hm(10,15)-hm(7,40)==hm(2,35))
X(r'A clock shows 3{:}10. It is 25 minutes fast. What is the real time?', r'2{:}45', hm(3,10)-25==hm(2,45))

T('12-03',split=3)
R(r'Add all the sides, once round. \; Rectangle: $P=2(l+w)$. \; Square: $P=4s$. \; Regular polygon: number of sides $\times$ one side.')
def ell(W_,H_,w,h): return [(0,0),(W_,0),(W_,h),(w,h),(w,H_),(0,H_)]
def ellfig(W_,H_,w,h,s,u='cm'): return fig(poly(ell(W_,H_,w,h),'fill=black!8')+lab((W_/2,0,'below','%d %s'%(W_,u)),(W_,h/2,'right','%d %s'%(h,u)),(w/2,H_,'above','%d %s'%(w,u)),(0,H_/2,'left','%d %s'%(H_,u))),s)
F(r'Find the perimeter of the L-shape.'+ellfig(10,7,4,3,.28), [
 (r'10-4=\blk', r'The missing flat side.'),
 (r'7-3=\blk', r'The missing upright side.'),
 (r'P=10+3+\blk+\blk+4+7', r'Go once round.'),
 (r'P=\blk\text{ cm}', r'Add all 6 sides.')], ['6','4','6','4','34'])
assert per(ell(10,7,4,3))==34
P(r'Rectangle: 14 cm long, 9 cm wide. Find the perimeter.', r'46 cm', 2*(14+9)==46)
P(r'Square: side 7.5 cm. Find the perimeter.', r'30 cm', 4*Q(15,2)==30)
P(r'Triangle: sides 11 cm, 8 cm and 6.5 cm. Find the perimeter.', r'25.5 cm', 11+8+6.5==25.5)
P(r'Regular octagon: side 3 cm. Find the perimeter.', r'24 cm', 8*3==24)
P(r'A square has a perimeter of 52 cm. Find its side.', r'13 cm', Q(52,4)==13)
P(r'A rectangle has a perimeter of 48 cm and a length of 15 cm. Find its width.', r'9 cm', Q(48,2)-15==9)
P(r'Find the perimeter.'+ellfig(12,8,5,3,.24), r'40 cm', per(ell(12,8,5,3))==40)
Tee=[(4,0),(8,0),(8,6),(12,6),(12,9),(0,9),(0,6),(4,6)]
P(r'The two arms are equal. Find the perimeter.'+fig(poly(Tee,'fill=black!8')+lab((6,9,'above','12 m'),(12,7.5,'right','3 m'),(8,3,'right','6 m'),(6,0,'below','4 m')),.24), r'42 m', per(Tee)==42)
P(r'A plot 80 m by 45 m gets a fence with 3 strands of wire. How much wire is needed?', r'750 m', 3*2*(80+45)==750)
P(r'A rectangle is 3 times as long as it is wide. Its perimeter is 56 cm. Find its length and width.', r'Length 21 cm, width 7 cm', solve(2*(3*x+x)-56,x)==[7] and 3*7==21)
M(r'A rectangle is 9 cm long and 5 cm wide. Femi wrote: \; $P=9+5=14$ cm. \; What went wrong? Write the correct answer.', r'Femi added only 2 sides. A rectangle has 4. $P=2(9+5)=28$ cm', 2*(9+5)==28)
W(r'A garden is 22 m by 14 m. A fence goes all round it, but not across a gate 2 m wide. Fencing costs \ifng{\naira 3,500}{\$18} for each meter. Find the cost.', r'70 m; \ifng{\naira 245,000}{\$1,260}', 2*(22+14)-2==70 and 70*3500==245000 and 70*18==1260)
W(r'A soccer field is 100 m by 60 m. A player wants to run 1.6 km round its edge. How many times round is that?', r'5 times', Q(1600,2*(100+60))==5)
X(r'A square has sides of 8.5 cm. Find its perimeter.', r'34 cm', 4*Q(17,2)==34)
X(r'A regular hexagon has a perimeter of 72 cm. Find one side.', r'12 cm', Q(72,6)==12)
X(r'A rectangle has a perimeter of 40 cm and length 13 cm. Find its width.', r'7 cm', Q(40,2)-13==7)

T('12-04',split=3)
R(r'Rectangle: $A=l\times w$. \; Square: $A=s^2$. \; Compound shape: split it into rectangles and \textbf{add}, or take the big shape and \textbf{subtract} the hole. 1 ha $=$ 10,000 m$^2$.')
F(r'A path 1 m wide goes all round a pool 12 m by 8 m. Find the area of the path.'+fig(r'\draw[fill=black!15] (0,0) rectangle (14,10);\draw[fill=white] (1,1) rectangle (13,9);'+lab((7,9,'below','12 m'),(1,5,'right','8 m'))+r'\draw[thin,<->] (13,5)--(14,5);\node[right,font=\footnotesize] at (14,5) {1 m};',.2), [
 (r'12+1+1=\blk\qquad 8+1+1=\blk', r'Add 1 m at \textbf{both} ends.'),
 (r'14\times10=\blk', r'Pool and path.'),
 (r'12\times8=\blk', r'Pool.'),
 (r'A=140-96=\blk\text{ m$^2$}', r'Subtract.')], ['14','10','140','96','44'])
assert (12+2)*(8+2)-12*8==44
P(r'Rectangle: 15 cm by 8 cm. Find the area.', r'120 cm$^2$', 15*8==120)
P(r'Square: side 11 cm. Find the area.', r'121 cm$^2$', 11**2==121)
P(r'Rectangle: area 91 cm$^2$, length 13 cm. Find the width.', r'7 cm', Q(91,13)==7)
P(r'A square has a perimeter of 48 cm. Find its area.', r'144 cm$^2$', Q(48,4)**2==144)
P(r'Change 2.5 m$^2$ to cm$^2$.', r'25,000 cm$^2$', Q(5,2)*100*100==25000)
P(r'A farm is 300 m by 150 m. Find its area in hectares.', r'4.5 ha', Q(300*150,10000)==Q(9,2))
P(r'Find the area.'+ellfig(9,7,4,2,.28), r'38 cm$^2$', shoelace(ell(9,7,4,2))==38)
P(r'Find the shaded area.'+fig(r'\draw[fill=black!15] (0,0) rectangle (10,6);\draw[fill=white] (3,2) rectangle (7,4);'+lab((5,0,'below','10 cm'),(0,3,'left','6 cm'),(5,4,'above','4 cm'),(7,3,'right','2 cm')),.3), r'52 cm$^2$', 10*6-4*2==52)
P(r'A photo 24 cm by 18 cm has a frame 2 cm wide all round it. Find the area of the frame.', r'184 cm$^2$', (24+4)*(18+4)-24*18==184)
P(r'A wall is 5 m by 3 m. It has a door 1 m by 2 m and a window 1.5 m by 1.2 m. Find the area to paint.', r'11.2 m$^2$', 5*3-1*2-Q(15,10)*Q(12,10)==Q(112,10))
M(r'A path 2 m wide goes all round a garden 10 m by 6 m. Zara wrote: \; $12\times8-10\times6=36$ m$^2$. \; What went wrong? Write the correct answer.', r'The path is at both ends, so add 4 m, not 2 m. $14\times10-60=80$ m$^2$', (10+4)*(6+4)-60==80 and 12*8-60==36)
W(r'A kitchen floor is 4 m by 3.5 m. Tiles cost \ifng{\naira 6,500}{\$25} for each m$^2$. Find the cost of the tiles.', r'14 m$^2$; \ifng{\naira 91,000}{\$350}', 4*3.5==14 and 14*6500==91000 and 14*25==350)
W(r'A solar panel is 2 m by 1.1 m. In full sun it gives about 200 watts for each m$^2$. How many watts do 10 panels give?', r'22 m$^2$; about 4,400 watts', 10*2*Q(11,10)*200==4400)
X(r'Rectangle: area 84 cm$^2$, width 7 cm. Find the length.', r'12 cm', Q(84,7)==12)
X(r'A square has an area of 64 cm$^2$. Find its perimeter.', r'32 cm', 4*sqrt(64)==32)
X(r'Change 7 ha to m$^2$.', r'70,000 m$^2$', 7*100*100==70000)

T('12-05',split=2)
R(r'Parallelogram: $A=bh$. \; Triangle: $A=\dfrac12bh$. \; Trapezoid: $A=\dfrac12(a+b)h$. \; Rhombus: $A=\dfrac12d_1d_2$. Use the height, never the slanted side.')
F(r'The area of the trapezoid is 63 cm$^2$. Find the height $h$.'+fig(poly([(0,0),(10,0),(8.5,7),(.5,7)],'fill=black!8')+path([(3,0),(3,7)],'dashed,thin')+ra(3,0,.6)+lab((5,0,'below','10 cm'),(4.5,7,'above','8 cm'),(3,3.5,'right','$h$')),.27), [
 (r'\dfrac12(8+\blk)\times h=63', r'Put the numbers in $A=\frac12(a+b)h$.'),
 (r'\blk h=126', r'Multiply both sides by 2.'),
 (r'h=\blk\text{ cm}', r'Divide by 18.'),
 (r'\dfrac12\times18\times\blk=63', r'Check.')], ['10','18','7','7'])
assert Q(2*63,18)==7
P(r'Parallelogram: base 14 cm, height 6 cm. Find the area.', r'84 cm$^2$', 14*6==84)
P(r'Triangle: base 16 cm, height 9 cm. Find the area.', r'72 cm$^2$', Q(16*9,2)==72)
P(r'Find the area.'+fig(poly([(0,0),(12,0),(0,9)],'fill=black!8')+ra(0,0,.8)+lab((6,0,'below','12 cm'),(0,4.5,'left','9 cm'),(6.2,4.6,'above right','15 cm')),.2), r'54 cm$^2$', Q(12*9,2)==54 and 9**2+12**2==15**2)
P(r'Find the area.'+fig(poly([(0,0),(8,0),(8+sqrt(11),5),(sqrt(11),5)],'fill=black!8')+path([(sqrt(11),0),(sqrt(11),5)],'dashed,thin')+ra(sqrt(11),0,.6)+lab((5,0,'below','8 cm'),(sqrt(11),2.5,'right','5 cm'),(sqrt(11)/2,2.7,'above left','6 cm')),.28), r'40 cm$^2$', 8*5==40)
P(r'Find the area.'+fig(poly([(0,0),(6,0),(9,5)],'fill=black!8')+path([(6,0),(9,0),(9,5)],'dashed,thin')+ra(9,0,.6,-1)+lab((3,0,'below','6 m'),(9,2.5,'right','5 m')),.28), r'15 m$^2$', shoelace([(0,0),(6,0),(9,5)])==15)
P(r'Trapezoid: parallel sides 8 cm and 14 cm, height 5 cm. Find the area.', r'55 cm$^2$', Q((8+14)*5,2)==55)
P(r'Rhombus: diagonals 12 cm and 9 cm. Find the area.', r'54 cm$^2$', Q(12*9,2)==54)
P(r'Triangle: area 40 cm$^2$, base 16 cm. Find the height.', r'5 cm', solve(Q(1,2)*16*x-40,x)==[5])
P(r'Trapezoid: area 60 cm$^2$, height 8 cm, one parallel side 6 cm. Find the other parallel side.', r'9 cm', solve((6+x)*8/2-60,x)==[9])
P(r'Triangle: base 1.5 m, height 60 cm. Find the area in cm$^2$.', r'4,500 cm$^2$', Q(150*60,2)==4500)
M(r'Dayo wrote: \; $A=10\times7=70$ cm$^2$. \; What went wrong? Write the correct answer.'+fig(poly([(0,0),(10,0),(10+sqrt(13),6),(sqrt(13),6)],'fill=black!8')+path([(sqrt(13),0),(sqrt(13),6)],'dashed,thin')+ra(sqrt(13),0,.6)+lab((6,0,'below','10 cm'),(sqrt(13),3,'right','6 cm'),(sqrt(13)/2,3.2,'above left','7 cm')),.24), r'7 cm is the slanted side. Use the height, 6 cm. $A=10\times6=60$ cm$^2$', 10*6==60)
W(r'A hall is 9 m long and 6 m wide. How many square tiles with sides of 60 cm cover the floor?', r'150 tiles', Q(900*600,60*60)==150)
W(r'The top of a house wall is a triangle, 8 m wide and 2.5 m high. A builder needs 10 blocks for each m$^2$. How many blocks are needed?', r'10 m$^2$; 100 blocks', Q(1,2)*8*Q(5,2)*10==100)
X(r'Triangle: base 22 cm, height 7 cm. Find the area.', r'77 cm$^2$', Q(22*7,2)==77)
X(r'Trapezoid: parallel sides 5 cm and 13 cm, height 4 cm. Find the area.', r'36 cm$^2$', Q((5+13)*4,2)==36)
X(r'Parallelogram: area 72 cm$^2$, base 9 cm. Find the height.', r'8 cm', Q(72,9)==8)

T('12-06',split=3)
R(r'$d=2r$. \; Circumference: $C=\pi d=2\pi r$. \; Area: $A=\pi r^2$, which means $\pi\times r\times r$. For an \textbf{exact} answer, leave $\pi$ in it.')
F(r'The circumference of a circle is 88 cm. Find its radius and its area. '+U7, [
 (r'2\times\dfrac{22}{7}\times r=\blk', r'$C=2\pi r$'),
 (r'r=88\times\dfrac{7}{\blk}=\blk\text{ cm}', r'$2\times\frac{22}{7}=\frac{44}{7}$. Divide by it.'),
 (r'A=\dfrac{22}{7}\times\blk\times\blk', r'$A=\pi r^2$'),
 (r'A=\blk\text{ cm$^2$}', r'Cancel the 7 first.')], ['88','44','14','14','14','616'])
assert C(14)==88 and A(14)==616
P(r'The diameter of a circle is 17 cm. Find the radius.', r'8.5 cm', Q(17,2)==Q(85,10))
P(r'Radius 42 cm. Find the circumference. '+U7, r'264 cm', C(42)==264)
P(r'Diameter 50 cm. Find the circumference. '+U3, r'157 cm', PI*50==157)
P(r'Radius 9 m. Find the exact circumference and the exact area.', r'$C=18\pi$ m, $A=81\pi$ m$^2$', 2*9==18 and 9**2==81)
P(r'Radius 28 cm. Find the area. '+U7, r'2,464 cm$^2$', A(28)==2464)
P(r'Diameter 40 cm. Find the area. '+U3, r'1,256 cm$^2$', A(Q(40,2),PI)==1256)
P(r'The area is 5,544 cm$^2$. Find the radius. '+U7, r'42 cm', A(42)==5544)
P(r'Find the perimeter of the semicircle. '+U7+fig(r'\draw[fill=black!8] (-1.5,0) arc(180:0:1.5)--cycle;'+lab((0,0,'below','28 cm'))), r'$44+28=72$ cm', C(14)/2+28==72)
P(r'Find the area of the quarter circle. '+U7+fig(r'\draw[fill=black!8] (0,0)--(1.7,0) arc(0:90:1.7)--cycle;'+ra(0,0,.18)+lab((.85,0,'below','14 cm'),(0,.85,'left','14 cm'))), r'154 cm$^2$', A(14)/4==154)
P(r'The outer radius is 14 cm. The inner radius is 7 cm. Find the area of the ring. '+U7+fig(r'\draw[fill=black!15] (0,0) circle(1.1);\draw[fill=white] (0,0) circle(.55);\draw[thin] (0,0)--(.55,0);\draw[thin] (0,0)--(130:1.1);\node[below,font=\scriptsize,inner sep=3pt] at (.28,0) {7};\node[left,font=\scriptsize] at (130:1.1) {14};'), r'462 cm$^2$', A(14)-A(7)==462)
M(r'A circle has a \textbf{diameter} of 14 cm. Musa wrote: \; $A=\dfrac{22}{7}\times14\times14=616$ cm$^2$. \; What went wrong? Write the correct answer.', r'Musa used the diameter. The radius is 7 cm. $A=\frac{22}{7}\times7\times7=154$ cm$^2$', A(Q(14,2))==154 and A(14)==616)
W(r'A bicycle wheel is 63 cm across. How many turns does it make in 990 m? '+U7, r'500 turns', Q(99000)/(H7*63)==500)
W(r'About 2,250 years ago Archimedes proved that $\pi$ is between $3\frac{10}{71}$ and $3\frac17$. Which of the two is closer to $3.14159$? Use a calculator.', r'$3\frac{10}{71}\approx3.14085$ is closer; $3\frac17\approx3.14286$', abs(3.14159-(3+10/71))<abs(3.14159-(3+1/7)) and near(3+10/71,3.14085,5e-6) and near(22/7,3.14286,5e-6))
X(r'Radius 7 m. Find the exact area of the circle.', r'$49\pi$ m$^2$', 7**2==49)
X(r'Diameter 35 cm. Find the circumference. '+U7, r'110 cm', H7*35==110)
X(r'The exact circumference of a circle is $24\pi$ cm. Find its radius.', r'12 cm', Q(24,2)==12)

T('12-07',split=3)
R(r'A sector with angle $\theta$ is $\dfrac{\theta}{360}$ of the circle. \; Arc $=\dfrac{\theta}{360}\times2\pi r$. \; Area $=\dfrac{\theta}{360}\times\pi r^2$. \; Perimeter $=$ arc $+$ two radii.')
F(r'Find the area of the sector. '+U7+sector(1.4,40,1,'21 cm',r'$40^\circ$'), [
 (r'\dfrac{40}{360}=\dfrac{1}{\blk}', r'Fraction of the circle.'),
 (r'\dfrac{22}{7}\times21\times\blk=\blk', r'Whole area, $\pi r^2$.'),
 (r'\dfrac19\times1{,}386=\blk\text{ cm$^2$}', r'One ninth of it.')], ['9','21','1,386','154'])
assert A(21)==1386 and Q(40,360)*A(21)==154
P(r'Radius 14 cm, angle $90^\circ$. Find the arc. '+U7, r'22 cm', Q(90,360)*C(14)==22)
P(r'Radius 35 cm, angle $72^\circ$. Find the arc. '+U7, r'44 cm', Q(72,360)*C(35)==44)
P(r'Radius 15 m, angle $120^\circ$. Find the exact length of the arc.', r'$10\pi$ m', Q(120,360)*2*15==10)
P(r'Radius 28 cm, angle $45^\circ$. Find the area of the sector. '+U7, r'308 cm$^2$', Q(45,360)*A(28)==308)
P(r'Radius 10 cm, angle $108^\circ$. Find the area of the sector. '+U3, r'94.2 cm$^2$', Q(108,360)*A(10,PI)==Q(942,10))
P(r'Radius 9 cm, angle $80^\circ$. Find the exact area of the sector.', r'$18\pi$ cm$^2$', Q(80,360)*81==18)
P(r'Find the perimeter of the sector. '+U7+sector(1.2,60,1,'21 cm',r'$60^\circ$'), r'$22+21+21=64$ cm', Q(60,360)*C(21)+42==64)
P(r'Find the area of the shaded segment. '+U3+fig(r'\draw[fill=black!18] (0:1.7) arc(0:90:1.7)--cycle;\draw (0,0)--(1.7,0) (0,0)--(0,1.7);'+ra(0,0,.18)+lab((.85,0,'below','30 cm'),(0,.85,'left','30 cm'))), r'$706.5-450=256.5$ cm$^2$', A(30,PI)/4-Q(30*30,2)==Q(2565,10))
P(r'A sector of radius 21 cm has an area of 462 cm$^2$. Find its angle. '+U7, r'$120^\circ$', 462/A(21)*360==120)
P(r'An arc of a circle of radius 28 cm is 44 cm long. Find its angle. '+U7, r'$90^\circ$', 44/C(28)*360==90)
M(r'A sector has radius 21 cm and angle $120^\circ$. Ngozi wrote: \; Perimeter $=\dfrac{120}{360}\times2\times\dfrac{22}{7}\times21=44$ cm. \; What went wrong? Write the correct answer.', r'44 cm is only the arc. Add the two radii. $44+21+21=86$ cm', Q(120,360)*C(21)==44 and 44+2*21==86)
W(r'A car wiper is 42 cm long. It turns through $120^\circ$. What area of glass does it wipe? '+U7, r'1,848 cm$^2$', Q(120,360)*A(42)==1848)
W(r'About 240 BC Eratosthenes, in Egypt, found that two cities 5,000 stadia apart were $7.2^\circ$ apart on the Earth. (A stadion was a Greek unit of length.) How many stadia is it round the Earth?', r'$\frac{7.2}{360}=\frac{1}{50}$; $50\times5{,}000=250{,}000$ stadia', 5000/(Q(72,10)/360)==250000)
X(r'Radius 14 cm, angle $45^\circ$. Find the arc. '+U7, r'11 cm', Q(45,360)*C(14)==11)
X(r'What fraction of a circle is a sector of $150^\circ$?', r'$\frac{5}{12}$', Q(150,360)==Q(5,12))
X(r'Sector: radius 3 cm, angle $240^\circ$. Find its exact area.', r'$6\pi$ cm$^2$', Q(240,360)*9==6)

T('12-08',split=3)
R(r'Faces $+$ Vertices $-$ Edges $=2$. A \textbf{prism} has two matching ends joined by rectangles. A \textbf{pyramid} has one base, and triangles that meet at a point.')
F(r'Count the faces, vertices and edges of a prism whose ends are pentagons (5 sides).', [
 (r'F=2+\blk=\blk', r'2 ends, and a rectangle for each side.'),
 (r'V=5+5=\blk', r'5 at each end.'),
 (r'E=5+5+\blk=\blk', r'Each end, then the joining edges.'),
 (r'7+10-15=\blk', r"Euler's rule works.")], ['5','7','10','5','15','2'])
def prism(n): return (n+2,2*n,3*n)
def pyr(n): return (n+1,n+1,2*n)
assert prism(5)==(7,10,15)
P(r'Name the solid shape of (a) a brick (b) a drum (c) a funnel, without its tube.', r'(a) cuboid (b) cylinder (c) cone', 'hand: names of solids')
P(r'Count the faces, vertices and edges of this pyramid.'+fig(path([(0,0),(3,0),(4,1.2)])+path([(0,0),(4,1.2)],'dashed,thin')+path([(0,0),(2.2,3),(3,0)])+path([(2.2,3),(4,1.2)]),.62), r'$F=4$, $V=4$, $E=6$', pyr(3)==(4,4,6) and 4+4-6==2)
P(r'A pyramid has a hexagon for its base. Find its faces, vertices and edges.', r'$F=7$, $V=7$, $E=12$', pyr(6)==(7,7,12) and 7+7-12==2)
P(r'A prism has two octagons (8 sides) joined by rectangles. Find its faces, vertices and edges.', r'$F=10$, $V=16$, $E=24$', prism(8)==(10,16,24) and 10+16-24==2)
P(r'A solid has 9 faces and 14 vertices. How many edges does it have?', r'21', solve(9+14-x-2,x)==[21])
P(r'A solid has 10 faces and 24 edges. How many vertices does it have?', r'16', solve(10+x-24-2,x)==[16])
P(r'A solid has 8 vertices and 14 edges. How many faces does it have?', r'8', solve(x+8-14-2,x)==[8])
P(r'Which solid has this net?'+fig(poly([(0,0),(4,0),(2,2*sqrt(3))])+poly([(2,0),(3,sqrt(3)),(1,sqrt(3))]),.6), r'A triangular pyramid', 'hand: 4 triangles fold to a triangular pyramid')
def net(c,s=.55): return fig(''.join(r'\draw (%d,%d) rectangle +(1,1);\node[font=\scriptsize] at (%s,%s) {%d};'%(a,b,a+.5,b+.5,i+1) for i,(a,b) in enumerate(c)),s)
def folds(c):
    "roll a cube over the squares; it is a net if all 6 faces touch down once"
    seen={}
    def go(p,f):
        if p in seen: return
        seen[p]=f[0]; D,U_,N,S_,E_,W_=f
        for d,g in (((1,0),(E_,W_,N,S_,U_,D)),((-1,0),(W_,E_,N,S_,D,U_)),((0,1),(N,S_,U_,D,E_,W_)),((0,-1),(S_,N,D,U_,E_,W_))):
            q=(p[0]+d[0],p[1]+d[1])
            if q in c: go(q,g)
    go(c[0],tuple(range(6))); return len(set(seen.values()))==6
n1=[(0,0),(1,0),(1,1),(2,1),(2,2),(3,2)]; n2=[(0,0),(1,0),(2,0),(3,0),(4,0),(2,1)]
P(r'Will this net fold into a cube?'+net(n1), r'Yes', folds(n1))
P(r'Will this net fold into a cube?'+net(n2), r'No. 5 lands on 1.', not folds(n2))
M(r"Lola says a square pyramid has 5 faces, 5 vertices and 10 edges. Use Euler's rule to show what went wrong. How many edges are there?", r'$5+5-10=0$, not 2. There are 4 edges round the base and 4 sloping edges: 8 edges', pyr(4)==(5,5,8) and 5+5-10==0)
W(r'Some viruses have a shell with 20 flat triangle faces. Two faces share each edge. How many edges does the shell have? How many corners?', r'$20\times3\div2=30$ edges; 12 corners', Q(20*3,2)==30 and solve(20+x-30-2,x)==[12])
W(r'An open box has a bottom 3 squares by 2 squares. It is 1 square high and has no lid. Draw its net.'+fig(r'\draw[black!35,thin,step=1] (0,0) grid (8,5);',.7,1), r'A 3 by 2 rectangle, with a 3 by 1 strip on each long side and a 2 by 1 strip on each short side', 'hand: drawing')
X(r'A solid has 5 faces and 6 vertices. How many edges does it have?', r'9', solve(5+6-x-2,x)==[9])
X(r'Which solid has a net of 2 circles and 1 rectangle?', r'A cylinder', 'hand: names of solids')
X(r'A pyramid has a square base. How many edges does it have?', r'8', pyr(4)[2]==8)

T('12-09',split=3)
R(r'Cuboid: $S=2(lw+lh+wh)$. \; Cube: $S=6s^2$. \; Any prism: add the area of every face. An open box has 5 faces.')
F(r'Find the surface area of a cuboid 7 cm by 4 cm by 2 cm.', [
 (r'S=2(7\times4+7\times\blk+4\times\blk)', r'$l=7$, $w=4$, $h=2$'),
 (r'S=2(\blk+14+\blk)', r'Multiply each pair.'),
 (r'S=2\times\blk=\blk\text{ cm$^2$}', r'Add, then double.')], ['2','2','28','8','50','100'])
def SA(l,w,h): return 2*(l*w+l*h+w*h)
assert SA(7,4,2)==100
P(r'Cube: side 7 cm. Find the surface area.', r'294 cm$^2$', 6*7**2==294)
P(r'Cuboid: 9 cm by 5 cm by 2 cm. Find the surface area.', r'146 cm$^2$', SA(9,5,2)==146)
P(r'Cuboid: 6 cm by 2.5 cm by 4 cm. Find the surface area.', r'98 cm$^2$', SA(6,2.5,4)==98)
P(r'The surface area of a cube is 384 cm$^2$. Find its side.', r'8 cm', 6*8**2==384)
P(r'An open box is 25 cm long, 10 cm wide and 8 cm high. Find its outside area.', r'810 cm$^2$', 25*10+2*25*8+2*10*8==810)
P(r'A room is 5 m long, 4 m wide and 3 m high. Find the area of the four walls.', r'54 m$^2$', 2*(5+4)*3==54)
def tprism(a,b,c,d,labs,s): # front triangle a,b,c pushed back by d; hidden edges are left out
    sh=lambda p:(p[0]+d[0],p[1]+d[1])
    return fig(poly([a,b,c],'fill=black!8')+path([c,sh(c),sh(b),b])+lab(*labs),s)
P(r'Find the surface area of the prism. Its ends are right triangles.'+tprism((0,0),(12,0),(0,5),(6,4),[(6,0,'below','12 cm'),(0,2.5,'left','5 cm'),(3,7,'above left','10 cm'),(6.6,2.2,'above right','13 cm')],.2), r'$60+300=360$ cm$^2$', 2*Q(12*5,2)+(5+12+13)*10==360 and 5**2+12**2==13**2)
P(r'Find the surface area. The sloping sides are equal.'+tprism((0,0),(8,0),(4,3),(7,3),[(4,0,'below','8 cm'),(2,1.6,'above left','5 cm'),(7.5,4.6,'above left','12 cm')]+[(4,1,'right',r'\footnotesize 3 cm')],.29).replace(r'\end{tikz',r'\draw[thin,dashed] (4,0)--(4,3);\end{tikz'), r'$24+96+120=240$ cm$^2$', 2*Q(8*3,2)+8*12+2*5*12==240 and 4**2+3**2==5**2)
P(r'A cuboid is 8 cm long and 3 cm wide. Its surface area is 136 cm$^2$. Find its height.', r'4 cm', solve(SA(8,3,x)-136,x)==[4])
P(r'How much card is needed for 50 closed boxes 40 cm by 30 cm by 20 cm? Answer in m$^2$.', r'26 m$^2$', Q(50*SA(40,30,20),10000)==26)
M(r'A cuboid is 5 cm by 3 cm by 2 cm. Sam wrote: \; $S=5\times3+5\times2+3\times2=31$ cm$^2$. \; What went wrong? Write the correct answer.', r'Each face comes twice. $S=2\times31=62$ cm$^2$', SA(5,3,2)==62)
W(r'A closed water tank is 2.5 m long, 2 m wide and 1.6 m high. Paint costs \ifng{\naira 1,500}{\$4} for each m$^2$. Find the cost of painting the outside.', r'24.4 m$^2$; \ifng{\naira 36,600}{\$97.60}', near(SA(2.5,2,1.6),24.4) and near(24.4*1500,36600) and near(24.4*4,97.6))
W(r'A greenhouse is a triangular prism, 8 m long. Its front is 4 m wide and 1.5 m high. Each sloping side is 2.5 m. How much plastic covers it, without the ground?', r'$6+40=46$ m$^2$', 2*Q(1,2)*4*Q(3,2)+2*Q(5,2)*8==46 and 2**2+1.5**2==2.5**2)
X(r'Cube: side 9 cm. Find the surface area.', r'486 cm$^2$', 6*81==486)
X(r'The surface area of a cube is 96 cm$^2$. Find its side.', r'4 cm', 6*4**2==96)
X(r'Cuboid: 5 cm by 4 cm by 1 cm. Find the surface area.', r'58 cm$^2$', SA(5,4,1)==58)

T('12-10',split=3)
R(r'Cuboid: $V=l\times w\times h$. \; Prism: $V=$ area of cross-section $\times$ length. \; 1 liter $=$ 1,000 cm$^3$. \; 1 m$^3=$ 1,000 liters.')
F(r'A tank is 1.5 m long, 0.8 m wide and 0.6 m high. Water runs in at 12 liters a minute. How long does it take to fill the tank?', [
 (r'V=1.5\times0.8\times0.6=\blk\text{ m$^3$}', r'Volume in m$^3$.'),
 (r'0.72\times\blk=\blk\text{ liters}', r'1 m$^3$ holds 1,000 liters.'),
 (r'720\div12=\blk\text{ min}', r'Volume divided by rate.')], ['0.72','1,000','720','60'])
assert near(1.5*.8*.6*1000/12,60)
P(r'Cuboid: 9 cm by 5 cm by 4 cm. Find the volume.', r'180 cm$^3$', 9*5*4==180)
P(r'Cube: side 7 cm. Find the volume.', r'343 cm$^3$', 7**3==343)
P(r'Cuboid: volume 168 cm$^3$, length 7 cm, width 6 cm. Find the height.', r'4 cm', Q(168,7*6)==4)
P(r'A cube has a volume of 512 cm$^3$. Find its side.', r'8 cm', 8**3==512)
P(r'Change 2.75 liters to cm$^3$.', r'2,750 cm$^3$', Q(275,100)*1000==2750)
P(r'Change 0.6 m$^3$ to liters.', r'600 liters', Q(6,10)*1000==600)
P(r'Find the volume of the prism.'+tprism((0,0),(8,0),(4,5),(8,4),[(4,0,'below','8 cm'),(7.5,7,'above left','12 cm'),(4,1.4,'right',r'\footnotesize 5 cm')],.24).replace(r'\end{tikz',r'\draw[thin,dashed] (4,0)--(4,5);\end{tikz'), r'240 cm$^3$', Q(8*5,2)*12==240)
P(r'A prism has a volume of 420 cm$^3$. Its cross-section is 35 cm$^2$. Find its length.', r'12 cm', Q(420,35)==12)
P(r'How many boxes 15 cm by 10 cm by 5 cm fit in a carton 60 cm by 40 cm by 30 cm?', r'$4\times4\times6=96$ boxes', Q(60,15)*Q(40,10)*Q(30,5)==96)
P(r'A fish tank is 50 cm long and 40 cm wide. A stone is put in, and the water rises from 22 cm to 25 cm. Find the volume of the stone.', r'6,000 cm$^3$', 50*40*(25-22)==6000)
M(r'A box is 2 m by 50 cm by 40 cm. Ravi wrote: \; $V=2\times50\times40=4{,}000$ cm$^3$. \; What went wrong? Write the correct answer.', r'The units are not the same. 2 m $=$ 200 cm. $V=200\times50\times40=400{,}000$ cm$^3$', 200*50*40==400000)
W(r'A full water tank is 2 m by 1.5 m by 1.5 m. Six people each use 50 liters a day. For how many days does the water last?', r'4,500 liters; 15 days', 2*1.5*1.5*1000/(6*50)==15)
W(r'A concrete floor is 5 m long, 4 m wide and 15 cm thick. Each m$^3$ of concrete needs 7 bags of cement. How many bags are needed?', r'3 m$^3$; 21 bags', 5*4*Q(15,100)*7==21)
X(r'Cuboid: 12 cm by 5 cm by 2 cm. Find the volume.', r'120 cm$^3$', 12*5*2==120)
X(r'A tank has a volume of 2.4 m$^3$. How many liters does it hold?', r'2,400 liters', Q(24,10)*1000==2400)
X(r'Prism: cross-section 18 cm$^2$, length 11 cm. Find the volume.', r'198 cm$^3$', 18*11==198)

T('12-11',split=3)
R(r'Volume: $V=\pi r^2h$. \; Curved surface $=2\pi rh$. \; Closed cylinder: $S=2\pi rh+2\pi r^2$. Open at the top: count one circle only.')
F(r'Find the whole surface area of a closed cylinder of radius 14 cm and height 10 cm. '+U7, [
 (r'2\times\dfrac{22}{7}\times14\times\blk=\blk', r'Curved surface: $2\pi rh$.'),
 (r'2\times\dfrac{22}{7}\times14\times\blk=\blk', r'Two circles: $2\pi r^2$.'),
 (r'S=880+1{,}232=\blk\text{ cm$^2$}', r'Add.')], ['10','880','14','1,232','2,112'])
assert C(14)*10==880 and 2*A(14)==1232 and 880+1232==2112
P(r'Radius 7 cm, height 8 cm. Find the volume. '+U7, r'1,232 cm$^3$', A(7)*8==1232)
P(r'Diameter 20 cm, height 6 cm. Find the volume. '+U3, r'1,884 cm$^3$', A(10,PI)*6==1884)
P(r'Radius 5 m, height 4 m. Find the exact volume.', r'$100\pi$ m$^3$', 25*4==100)
P(r'Find the volume. '+U7+cyl(1.4,.9,.85,'14 cm','9 cm'), r'5,544 cm$^3$', A(14)*9==5544)
P(r'Volume 2,310 cm$^3$, radius 7 cm. Find the height. '+U7, r'15 cm', 2310/A(7)==15)
P(r'Volume 2,772 cm$^3$, height 18 cm. Find the radius. '+U7, r'7 cm', A(7)*18==2772)
P(r'Radius 3.5 cm, height 10 cm. Find the curved surface area. '+U7, r'220 cm$^2$', C(Q(7,2))*10==220)
P(r'Closed cylinder: radius 7 cm, height 13 cm. Find the whole surface area. '+U7, r'880 cm$^2$', C(7)*13+2*A(7)==880)
P(r'A can is open at the top. Its radius is 10 cm and its height is 12 cm. Find its outside area. '+U3, r'$753.6+314=1{,}067.6$ cm$^2$', C(10,PI)*12+A(10,PI)==Q(10676,10))
P(r'A pipe is 50 cm long. Its outer radius is 6 cm and its inner radius is 5 cm. Find the volume of metal. '+U3, r'1,727 cm$^3$', (A(6,PI)-A(5,PI))*50==1727)
M(r'A cylinder has radius 7 cm and height 6 cm. Uche wrote: \; $V=2\times\dfrac{22}{7}\times7\times6=264$ cm$^3$. \; What went wrong? Write the correct answer.', r'$2\pi rh$ is the curved surface area. $V=\pi r^2h=\frac{22}{7}\times7\times7\times6=924$ cm$^3$', C(7)*6==264 and A(7)*6==924)
W(r'A water drum has a radius of 28 cm and a height of 90 cm. How many liters does it hold, to the nearest liter? '+U7, r'222 liters', round(A(28)*90/1000)==222)
W(r'The inside radius of a syringe is 1 cm. A nurse pushes the plunger 3.5 cm. How many mL of medicine come out? (1 cm$^3=1$ mL) '+U7, r'11 mL', A(1)*Q(7,2)==11)
X(r'Cylinder: radius 2 cm, height 9 cm. Find the exact volume.', r'$36\pi$ cm$^3$', 4*9==36)
X(r'Cylinder: radius 7 cm, height 3 cm. Find the volume. '+U7, r'462 cm$^3$', A(7)*3==462)
X(r'Cylinder: exact volume $50\pi$ cm$^3$, radius 5 cm. Find the height.', r'2 cm', Q(50,25)==2)

T('12-12',split=2)
def cone(r,h,s,labs): return fig(r'\draw (-%s,0) arc(180:360:%s and %s);\draw[dashed,thin] (%s,0) arc(0:180:%s and %s);\draw (-%s,0)--(0,%s)--(%s,0);\draw[dashed,thin] (0,%s)--(0,0)--(%s,0);'%(r,r,.25*r,r,r,.25*r,r,h,r,h,r)+ra(0,0,.09*r)+lab(*labs),s)
def spyr(b,h,s,labs):
    a,B_,c,d=(0,0),(b,0),(1.6*b,.34*b),(.6*b,.34*b); o=(.8*b,.17*b); t=(o[0],o[1]+h); m=(1.3*b,.17*b)
    return fig(path([a,B_,c])+path([a,d,c],'dashed,thin')+path([d,t],'dashed,thin')+path([a,t,B_])+path([t,c])+path([t,o,m],'dashed,thin')+path([t,m],'line width=1pt')+ra(o[0],o[1],.05*b)+lab(*labs(o,t,m)),s)
R(r'Pyramid: $V=\dfrac13\times$ area of base $\times$ height. \; Cone: $V=\dfrac13\pi r^2h$, curved surface $=\pi rl$. Find the slant height $l$ with the Pythagorean theorem.')
F(r'Find the slant height $l$. Then find the exact whole surface area of the cone.'+cone(6,8,.27,[(0,2.6,'right','8 cm'),(3.2,.1,'below',r'\footnotesize 6 cm'),(3.1,4.2,'above right','$l$')]), [
 (r'l^2=6^2+\blk^2=\blk', r'Pythagorean theorem.'),
 (r'l=\blk\text{ cm}', r'The square root.'),
 (r'\pi\times6\times\blk=60\pi', r'Curved surface: $\pi rl$.'),
 (r'S=60\pi+\blk\,\pi=\blk\,\pi\text{ cm$^2$}', r'Add the circle: $\pi r^2$.')], ['8','100','10','10','36','96'])
assert 6**2+8**2==100 and 6*10+36==96
P(r'Pyramid: square base with sides of 9 cm, height 10 cm. Find the volume.', r'270 cm$^3$', Q(81*10,3)==270)
P(r'Pyramid: rectangle base 8 cm by 6 cm, height 7 cm. Find the volume.', r'112 cm$^3$', Q(8*6*7,3)==112)
P(r'Pyramid: volume 150 cm$^3$, square base with sides of 5 cm. Find the height.', r'18 cm', solve(Q(25,3)*x-150,x)==[18])
P(r'The base is a square. Find the slant height $l$.'+spyr(10,12,.18,lambda o,t,m:[(o[0],o[1]+4.2,'fill=white',r'\footnotesize 12 cm'),(4.6,0,'below','10 cm'),(.35*t[0]+.65*m[0],.35*t[1]+.65*m[1],'fill=white','$l$')]), r'13 cm', 5**2+12**2==13**2)
P(r'Find the surface area of the pyramid in Problem 4.', r'$100+4\times65=360$ cm$^2$', 100+4*Q(10*13,2)==360)
P(r'Cone: radius 7 cm, height 15 cm. Find the volume. '+U7, r'770 cm$^3$', A(7)*15/3==770)
P(r'Cone: radius 6 cm, height 4 cm. Find the exact volume.', r'$48\pi$ cm$^3$', Q(36*4,3)==48)
P(r'Cone: volume 1,848 cm$^3$, radius 14 cm. Find the height. '+U7, r'9 cm', 3*1848/A(14)==9)
P(r'Cone: radius 14 cm, slant height 20 cm. Find the whole surface area. '+U7, r'$880+616=1{,}496$ cm$^2$', H7*14*20+A(14)==1496)
P(r'A square pyramid has a base of 9 cm and a height of 12 cm. The top 4 cm is cut off. That small pyramid has a base of 3 cm. Find the volume that is left.', r'$324-12=312$ cm$^3$', Q(81*12,3)-Q(9*4,3)==312 and Q(4,12)==Q(3,9))
M(r'A cone has radius 7 cm and height 6 cm. Bola wrote: \; $V=\dfrac{22}{7}\times7\times7\times6=924$ cm$^3$. \; What went wrong? Write the correct answer.', r'That is the cylinder. A cone is one third of it. $V=924\div3=308$ cm$^3$', A(7)*6==924 and A(7)*6/3==308)
W(r'A heap of gravel is a cone 6 m across and 1.4 m high. A truck carries 5 m$^3$. How many trips move the whole heap? '+U7, r'13.2 m$^3$; 3 trips', A(3)*Q(14,10)/3==Q(132,10) and math.ceil(13.2/5)==3)
W(r'An Egyptian text more than 3,500 years old finds this volume: a pyramid with its top cut off. The whole pyramid has a square base of side 4 and height 12. The top piece has a base of side 2 and height 6. What volume is left?', r'$64-8=56$', Q(16*12,3)-Q(4*6,3)==56)
X(r'Pyramid: base area 45 cm$^2$, height 8 cm. Find the volume.', r'120 cm$^3$', Q(45*8,3)==120)
X(r'Cone: radius 3 cm, height 10 cm. Find the exact volume.', r'$30\pi$ cm$^3$', Q(9*10,3)==30)
X(r'Cone: radius 9 cm, height 12 cm. Find the slant height.', r'15 cm', 9**2+12**2==15**2)

T('12-13',split=3)
R(r'Sphere: $V=\dfrac43\pi r^3$, $S=4\pi r^2$. \; Hemisphere: $V=\dfrac23\pi r^3$. Its curved surface is $2\pi r^2$. With the flat circle it is $3\pi r^2$. Composite solid: find each part and add.')
F(r'A grain silo is a cylinder with a hemisphere on top. Find its exact volume.'+fig(r'\draw (-6,5)--(-6,0) arc(180:360:6 and 1.3)--(6,5) arc(0:180:6);\draw[dashed,thin] (6,0) arc(0:180:6 and 1.3);\draw[thin] (-6,5) arc(180:360:6 and 1.3);\draw[thin] (0,5)--(6,5);'+lab((2.7,5,'above','6 m'),(6,2.5,'right','5 m')),.17), [
 (r'\pi\times\blk\times5=\blk\,\pi', r'Cylinder: $\pi r^2h$.'),
 (r'\dfrac23\times\pi\times\blk=\blk\,\pi', r'Hemisphere: $\frac23\pi r^3$.'),
 (r'V=180\pi+144\pi=\blk\,\pi\text{ m$^3$}', r'Add.')], ['36','180','216','144','324'])
assert 36*5==180 and Q(2,3)*216==144
def Vs(r): return Q(4,3)*r**3
P(r'Sphere: radius 3.5 cm. Find the surface area. '+U7, r'154 cm$^2$', 4*A(Q(7,2))==154)
P(r'Sphere: radius 6 cm. Find the volume. '+U3, r'904.32 cm$^3$', PI*Vs(6)==Q(90432,100))
P(r'Sphere: radius 9 m. Find the exact volume and surface area.', r'$V=972\pi$ m$^3$, $S=324\pi$ m$^2$', Vs(9)==972 and 4*81==324)
P(r'Sphere: diameter 10 cm. Find the exact surface area.', r'$100\pi$ cm$^2$', 4*Q(10,2)**2==100)
P(r'The exact surface area of a sphere is $196\pi$ cm$^2$. Find its radius.', r'7 cm', 4*7**2==196)
P(r'Hemisphere: radius 9 cm. Find the exact volume.', r'$486\pi$ cm$^3$', Vs(9)/2==486)
P(r'Solid hemisphere: radius 14 cm. Find the whole surface area. '+U7, r'1,848 cm$^2$', 3*A(14)==1848)
P(r'A toy is a cone on a hemisphere. Find its exact volume.'+fig(r'\draw (-6,0) arc(180:360:6);\draw (-6,0)--(0,10)--(6,0);\draw[thin] (-6,0) arc(180:360:6 and 1.3);\draw[dashed,thin] (0,10)--(0,0)--(6,0);'+ra(0,0,.7)+lab((.2,2,'left',r'\footnotesize 10 cm'),(3,0,'above',r'\footnotesize 6 cm')),.17), r'$120\pi+144\pi=264\pi$ cm$^3$', Q(36*10,3)+Vs(6)/2==264)
P(r'A gas tank is a cylinder with a hemisphere on each end. Find its exact volume.'+fig(r'\draw (0,-3)--(10,-3) arc(-90:90:3)--(0,3) arc(90:270:3);\draw[dashed,thin] (0,-3)--(0,3) (10,-3)--(10,3);\draw (0,0)--(0,3);\fill (0,0) circle(1.2pt);'+lab((0,1.6,'right','3 m'),(5,-3,'below','10 m')),.23), r'$90\pi+36\pi=126\pi$ m$^3$', 9*10+Vs(3)==126)
P(r'A metal ball of radius 10 cm is melted and made into balls of radius 2 cm. How many are there?', r'125 balls', Vs(10)/Vs(2)==125)
M(r'A solid hemisphere has radius 5 cm. Efe wrote: \; whole surface $=2\pi\times25=50\pi$ cm$^2$. \; What went wrong? Write the correct answer.', r'Efe left out the flat circle, $25\pi$. $50\pi+25\pi=75\pi$ cm$^2$', 3*25==75)
W(r'The radius of the Earth is about 6,400 km. Find its surface area to the nearest million km$^2$. '+U3, r'About 514 million km$^2$', round(4*A(6400,PI)/10**6)==514)
W(r'A bowl is a hemisphere of radius 10.5 cm inside. How many full 250 mL cups of soup can it hold? '+U7, r'2,425.5 cm$^3$; 9 full cups', H7*Vs(Q(21,2))/2==Q(24255,10) and int(2425.5/250)==9)
X(r'Sphere: radius 4 cm. Find the exact surface area.', r'$64\pi$ cm$^2$', 4*16==64)
X(r'Sphere: radius 15 cm. Find the exact volume.', r'$4{,}500\pi$ cm$^3$', Vs(15)==4500)
X(r'Hemisphere: radius 3 cm. Find the exact volume.', r'$18\pi$ cm$^3$', Vs(3)/2==18)
