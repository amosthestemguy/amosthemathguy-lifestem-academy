from api import *

def pic(t): return r'\par\vspace{4pt}\hspace*{1.6em}'+t
def plane(d, n=6, s=.36):
    "a coordinate plane with something drawn on it"
    lab=''.join(r'\node[below,font=\tiny,inner sep=1.5pt] at (%d,0){$%d$};\node[left,font=\tiny,inner sep=1.5pt] at (0,%d){$%d$};'%(i,i,i,i) for i in range(-n,n+1) if i and i%2==0)
    return r'\begin{tikzpicture}[x=%scm,y=%scm,font=\small]\draw[black!35,thin,step=1] (%d,%d) grid (%d,%d);\draw[black,semithick,<->,>=Stealth] (%s,0)--(%s,0) node[right]{\scriptsize$x$};\draw[black,semithick,<->,>=Stealth] (0,%s)--(0,%s) node[above]{\scriptsize$y$};'%(s,s,-n,-n,n,n,-n-.9,n+.9,-n-.9,n+.9)+lab+d+r'\end{tikzpicture}'
def dot(px,py,l='',pos='right'): return r'\fill (%s,%s) circle[radius=2pt] node[%s]{%s};'%(px,py,pos,l)
def chart(pts, nx, ny, xl, yl, title, xname, sx=.9, sy=.42, extra=''):
    "nx, ny squares; xl, yl = labels of the grid lines; pts in squares"
    g=r'\begin{tikzpicture}[x=%scm,y=%scm,font=\scriptsize]\draw[black!35,thin,step=1] (0,0) grid (%d,%d);\draw[semithick] (0,%d)--(0,0)--(%d,0);'%(sx,sy,nx,ny,ny,nx)
    g+=''.join(r'\node[below] at (%d,0){\strut %s};'%(i,l) for i,l in enumerate(xl) if l!='')+''.join(r'\node[left] at (0,%d){%s};'%(i,l) for i,l in enumerate(yl) if l!='')
    g+=r'\node[above right,inner sep=3pt] at (0,%d){%s};\node[below] at (%s,%s){%s};'%(ny,title,nx/2,-.42/sy,xname)
    if pts: g+=r'\draw[very thick] '+'--'.join('(%s,%s)'%p for p in pts)+';'+''.join(r'\fill (%s,%s) circle[radius=1.8pt];'%p for p in pts)
    return g+extra+r'\end{tikzpicture}'
def quad(a,b): return {(1,1):'I',(-1,1):'II',(-1,-1):'III',(1,-1):'IV'}[((a>0)-(a<0),(b>0)-(b<0))]
def slope(p,q): return Q(q[1]-p[1],q[0]-p[0])

T('08-01',split=2)
R(r'In $(x,y)$, $x$ comes first. $x$: right if positive, left if negative. $y$: up if positive, down if negative.\\ Reflect over the $x$-axis: the sign of $y$ changes. Reflect over the $y$-axis: the sign of $x$ changes.')
F(r'Start at $(-2,5)$. Move 6 right and 8 down. Where are you? Which quadrant is it in?', [
 (r'x: \; -2+6=\blk', r'Right: add to $x$.'),
 (r'y: \; 5-8=\blk', r'Down: subtract from $y$.'),
 (r'(\blk,\,\blk)', r'The new point. $x$ comes first.'),
 (r'\text{Quadrant }\blk', r'Look at the two signs.')], ['4','$-3$','4','$-3$','IV'])
P(r'Which quadrant is $(-3,8)$ in?', r'Quadrant II', quad(-3,8)=='II')
P(r'Where is $(0,-9)$?', r'on the $y$-axis', (0,-9)[0]==0)
P(r'Write the coordinates of $A$, $B$, $C$ and $D$.'+pic(plane(dot(4,2,'$A$')+dot(-3,5,'$B$')+dot(-5,-2,'$C$','below')+dot(0,-4,'$D$'),s=.42)), r'$A(4,2)$, $B(-3,5)$, $C(-5,-2)$, $D(0,-4)$', 'hand: read from the drawing')
P(r'Plot and label $E(5,-3)$, $F(-4,0)$, $G(-2,-6)$ and $H(1,6)$.'+pic(plane('',6,.42)), r'$E$: 5 right, 3 down. $F$: 4 left, on the $x$-axis. $G$: 2 left, 6 down. $H$: 1 right, 6 up.', quad(5,-3)=='IV' and quad(-2,-6)=='III' and quad(1,6)=='I')
P(r'Start at $(-1,-4)$. Move 6 left and 3 up. Where are you?', r'$(-7,-1)$', (-1-6,-4+3)==(-7,-1))
P(r'Reflect $(5,-8)$ over the $x$-axis. Then reflect $(5,-8)$ over the $y$-axis.', r'$(5,8)$; $(-5,-8)$', (5,-1*-8)==(5,8) and (-1*5,-8)==(-5,-8))
P(r'Find the distance between $(-7,-2)$ and $(6,-2)$.', r'13 units', abs(6-(-7))==13)
P(r'Three vertices of a rectangle are $(-3,5)$, $(2,5)$ and $(2,-1)$. Find the fourth vertex and the area.', r'$(-3,-1)$; 30 square units', (-3+2-2,5+(-1)-5)==(-3,-1) and (2+3)*(5+1)==30)
P(r'Plot and connect $(-4,-2)$, $(2,-2)$ and $(-4,3)$. Find the area.'+pic(plane('',5,.3)), r'15 square units', Q(1,2)*(2+4)*(3+2)==15)
P(r'Is $(-2,7)$ a solution of $y=-4x-1$? Show your work.', r'yes: $-4(-2)-1=7$', -4*-2-1==7)
M(r'To plot $(-2,4)$, Ada started at the origin. Ada moved 4 right and 2 down. What went wrong? Say how to plot $(-2,4)$. Name its quadrant.', r'Ada used the first number for $y$. $x$ comes first: move 2 left, then 4 up. Quadrant II', (0+4,0-2)!=(-2,4) and quad(-2,4)=='II')
W(r'On a map, 1 unit is 100 m. A drone starts at $(-3,2)$. It flies 5 units right, then 6 units down. Where is it now? How many meters did it fly?', r'$(2,-4)$; 1,100 m', (-3+5,2-6)==(2,-4) and (5+6)*100==1100)
W(r'On a map, 1 unit is 1 km. An ambulance station is at $(-6,-5)$. The patient is at $(-6,3)$. The road between them is straight. How far is it? How many minutes does the drive take at 40 km/h?', r'8 km; 12 minutes', 3+5==8 and Q(8,40)*60==12)
X(r'Which quadrant is $(9,-1)$ in?', r'Quadrant IV', quad(9,-1)=='IV')
X(r'Reflect $(-6,4)$ over the $y$-axis.', r'$(6,4)$', (-1*-6,4)==(6,4))
X(r'Find the distance between $(3,-5)$ and $(3,6)$.', r'11 units', 6-(-5)==11)

T('08-02',split=2)
R(r'In $y=mx+b$, the slope is $m$ and the $y$-intercept is $(0,b)$. \quad $\text{slope}=\dfrac{\text{rise}}{\text{run}}=\dfrac{y_2-y_1}{x_2-x_1}$\\[2pt] $x$-intercept: put $y=0$. \quad $y$-intercept: put $x=0$.')
F(r'Write the equation of the line through $(0,-5)$ and $(3,4)$.', [
 (r'm=\dfrac{4-(-5)}{3-0}=\dfrac{\blk}{3}=\blk', r'Rise over run'),
 (r'b=\blk', r'$(0,-5)$ is the $y$-intercept.'),
 (r'y=\blk\,x-5', r'Put $m$ and $b$ in $y=mx+b$.'),
 (r'\blk(3)-5=4', r'Check with the point $(3,4)$.')], ['9','3','$-5$','3','3'])
P(r'For $y=-2x+5$, find $y$ when $x=-3$.', r'11', -2*-3+5==11)
P(r'For $y=\frac23x-4$, find $y$ when $x=9$.', r'2', Q(2,3)*9-4==2)
P(r'Graph $y=2x-3$. Use $x=0,\,1,\,4$.'+pic(plane('',6,.42)), r'line through $(0,-3)$, $(1,-1)$, $(4,5)$', [2*i-3 for i in (0,1,4)]==[-3,-1,5])
P(r'Graph $y=-x+2$. Use $x=-3,\,0,\,4$.'+pic(plane('',6,.42)), r'line through $(-3,5)$, $(0,2)$, $(4,-2)$', [-i+2 for i in (-3,0,4)]==[5,2,-2])
P(r'Use the intercepts to graph $3x-2y=12$.'+pic(plane('',6,.3)), r'line through $(4,0)$ and $(0,-6)$', solve(3*x-12)==[4] and solve(-2*y-12)==[-6])
P(r'Find the slope of this line. Write its equation.'+pic(plane(r'\draw[very thick,<->,>=Stealth] (-1.5,6)--(4.5,-6);'+dot(0,3,'$(0,3)$')+dot(3,-3,'$(3,-3)$'),s=.3)), r'slope $-2$; $y=-2x+3$', slope((0,3),(3,-3))==-2 and -2*Q(-3,2)+3==6 and -2*Q(9,2)+3==-6)
P(r'Find the slope of the line through $(-4,-1)$ and $(2,8)$.', r'$\frac32$', slope((-4,-1),(2,8))==Q(3,2))
P(r'Find the slope and the $y$-intercept of $y=6-5x$.', r'slope $-5$, $y$-intercept $(0,6)$', sp.diff(6-5*x,x)==-5 and (6-5*x).subs(x,0)==6)
P(r'Write the equation of the vertical line through $(-7,3)$. What is its slope?', r'$x=-7$; undefined', 'hand: a vertical line keeps the same x')
P(r'A line has slope $-2$ and passes through $(0,9)$. Write its equation. Find its $x$-intercept.', r'$y=-2x+9$; $\left(\frac92,0\right)$', solve(-2*x+9)==[Rational(9,2)])
M(r'Sam found the slope of the line through $(2,1)$ and $(5,7)$: \; $\dfrac{5-2}{7-1}=\dfrac36=\dfrac12$. What went wrong? Write the correct slope.', r'Sam put the run on top. Slope is rise over run: $\frac{7-1}{5-2}=2$', slope((2,1),(5,7))==2)
W(r'A generator has 24 liters of fuel. It uses 1.5 liters each hour. Write an equation for the fuel $y$ after $x$ hours. When is the tank empty?', r'$y=-1.5x+24$; after 16 hours', solve(Rational(-3,2)*x+24)==[16])
W(r'A swimming coach charges \ifng{\naira 5,000 to register plus \naira 3,000}{\$25 to register plus \$30} for each lesson. The total was \ifng{\naira 41,000}{\$385}. Write an equation. How many lessons was that?', r'\ifng{$3{,}000x+5{,}000=41{,}000$}{$30x+25=385$}; 12 lessons', solve(3000*x+5000-41000)==[12] and solve(30*x+25-385)==[12])
X(r'For $y=5x-8$, find $y$ when $x=3$.', r'7', 5*3-8==7)
X(r'Find the slope of the line through $(1,4)$ and $(3,10)$.', r'3', slope((1,4),(3,10))==3)
X(r'Find the $y$-intercept of $2x+7y=28$.', r'$(0,4)$', solve(7*y-28)==[4])

T('08-03',split=2)
R(r'Read the scale on both axes first. Go \textbf{up} from the number you know to the line. Then go \textbf{across} to the other axis.')
F(r'A conversion graph is a line through $(0,0)$ and (10 gallons, 38 liters). Change 35 gallons to liters. Change 19 liters to gallons.', [
 (r'38\div 10=\blk', r'The liters in 1 gallon'),
 (r'35\times 3.8=\blk\text{ liters}', r'Gallons to liters: multiply.'),
 (r'19\div 3.8=\blk\text{ gallons}', r'From liters to gallons: divide.')], ['3.8','133','5'])
tank=[60,50,20,20,10]
P(r'How much water is in the tank at 1 hour? In which hour does the amount fall the most?'+pic(chart([(i,v/10) for i,v in enumerate(tank)],5,7,range(6),range(0,80,10),'Tank: liters of water','time (hours)',sx=1.1,sy=.5)), r'50 liters; from 1 to 2 hours', tank[1]==50 and max(range(4),key=lambda i:tank[i]-tank[i+1])==1)
P(r'Draw a line graph of the temperatures.\par\smallskip{\small\begin{tabular}{|c|c|c|c|c|}\hline 6 am&9 am&noon&3 pm&6 pm\\\hline 22&25&31&33&28\\\hline\end{tabular}}'+pic(chart([],5,8,['6 am','9 am','noon','3 pm','6 pm',''],range(20,38,2),r'Temperature (\degree C)','time',sx=1.1,sy=.45)), r'points (6 am, 22), (9 am, 25), (noon, 31), (3 pm, 33), (6 pm, 28), joined by straight lines', 'hand: drawing')
P(r'Use the graph in Problem 1. When does the amount of water stay the same?', r'from 2 to 3 hours', [i for i in range(4) if tank[i]==tank[i+1]]==[2])
P(r'Use the graph in Problem 2. Between which two times is the biggest rise? Estimate the temperature at 10:30 am.', r'from 9 am to noon; 28\degree C', max([25-22,31-25,33-31])==31-25 and Q(25+31,2)==28)
P(r'A tree is 1.2 m tall in year 1, 1.5 m in year 2, 1.8 m in year 3 and 2.1 m in year 4. Predict its height in year 6.', r'2.7 m', Q(12,10)+5*Q(3,10)==Q(27,10))
P(r'8 inches is about 20 cm. Draw the conversion graph. Use it to change 6 inches to cm.'+pic(chart([],10,5,range(11),range(0,30,5),'cm','inches',sx=.6,sy=.5)), r'line through $(0,0)$ and $(8,20)$; 15 cm', Q(20,8)*6==15)
P(r'Use $1\text{ mile}\approx 1.6$ km. Change 35 miles to km.', r'56 km', 35*Q(16,10)==56)
P(r'Use $F=1.8C+32$. Change $35\degree$C to Fahrenheit.', r'$95\degree$F', Q(18,10)*35+32==95)
P(r'Use $F=1.8C+32$. Change $68\degree$F to Celsius.', r'$20\degree$C', solve(Rational(18,10)*x+32-68)==[20])
P(r'A price graph is a line through $(0,0)$ and \ifng{(4 kg, \naira 6,000)}{(4 kg, \$10)}. Find the price of 7 kg. How many kg can you buy with \ifng{\naira 18,000}{\$30}?', r'\ifng{\naira 10,500}{\$17.50}; 12 kg', Q(6000,4)*7==10500 and 18000/Q(6000,4)==12 and Q(10,4)*7==Q(35,2) and 30/Q(10,4)==12)
M(r'Kofi used $1\text{ mile}\approx 1.6$ km to change 40 km to miles: \; $40\times 1.6=64$ miles. What went wrong? Write the correct answer.', r'From km to miles, divide: $40\div 1.6=25$ miles', 40/Q(16,10)==25)
W(r'A diver feels a pressure of 1 atmosphere at the surface, 2 at a depth of 10 m and 3 at 20 m. The graph is a straight line. What is the pressure at 35 m?', r'4.5 atmospheres', 1+Q(35,10)==Q(9,2))
W(r'1 meter per second is 3.6 km/h. A sprinter runs at 10 meters per second. A cyclist rides at 54 km/h. Change each speed to the other unit. Who is faster?', r'36 km/h; 15 meters per second; the cyclist', 10*Q(36,10)==36 and 54/Q(36,10)==15)
X(r'Use $1\text{ mile}\approx 1.6$ km. Change 15 miles to km.', r'24 km', 15*Q(16,10)==24)
X(r'Use $F=1.8C+32$. Change $5\degree$C to Fahrenheit.', r'$41\degree$F', Q(18,10)*5+32==41)
X(r'A line goes through $(0,0)$ and $(6,15)$. Find $y$ when $x=10$.', r'25', Q(15,6)*10==25)

T('08-04',split=2)
R(r'Up: moving away. \; Flat: stopped. \; Down: coming back. \quad $\text{speed}=\dfrac{\text{distance}}{\text{time}}$\\[2pt] Average speed $=$ total distance $\div$ total time, with the rests counted in.')
F(r'A trip has corner points $(0,0)$, $(2,90)$, $(3,90)$ and $(4.5,0)$, in hours and km. Find each speed, the rest and the average speed.', [
 (r'\text{Out: }\dfrac{90}{2}=\blk\text{ km/h}', r'90 km in 2 hours'),
 (r'\text{Rest: }3-2=\blk\text{ hour}', r'The flat part'),
 (r'\text{Back: }\dfrac{90}{\blk}=60\text{ km/h}', r'From 3 h to 4.5 h'),
 (r'\text{Average: }\dfrac{\blk}{4.5}=\blk\text{ km/h}', r'There and back, with the rest')], ['45','1','1.5','180','40'])
P(r'What does a line going down on a travel graph mean?', r'The traveler is coming back.', 'hand: definition')
P(r'A train goes 210 km in 3 hours at a steady speed. Find its speed.', r'70 km/h', Q(210,3)==70)
P(r'Find the speed in the first hour. How long is the rest?'+pic(chart([(0,0),(2,2.5),(5,2.5),(8,5.5),(12,0)],12,6,[i//2 if i%2==0 else '' for i in range(13)],range(0,140,20),'Distance from home (km)','time (hours)',sx=.5,sy=.6)), r'50 km/h; 1.5 hours', 2.5*20/1==50 and (5-2)/2==1.5)
P(r'Ravi walks 4 km in 1 hour, rests for half an hour, then walks 6 km more in 1.5 hours. Draw the graph.'+pic(chart([],7,6,[0,'',1,'',2,'',3,''],range(0,14,2),'Distance (km)','time (hours)',sx=.9,sy=.6)), r'$(0,0)$, $(1,4)$, $(1.5,4)$, $(3,10)$, joined by straight lines', (1+.5,1+.5+1.5,4+6)==(1.5,3,10))
P(r'Use the graph in Problem 3. Find the speed on the way back. Find the average speed for the whole trip, to 1 decimal place.', r'55 km/h; 36.7 km/h', Q(110,6-4)==55 and near(220/6,36.7,.05))
P(r'Use Problem 4. Find the speed after the rest. Find the average speed, to 1 decimal place.', r'4 km/h; 3.3 km/h', 6/Q(3,2)==4 and near(10/3,3.3,.05))
P(r'A drone flies 240 m away in 30 seconds. It hovers for 20 seconds. It flies back in 40 seconds. Give the corner points.', r'$(0,0)$, $(30,240)$, $(50,240)$, $(90,0)$', (30+20,30+20+40)==(50,90))
P(r'Use Problem 7. Find the speed out and the speed back.', r'8 m/s; 6 m/s', Q(240,30)==8 and Q(240,40)==6)
P(r'Towns A and B are 180 km apart. A truck leaves A for B at 50 km/h. A car leaves B for A at the same time at 40 km/h. When do they meet? How far from A?', r'after 2 hours; 100 km', Q(180,50+40)==2 and 50*2==100)
P(r'A cyclist leaves at 9 am at 15 km/h. A bus leaves the same place at 11 am at 45 km/h on the same road. When does the bus catch the cyclist? How far from the start?', r'12 noon; 45 km', solve(15*x-45*(x-2))==[3] and 9+3==12 and 15*3==45)
M(r'Tola drove 120 km at 60 km/h. Then Tola drove back 120 km at 40 km/h. Tola said, ``My average speed was $\frac{60+40}{2}=50$ km/h.\hspace{0pt}\textquotedblright\ What went wrong? Write the correct answer.', r'Do not average the two speeds. Use total distance $\div$ total time: $240\div(2+3)=48$ km/h', 240/(Q(120,60)+Q(120,40))==48)
W(r'In a triathlon, an athlete swims 1.5 km in 30 minutes, cycles 40 km in 1 hour 15 minutes and runs 10 km in 45 minutes. Find the average speed for the whole race.', r'$51.5\div 2.5=20.6$ km/h', (Q(3,2)+40+10)/Q(30+75+45,60)==Q(206,10))
W(r'An ambulance drives 18 km to a patient in 15 minutes. It stops for 10 minutes. It drives back in 20 minutes. Find its speed out in km/h. Find the average speed for the whole trip.', r'72 km/h; 48 km/h', 18/Q(15,60)==72 and 36/Q(15+10+20,60)==48)
X(r'A bus goes 135 km in 3 hours. Find its speed.', r'45 km/h', Q(135,3)==45)
X(r'A travel graph is flat from 2 h to 3.5 h. How long is the rest?', r'1.5 hours', 3.5-2==1.5)
X(r'A car goes 100 km in 2 h and 50 km in 1 h. Find its average speed.', r'50 km/h', Q(150,3)==50)

T('08-05',split=3)
R(r'Draw the boundary line: \textbf{solid} for $\le$ or $\ge$, \textbf{dashed} for $<$ or $>$. Test a point such as $(0,0)$. True: shade its side. False: shade the other side.')
F(r'Show the region $y<-x+3$.', [
 (r'y=-x+3', r'Boundary through $(0,\blk)$ and $(\blk,0)$'),
 (r'\text{The line is }\blkl', r'Solid or dashed? The sign is $<$.'),
 (r'0<\blk', r'Test $(0,0)$. Is it true?'),
 (r'\text{Shade the side }\blkl\ (0,0).', r'Write ``with\textquotedblright\ or ``without.\textquotedblright')], ['3','3','dashed','3 (true)','with'])
P(r'Is $(4,1)$ in the region $y<x-2$?', r'yes: $1<2$', 1<4-2)
P(r'Is $(-1,3)$ in the region $2x+y\ge 1$?', r'yes: $1\ge 1$', 2*-1+3>=1)
P(r'Show the region $y\ge x-3$.'+pic(plane('',5,.4)), r'solid line through $(0,-3)$ and $(3,0)$; shade the side with $(0,0)$', 0-3==-3 and 3-3==0 and 0>=0-3)
P(r'Show the region $x+2y>4$.'+pic(plane('',5,.4)), r'dashed line through $(4,0)$ and $(0,2)$; shade the side without $(0,0)$', 4+0==4 and 0+2*2==4 and not 0>4)
P(r'For $y>3x+1$, is the boundary solid or dashed? Is $(0,0)$ in the region?', r'dashed; no', not 0>3*0+1)
P(r'Write the inequality for this region.'+pic(plane(r'\fill[black!35,opacity=.6] (-4,-1) rectangle (4,4);\draw[very thick,dashed] (-4,-1)--(4,-1);',n=4,s=.34)), r'$y>-1$', 'hand: read from the drawing')
P(r'Show the region $x\le 2$.'+pic(plane('',4,.34)), r'solid vertical line $x=2$; shade the left side', 0<=2)
P(r'The boundary is $y=x+1$. Write the inequality.'+pic(plane(r'\fill[black!35,opacity=.6] (-4,-3)--(3,4)--(-4,4)--cycle;\draw[very thick] (-4,-3)--(3,4);',n=4,s=.34)), r'$y\ge x+1$', -4+1==-3 and 3+1==4 and 3>=0+1)
P(r'Which of $(2,2)$, $(5,0)$ and $(1,4)$ make both $x+y\le 5$ and $y\ge 2$ true?', r'$(2,2)$ and $(1,4)$', [p for p in [(2,2),(5,0),(1,4)] if sum(p)<=5 and p[1]>=2]==[(2,2),(1,4)])
P(r'A region is $x\ge 0$, $y\ge 0$, $x+y\le 6$. Find its area. Find the greatest value of $5x+2y$ in it.', r'18 square units; 30, at $(6,0)$', Q(1,2)*6*6==18 and max(5*u+2*v for u,v in [(0,0),(6,0),(0,6)])==30)
M(r'For the region $2x+y>6$, Lina tested $(0,0)$ and got $0>6$. Then Lina shaded the side with $(0,0)$. What went wrong? Which side is correct?', r'$0>6$ is false, so $(0,0)$ is not in the region. Shade the other side.', not 2*0+0>6)
W(r'An elevator can carry at most 600 kg. An adult is about 75 kg and a child is about 30 kg. Write an inequality for $x$ adults and $y$ children. Can 6 adults and 5 children ride together?', r'$75x+30y\le 600$; yes, it is exactly 600 kg', 75*6+30*5==600)
W(r'Mina studies math for $x$ hours and science for $y$ hours. The total is at most 10 hours. Math gets at least 4 hours. Write two inequalities. Is 5 hours of math and 6 hours of science allowed?', r'$x+y\le 10$ and $x\ge 4$; no, because $11\le 10$ is false', not 5+6<=10)
X(r'Is $(3,-1)$ in the region $y<x-3$?', r'yes', -1<3-3)
X(r'Is $(2,2)$ in the region $3x-y>4$?', r'no: $4>4$ is false', not 3*2-2>4)
X(r'For $x+y\ge 7$, is the boundary line solid or dashed?', r'solid', 'hand: the sign is at least')
