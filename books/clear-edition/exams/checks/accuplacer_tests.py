# The six math practice sets of the ACCUPLACER book. Each row: lesson, stem, right choice, wrong choices, value worked out by code, reason.
# Run: checks everything, then writes exams/accuplacer/src/tests-math-*.tex
import sys,os,random;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _acc import *
from accuplacer_ep2 import ax,box
X=x;S={}
def P2(m,bb,o=''):return f'\\addplot[domain=-5.5:5.5,samples=2]{{{m}*x+{bb}}};'
S['a1']=[
('vol1/01-01',r'Which number is ten thousand more than 295,480?','305,480',['296,480','395,480','2,105,480'],295480+10000,''),
('vol1/01-03',r'A printer makes 24 pages in one minute. How many pages does it make in 35 minutes?','840',['192','740','59'],24*35,''),
('vol1/01-05',r'Evaluate: $30-2(4+1)^2\div 5$','20',['140','26','28'],30-R(2*25,5),''),
('foundations/topics/01-13',r'A hall has 350 chairs. The workers put 16 chairs in each row and fill as many rows as they can. How many chairs are left over?','14',['21','22','2'],350%16,r'$16\times21=336$'),
('vol1/04-04',r'Subtract: $\dfrac56-\dfrac38$',r'$\frac{11}{24}$',[r'$\frac{2}{2}$',r'$\frac{2}{24}$',r'$\frac{13}{24}$'],R(5,6)-R(3,8),''),
('vol1/04-05',r'Multiply: $2\frac14\times1\frac13$','3',[r'$2\frac{1}{12}$',r'$3\frac{7}{12}$',r'$2\frac{2}{7}$'],R(9,4)*R(4,3),''),
('vol1/04-03',r'A cook has 6 pounds of rice. Each pot needs $\frac34$ pound. How many pots can the cook make?','8',[r'$4\frac12$','6','18'],6/R(3,4),''),
('vol1/04-02',r'Two thirds of the 48 workers in a factory are on the day shift. Three fourths of those workers drive to work. How many day workers drive?','24',['32','36','12'],48*R(2,3)*R(3,4),''),
('vol1/05-02',r'Subtract: $10-3.74$','6.26',['7.26','6.36','7.74'],10-R(374,100),''),
('vol1/05-03',r'Multiply: $0.06\times 0.7$','0.042',['0.42','0.0042','4.2'],R(6,100)*R(7,10),''),
('vol1/05-04',r'Divide: $7.2\div 0.09$','80',['8','0.8','800'],R(72,10)/R(9,100),''),
('vol1/05-03',r'Fuel costs \$3.45 a gallon. About how much do 11.8 gallons cost?',r'\$42',[r'\$33',r'\$48',r'\$420'],[abs(q-R(345,100)*R(118,10))<2 for q in(42,33,48,420)],r'$3.5\times12=42$'),
('vol1/07-02',r'What is 35\% of 80?','28',['24','45','2.8'],R(35,100)*80,''),
('vol1/07-02',r'18 is 40\% of what number?','45',['7.2','58','72'],18/R(40,100),''),
('vol1/07-04',r'A rent of \$800 goes up to \$860. What is the percent increase?',r'7.5\%',[r'6\%',r'7\%',r'60\%'],R(60,800)*100,''),
('vol1/07-02',r'A jacket costs \$60. It is 25\% off. Then a tax of 8\% is added to the new price. What is the final price?',r'\$48.60',[r'\$49.80',r'\$45.00',r'\$53.00'],60*R(75,100)*R(108,100),''),
('n/04-04',r'Which number is the greatest?','0.72',[r'$\frac{7}{10}$',r'$\frac{5}{7}$',r'71.8\%'],[max(R(72,100),R(7,10),R(5,7),R(718,1000))==q for q in(R(72,100),R(7,10),R(5,7),R(718,1000))],''),
('n/04-04',r'Which list goes from least to greatest?',r'$\frac38,\ 0.4,\ \frac37$',[r'$0.4,\ \frac38,\ \frac37$',r'$\frac38,\ \frac37,\ 0.4$',r'$\frac37,\ 0.4,\ \frac38$'],[a_<b_<c_ for a_,b_,c_ in((R(3,8),R(2,5),R(3,7)),(R(2,5),R(3,8),R(3,7)),(R(3,8),R(3,7),R(2,5)),(R(3,7),R(2,5),R(3,8)))],''),
('vol1/05-05',r'Which decimal is equal to $\dfrac{9}{40}$?','0.225',['0.9','0.94','0.36'],R(9,40),''),
('n/04-05',r'Which has the same value as $25\times 48$?',r'$100\times12$',[r'$50\times96$',r'$100\times24$',r'$20\times53$'],25*48,r'Multiply one by 4 and divide the other by 4.'),
]
S['a2']=[
('foundations/topics/01-09',r'Round 64,951 to the nearest hundred.','65,000',['64,900','64,950','60,000'],(64951+50)//100*100,''),
('vol1/01-02',r'A truck has driven 128,350 miles. The next service is at 135,000 miles. How many miles are left?','6,650',['7,650','6,750','7,350'],135000-128350,''),
('vol1/01-05',r'Evaluate: $6^2-(18-10)\times 3$','12',['84','$-12$','60'],36-8*3,''),
('vol1/01-03',r'Divide: $4{,}515\div 15$','301',['31','310','3,001'],R(4515,15),''),
('vol1/04-01',r'Which fraction is in lowest terms?',r'$\frac{9}{16}$',[r'$\frac{9}{15}$',r'$\frac{14}{21}$',r'$\frac{12}{51}$'],[gcd(*q)==1 for q in((9,16),(9,15),(14,21),(12,51))],''),
('vol1/04-06',r'Subtract: $5\frac14-2\frac23$',r'$2\frac{7}{12}$',[r'$3\frac{5}{12}$',r'$3\frac{7}{12}$',r'$2\frac{5}{12}$'],R(21,4)-R(8,3),''),
('vol1/04-05',r'Divide: $3\frac12\div 1\frac34$','2',[r'$3\frac23$',r'$\frac12$',r'$6\frac18$'],R(7,2)/R(7,4),''),
('vol1/04-04',r'Lena walked $\frac25$ mile before lunch and $\frac34$ mile after lunch. How far did she walk?',r'$1\frac{3}{20}$ miles',[r'$\frac59$ mile',r'$1\frac{1}{20}$ miles',r'$\frac{3}{10}$ mile'],[q==R(2,5)+R(3,4) for q in(R(23,20),R(5,9),R(21,20),R(3,10))],''),
('vol1/05-01',r'Round 7.0964 to the nearest hundredth.','7.10',['7.09','7.1964','7.00'],R(floor(R(70964,100)+R(1,2)),100),'The next digit is 6. So 9 hundredths becomes 10 hundredths.'),
('vol1/05-02',r'Add: $4.8+0.37+12$','17.17',['5.29','8.77','16.17'],R(48,10)+R(37,100)+12,''),
('vol1/05-04',r'A rope of 9.6 m is cut into 8 equal pieces. How long is each piece?','1.2 m',['0.12 m','1.02 m','12 m'],[q==R(96,80) for q in(R(12,10),R(12,100),R(102,100),12)],''),
('vol1/05-03',r'Evaluate: $5-0.4\times 2.5$','4',['11.5','4.9','1'],5-R(4,10)*R(25,10),''),
('vol1/07-02',r'In a class of 40 students, 14 work at night. What percent work at night?',r'35\%',[r'14\%',r'26\%',r'28\%'],R(14,40)*100,''),
('vol1/07-02',r'A restaurant bill is \$64. Mia leaves a tip of 15\%. How much does she pay in all?',r'\$73.60',[r'\$79.00',r'\$9.60',r'\$74.60'],64*R(115,100),''),
('vol1/07-04',r'A phone lost 20\% of its value and is now worth \$240. What was it worth before?',r'\$300',[r'\$288',r'\$260',r'\$192'],240/R(80,100),r'\$240 is 80\% of the old value.'),
('vol1/07-01',r'Write 0.6\% as a decimal.','0.006',['0.06','0.6','60'],R(6,1000),''),
('n/04-04',r'Which statement is true?',r'$\frac23>0.65$',[r'$\frac23=0.66$',r'$\frac{3}{5}>0.65$',r'$\frac14<0.2$'],[R(2,3)>R(65,100),R(2,3)==R(66,100),R(3,5)>R(65,100),R(1,4)<R(1,5)],''),
('n/04-04',r'Which number is between $-\frac12$ and $-\frac14$?','$-0.4$',['$-0.6$','$-0.2$','0.3'],[-R(1,2)<q<-R(1,4) for q in(-R(4,10),-R(6,10),-R(2,10),R(3,10))],''),
('vol1/05-05',r'Which is equal to 0.045?',r'$\frac{9}{200}$',[r'$\frac{9}{20}$',r'$\frac{45}{100}$',r'$\frac{4}{5}$'],R(45,1000),''),
('n/04-05',r'Which is equal to $\dfrac{3.6}{0.12}$?',r'$\frac{360}{12}$',[r'$\frac{36}{12}$',r'$\frac{36}{120}$',r'$\frac{360}{120}$'],R(36,10)/R(12,100),'Multiply the top and the bottom by 100.'),
]
S['q1']=[
('vol1/02-04',r'Evaluate: $-4-(-9)\times 2$','14',['$-26$','10','$-22$'],-4+18,''),
('vol1/02-01',r'Evaluate: $|3-10|-|-2|$','5',['9','$-5$','$-9$'],7-2,''),
('vol1/06-02',r'A recipe uses 5 cups of flour for 8 people. How many cups are needed for 20 people?','12.5',['17','32','10'],R(5,8)*20,''),
('vol1/06-01',r'A car goes 156 miles on 6 gallons of fuel. At this rate, how far does it go on 15 gallons?','390 miles',['165 miles','360 miles','26 miles'],[q==156*15/R(6) for q in(390,165,360,26)],''),
('vol2/07-059',r'A machine fills 90 bottles in one minute. How many bottles does it fill in one second?','1.5',['15','0.67','5,400'],R(90,60),''),
('foundations/topics/09-01',r'Simplify: $\dfrac{(x^3)^2\cdot x}{x^4}$','$x^3$',['$x^2$','$x^{10}$','$x^4$'],X**3,''),
('foundations/topics/09-03',r'Which is equal to $(3\times10^5)(4\times10^{-2})$?',r'$1.2\times10^4$',[r'$1.2\times10^3$',r'$1.2\times10^{-9}$',r'$7\times10^3$'],3*10**5*4*R(1,100),''),
('vol1/03-04',r'Simplify: $3(2x-5)-(x-4)$','$5x-11$',['$5x-19$','$5x-1$','$7x-11$'],3*(2*x-5)-(x-4),''),
('vol1/03-02',r'What is the value of $2a^2-3b$ when $a=-3$ and $b=-2$?','24',['12','$-12$','42'],2*9+6,''),
('vol2/01-003',r'Solve: $4(x-2)=x+13$','$x=7$',['$x=5$',r'$x=\frac{11}{3}$','$x=2$'],solve(4*(x-2)-x-13,x)[0],''),
('foundations/topics/03-11',r'Solve: $7-2x<15$','$x>-4$',['$x<-4$','$x>4$','$x<-11$'],[all((7-2*u<15)==f_(u) for u in [R(i,2) for i in range(-40,40)]) for f_ in(lambda u:u>-4,lambda u:u<-4,lambda u:u>4,lambda u:u<-11)],'Dividing by $-2$ turns the sign.'),
('vol2/04-030',r'If $2x+y=11$ and $x-y=4$, what is the value of $x$?','5',['1','7','15'],solve([2*x+y-11,x-y-4],[x,y])[x],'Add the two equations.'),
('vol2/02-011',r'A plumber charges \$45 for a visit and \$60 for each hour. Which equation gives the cost $C$ for $h$ hours?','$C=60h+45$',['$C=45h+60$','$C=105h$','$C=60h-45$'],60*h+45,''),
('vol2/02-013',r'Which line is parallel to $y=\frac23x-1$?','$2x-3y=9$',['$3x-2y=9$','$2x+3y=9$','$3x+2y=9$'],[diff(solve(q,y)[0],x)==R(2,3) for q in(2*x-3*y-9,3*x-2*y-9,2*x+3*y-9,3*x+2*y-9)],''),
('vol2/02-010',r'What is the slope of this line?'+ax(r'\addplot[domain=-5.5:5.5,samples=2]{-1.5*x+1};'),r'$-\frac32$',[r'$-\frac23$',r'$\frac32$','1'],-R(3,2),'From $(0,1)$ go 2 right and 3 down.'),
('vol2/13-109',r'A bag has 5 red, 3 blue and 4 white balls. One ball is taken without looking. What is the probability that it is \emph{not} white?',r'$\frac23$',[r'$\frac13$',r'$\frac{1}{4}$',r'$\frac{5}{12}$'],R(8,12),''),
('vol2/13-110',r'In a group, 30 people have a car, and 12 of these also have a bicycle. A person with a car is chosen. What is the probability that this person also has a bicycle?','0.4',['0.12','0.6','0.3'],R(12,30),''),
('vol2/13-105',r'What is the interquartile range of the data in this box plot?'+box((10,18,25,34,45),0,50,10).replace('\\begin{tikzpicture}','\\begin{tikzpicture}'),'16',['35','25','9'],34-18,'From 18 to 34'),
('foundations/topics/12-06',r'A round pool has a radius of 5 m. What is its area, in square meters?',r'$25\pi$',[r'$10\pi$',r'$5\pi$',r'$100\pi$'],25*pi,''),
('vol1/05-08',r'A screen is 24 inches wide and 18 inches high. How long is its diagonal, in inches?','30',['42','21','900'],sqrt(24**2+18**2),''),
]
S['q2']=[
('vol1/02-03',r'At noon it was $-3^\circ$. By midnight the temperature had fallen 9 degrees. What was it then?',r'$-12^\circ$',[r'$6^\circ$',r'$-6^\circ$',r'$12^\circ$'],[q==-12 for q in(-12,6,-6,12)],''),
('vol2/08-060',r'Which number is irrational?',r'$\sqrt{20}$',[r'$\sqrt{49}$',r'$-\frac{5}{9}$','$0.\\overline{3}$'],[not q for q in(sqrt(20).is_rational,sqrt(49).is_rational,True,True)],''),
('vol1/06-02',r'On a map, 2 cm stands for 15 km. Two towns are 7 cm apart on the map. How far apart are they?','52.5 km',['20 km','105 km','30 km'],[q==R(15,2)*7 for q in(R(105,2),20,105,30)],''),
('vol1/06-01',r'The ratio of nurses to doctors in a clinic is $5:2$. There are 28 nurses and doctors in all. How many are nurses?','20',['8','14','70'],28*R(5,7),''),
('vol2/07-059',r'A car travels at 72 km per hour. What is its speed in meters per second?','20',['1.2','259.2','12'],R(72*1000,3600),''),
('foundations/topics/09-02',r'What is the value of $27^{2/3}$?','9',['18','3','81'],9,'The cube root of 27 is 3, and $3^2=9$.'),
('vol2/08-060',r'Simplify: $\sqrt{72}$',r'$6\sqrt2$',[r'$36\sqrt2$',r'$2\sqrt6$',r'$8\sqrt3$'],sqrt(72),''),
('vol1/03-04',r'Which expression is equal to $6x+15$?','$3(2x+5)$',['$3(2x+15)$','$6(x+15)$','$21x$'],6*x+15,''),
('foundations/topics/03-07',r'A pen costs $p$ dollars. A notebook costs \$2 more than a pen. Which expression gives the cost of 3 pens and 2 notebooks?','$5p+4$',['$5p+2$','$6p$','$6p+2$'],3*p+2*(p+2),''),
('vol2/01-003',r'Solve: $\dfrac{x}{3}+4=10$','$x=18$',['$x=2$','$x=42$','$x=26$'],solve(x/3+4-10,x)[0],''),
('vol2/04-029',r'If $y=3x-1$ and $x+y=11$, what is the value of $y$?','8',['3','2.5','9'],solve([y-3*x+1,x+y-11],[x,y])[y],'The question asks for $y$, not $x$.'),
('foundations/topics/03-07',r'Kim has \$250 in the bank and adds \$35 each week. After how many weeks does Kim have \$600?','10','24|8|17'.split('|'),solve(250+35*x-600,x)[0],''),
('vol2/04-032',r'Which point is in the solution set of $y<2x-3$?','$(4,1)$',['$(0,0)$','$(2,1)$','$(1,3)$'],[q[1]<2*q[0]-3 for q in((4,1),(0,0),(2,1),(1,3))],'$1<5$ is true.'),
('vol2/02-013',r'A line is perpendicular to $y=-4x+1$. What is its slope?',r'$\frac14$',[r'$-\frac14$','4','$-4$'],-1/R(-4),''),
('vol2/02-011',r'The equation $T=20-6h$ gives the temperature $T$ in degrees Celsius at a height of $h$ kilometers. What does the 6 mean?','It gets 6 degrees colder with each kilometer.',['The temperature on the ground is 6 degrees.','It gets 6 degrees warmer with each kilometer.','The temperature is 6 degrees at 1 kilometer.'],[True,20-0==6,-6>0,20-6==6],''),
('foundations/topics/14-05',r'In a class of 30 students, 18 study Spanish, 11 study French, and 5 study both. How many study neither?','6',['1','4','12'],30-(18+11-5),''),
('vol2/13-109',r'A coin is thrown twice. What is the probability of two heads?',r'$\frac14$',[r'$\frac12$',r'$\frac34$',r'$\frac13$'],R(1,4),''),
('vol2/13-104',r'Five houses have these prices, in thousands of dollars: 210, 220, 230, 240 and 900. Which is true?','The mean is greater than the median.',['The mean is less than the median.','The mean and the median are equal.','The median is 900.'],[360>230,360<230,360==230,230==900],'One very high price pulls the mean up to 360. The median is 230.'),
('foundations/topics/12-10',r'A box is 10 in long, 6 in wide and 5 in high. What is its volume, in cubic inches?','300',['21','280','150'],300,''),
('vol3/11-071',r'The point $(-2,5)$ is reflected over the $y$-axis. Where does it go?','$(2,5)$',['$(-2,-5)$','$(2,-5)$','$(5,-2)$'],(2,5),''),
]
para=r'\addplot[domain=-5.5:5.5,samples=80,restrict y to domain=-7:7]{x^2-2*x-3};'
S['f1']=[
('vol2/01-003',r'For which value of $k$ does $3(x+k)=3x+12$ have infinitely many solutions?','4',['12','3','0'],4,'$3k$ must be 12.'),
('vol2/04-030',r'Solve: $\begin{cases}3x+2y=16\\5x-2y=8\end{cases}$','$(3,3.5)$',['$(3.5,3)$','$(4,2)$','$(3,-3.5)$'],tuple(solve([3*x+2*y-16,5*x-2*y-8],[x,y]).values()),''),
('vol2/02-013',r'Which line goes through $(6,1)$ and is perpendicular to $y=3x+2$?',r'$y=-\frac13x+3$',[r'$y=3x-17$',r'$y=-\frac13x+1$',r'$y=\frac13x-1$'],-(x-6)/3+1,''),
('vol2/02-011',r'A tank holds 90 liters at 2 minutes and 60 liters at 8 minutes. The change is linear. How many liters were in the tank at 0 minutes?','100',['110','150','95'],90+2*R(30,6),'It loses 5 liters each minute.'),
('vol2/06-048',r'Factor: $6x^2+x-2$','$(3x+2)(2x-1)$',['$(3x-2)(2x+1)$','$(6x+1)(x-2)$','$(3x-1)(2x+2)$'],6*x**2+x-2,''),
('vol2/06-049',r'Factor completely: $2x^3-50x$','$2x(x-5)(x+5)$',['$2x(x-5)^2$','$2x(x^2-50)$','$2x(x-25)(x+25)$'],2*x**3-50*x,''),
('vol2/09-072',r'Solve: $x^2-6x+4=0$',r'$x=3\pm\sqrt5$',[r'$x=3\pm\sqrt{20}$',r'$x=-3\pm\sqrt5$',r'$x=6\pm\sqrt5$'],[simplify((v_+w_*sqrt(u_))**2-6*(v_+w_*sqrt(u_))+4)==0 for v_,w_,u_ in((3,1,5),(3,1,20),(-3,1,5),(6,1,5))],''),
('vol2/09-078',r'What is the vertex of $y=x^2+8x+10$?','$(-4,-6)$',['$(4,58)$','$(-4,10)$','$(-8,10)$'],(-4,16-32+10),''),
('a/07-03',r'Where do $y=x^2-1$ and $y=x+5$ meet?','at $x=-2$ and $x=3$',['at $x=2$ and $x=-3$','at $x=-1$ and $x=5$','at $x=-1$ and $x=6$'],[sorted(solve(x**2-1-x-5,x))==sorted(q) for q in((-2,3),(2,-3),(-1,5),(-1,6))],''),
('vol2/02-015',r'If $f(x)=2x^2-x$, what is $f(-3)$?','21',['15','$-15$','39'],2*9+3,''),
('vol2/02-016',r'What is the range of $f(x)=(x-1)^2+4$?',r'$y\ge 4$',[r'$y\ge 1$','all real numbers',r'$y\le 4$'],[solveset(Eq((x-1)**2+4,q),x,S_)!=EmptySet and cond for q,cond,S_ in((4,True,Reals),(1,True,Reals),(0,True,Reals),(4,False,Reals))],'A square is never less than 0.'),
('vol2/02-015',r'If $f(x)=3x-2$ and $g(x)=x^2$, what is $g(f(2))$?','16',['10','36','8'],(3*2-2)**2,'$f(2)=4$, and $4^2=16$.'),
('vol2/09-069',r'Solve: $\sqrt{2x+3}=x$','$x=3$ only',['$x=-1$ and $x=3$','$x=-1$ only','no solution'],[[v_ for v_ in(-1,3) if sqrt(2*v_+3)==v_]==q for q in([3],[-1,3],[-1],[])],'$-1$ does not work in the first equation.'),
('vol3/01-006',r'What are all the zeros of $p(x)=x^3-4x^2+3x$?','0, 1 and 3',['1 and 3','0, $-1$ and $-3$','0, 1 and 4'],[set(solve(x**3-4*x**2+3*x,x))==q for q in({0,1,3},{1,3},{0,-1,-3},{0,1,4})],''),
('vol3/02-016',r'Solve: $2^{x+1}=32$','$x=4$',['$x=5$','$x=15$','$x=6$'],4,'$32=2^5$'),
('vol3/02-013',r'What is $\log_3 81$?','4',['27','3','9'],4,'$3^4=81$'),
('foundations/topics/12-05',r'A triangle has a base of $4x$ and a height of $x+3$. Which expression is its area?','$2x^2+6x$',['$4x^2+12x$','$2x^2+3$','$5x+3$'],R(1,2)*4*x*(x+3),''),
('vol3/17-111',r'What is the center of the circle $(x+2)^2+(y-5)^2=36$?','$(-2,5)$',['$(2,-5)$','$(2,5)$','$(-2,-5)$'],(-2,5),''),
('vol3/14-090',r'In a right triangle, the side opposite angle $A$ is 5 and the hypotenuse is 13. What is $\cos A$?',r'$\frac{12}{13}$',[r'$\frac{5}{13}$',r'$\frac{5}{12}$',r'$\frac{13}{12}$'],R(12,13),''),
('vol3/03-019',r'What is $150^\circ$ in radians?',r'$\frac{5\pi}{6}$',[r'$\frac{6\pi}{5}$',r'$\frac{2\pi}{3}$',r'$\frac{5\pi}{3}$'],150*pi/180,''),
]
S['f2']=[
('vol2/01-003',r'Solve for $h$: \; $A=\frac12bh$',r'$h=\frac{2A}{b}$',[r'$h=\frac{A}{2b}$',r'$h=2A-b$',r'$h=\frac{Ab}{2}$'],[simplify(R(1,2)*b*q-a)==0 for q in(2*a/b,a/(2*b),2*a-b,a*b/2)],''),
('foundations/topics/03-11',r'Solve: $-3\le 2x+1<9$',r'$-2\le x<4$',[r'$-1\le x<5$',r'$-2<x\le4$',r'$-4\le x<8$'],[all((-3<=2*u+1<9)==f_(u) for u in [R(i,2) for i in range(-40,40)]) for f_ in(lambda u:-2<=u<4,lambda u:-1<=u<5,lambda u:-2<u<=4,lambda u:-4<=u<8)],''),
('vol2/02-011',r'What is the equation of the line through $(2,-1)$ and $(4,5)$?','$y=3x-7$',['$y=3x-1$',r'$y=\frac13x-\frac53$','$y=-3x+5$'],3*(x-2)-1,''),
('vol2/04-029',r'Tickets cost \$8 for adults and \$5 for children. A group buys 12 tickets for \$81. How many adults are there?','7',['5','6','9'],solve(8*x+5*(12-x)-81,x)[0],''),
('vol2/06-047',r'Factor: $x^2-5x-24$','$(x-8)(x+3)$',['$(x+8)(x-3)$','$(x-6)(x+4)$','$(x-8)(x-3)$'],x**2-5*x-24,''),
('vol2/06-050',r'What are the solutions of $2x^2=10x$?','0 and 5',['5 only','0 and 10','$-5$ and 0'],[set(solve(2*x**2-10*x,x))==q for q in({0,5},{5},{0,10},{-5,0})],'Do not divide by $x$. You would lose 0.'),
('vol2/09-078',r'Which equation has this graph?'+ax(para),'$y=(x+1)(x-3)$',['$y=(x-1)(x+3)$','$y=(x+1)(x+3)$','$y=-(x+1)(x-3)$'],x**2-2*x-3,'It crosses at $-1$ and 3 and opens up.'),
('vol2/09-072',r'How many real solutions does $3x^2-2x+5=0$ have?','none',['one','two','three'],[len([q for q in solve(3*x**2-2*x+5,x) if q.is_real])==u for u in range(4)],'$b^2-4ac=-56$'),
('vol2/09-078',r'A ball is at a height of $h=-5t^2+20t+1$ meters after $t$ seconds. What is its greatest height?','21 m',['1 m','20 m','41 m'],[q==-5*4+40+1 for q in(21,1,20,41)],'at $t=2$'),
('vol2/02-016',r'What is the domain of $f(x)=\sqrt{x-7}$?',r'$x\ge 7$',[r'$x\ge 0$',r'$x\ne 7$',r'$x\le 7$'],[q for q in(solveset(x-7>=0,x,Reals)==Interval(7,oo),solveset(x-7>=0,x,Reals)==Interval(0,oo),False,solveset(x-7>=0,x,Reals)==Interval(-oo,7))],''),
('vol2/02-015',r'If $f(x)=x^2+1$, which expression is $f(a+1)$?','$a^2+2a+2$',['$a^2+2$','$a^2+1$','$a^2+2a+1$'],(a+1)**2+1,''),
('vol3/02-011',r'A city has 50,000 people. The number grows by 3\% each year. Which function gives the number after $t$ years?',r'$P=50{,}000(1.03)^t$',[r'$P=50{,}000(0.03)^t$',r'$P=50{,}000(1.3)^t$',r'$P=50{,}000+1.03t$'],[abs(q-51500)<1e-6 for q in(50000*1.03,50000*.03,50000*1.3,50001.03)],''),
('vol2/07-058',r'Solve: $\dfrac{6}{x}=\dfrac{4}{x-1}$','$x=3$',['$x=-3$','$x=2$',r'$x=\frac35$'],solve(6*(x-1)-4*x,x)[0],''),
('vol3/01-004',r'What happens to the graph of $y=-2x^3+x$ on the far right and the far left?','It falls on the right and rises on the left.',['It rises on the right and falls on the left.','It falls on both sides.','It rises on both sides.'],[(limit(-2*x**3+x,x,oo),limit(-2*x**3+x,x,-oo))==q for q in((-oo,oo),(oo,-oo),(-oo,-oo),(oo,oo))],''),
('vol3/02-013',r'Which is equal to $\log_2 x=5$?','$x=2^5$',['$x=5^2$','$x=10$',r'$x=\sqrt[5]{2}$'],32,''),
('vol3/08-046',r'What is the distance between $(-1,2)$ and $(5,-6)$?','10',['14',r'$2\sqrt7$','8'],sqrt(36+64),''),
('foundations/topics/11-12',r'Two triangles are similar. The sides of the small one are 6, 8 and 9. The shortest side of the large one is 15. What is its longest side?','22.5',['18','20','13.5'],9*R(15,6),''),
('foundations/topics/12-12',r'A cone has a radius of 3 cm and a height of 10 cm. What is its volume, in cubic centimeters?',r'$30\pi$',[r'$90\pi$',r'$10\pi$',r'$60\pi$'],pi*9*10/3,''),
('vol3/03-020',r'What is $\sin 240^\circ$?',r'$-\frac{\sqrt3}{2}$',[r'$\frac{\sqrt3}{2}$',r'$-\frac12$',r'$\frac12$'],sin(240*pi/180),''),
('vol3/06-032',r'A triangle has sides of 5 and 8 with an angle of $60^\circ$ between them. How long is the third side?','7',[r'$\sqrt{129}$',r'$\sqrt{89}$','13'],sqrt(25+64-40),r'$c^2=25+64-2(5)(8)\cos60^\circ=49$'),
]
if __name__=='__main__':
    H=os.path.dirname(os.path.abspath(__file__))+'/../accuplacer/src/'
    seen=set()
    for q,D in S.items():
        assert len(D)==20,(q,len(D));b_=check([r[1:] for r in D],q);print(q,'to fix:',b_)
        for i,r in enumerate(D,1):
            if not isinstance(r[4],list):
                for u in r[3]:
                    if P(u) is None:print('look by eye',q,i,u)
            assert r[1] not in seen;seen.add(r[1])
        D=D[:];random.Random('n'+q).shuffle(D)
        k=lambda l:l.replace('foundations/topics','f')
        open(H+f'tests-math-{q}.tex','w').write(''.join(f'\\mq{{{k(l)}}}{{{s_}}}{{{o_}}}'+''.join('{'+u+'}' for u in w_)+'{'+why+'}\n' for l,s_,o_,w_,_v,why in D))
