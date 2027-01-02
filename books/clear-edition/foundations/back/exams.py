# python3 back/exams.py  -> writes back/exam_ng.tex and back/exam_us.tex. Every item: (topics, question, options or None, answer, check). check is Python and must be True.
from fractions import Fraction as F
from math import *
from sympy import symbols,expand,factor,solve,Rational,simplify,Eq
from statistics import mean,median,mode
x,y,n,a=symbols('x y n a');P=F(22,7);lcm3=lambda *v:lcm(*v)
Nn=r'\naira '
# ---------- Nigeria: Common Entrance practice (from Amos's papers 1 and 2) ----------
CE=[
('1.1','What is the value of the digit 7 in 3,472,105?',['7','700','70,000','700,000'],2,3472105//10**4%10==7),
('4.6',r'Simplify $3\frac25+1\frac34$.',[r'$4\frac59$',r'$5\frac3{20}$',r'$5\frac14$',r'$4\frac{11}{20}$'],1,F(17,5)+F(7,4)==5+F(3,20)),
('1.4','Find the LCM of 12, 18 and 30.',['60','90','180','360'],2,lcm(12,18,30)==180),
('5.5','Write 0.375 as a fraction in its lowest terms.',[r'$\frac35$',r'$\frac38$',r'$\frac{37}{100}$',r'$\frac34$'],1,F('0.375')==F(3,8)),
('7.2',f'Find 15\\% of {Nn}24,000.',[Nn+'360',Nn+'3,600',Nn+'1,600',Nn+'2,400'],1,.15*24000==3600),
('6.6',f'{Nn}4,500 is shared in the ratio $2:3$. Find the larger share.',[Nn+'1,800',Nn+'2,250',Nn+'2,700',Nn+'3,000'],2,4500*3//5==2700),
('7.5',f'Find the simple interest on {Nn}8,000 at 5\\% per year for 3 years.',[Nn+'1,200',Nn+'400',Nn+'9,200',Nn+'120'],0,8000*5*3/100==1200),
('7.8',f'A trader buys a bag for {Nn}2,000 and sells it for {Nn}2,500. Find the profit percent.',[r'20\%',r'25\%',r'30\%',r'50\%'],1,F(500,2000)==F(1,4)),
('3.4','Simplify $5x-2x+4$.',['$7x$','$3x+4$','$7x+4$','$3x-4$'],1,expand(5*x-2*x+4)==3*x+4),
('3.5','Solve $4x-7=17$.',['4','5','6','10'],2,solve(4*x-24)==[6]),
('3.8',r'What is the next number: 2, 5, 10, 17, \ldots?',['24','25','26','28'],2,[k*k+1 for k in range(1,6)]==[2,5,10,17,26]),
('9.4',r'Write $1101_{\text{two}}$ in base ten.',['11','12','13','15'],2,int('1101',2)==13),
('1.14',r'Find $\sqrt{196}$.',['12','14','16','18'],1,14**2==196),
('12.3',r'A square has area $81\text{ cm}^2$. Find its perimeter.',['18 cm','27 cm','36 cm','81 cm'],2,4*sqrt(81)==36),
('12.5','Find the area of a triangle with base 12 cm and height 7 cm.',[r'$84\text{ cm}^2$',r'$42\text{ cm}^2$',r'$19\text{ cm}^2$',r'$38\text{ cm}^2$'],1,12*7/2==42),
('12.10','Find the volume of a cuboid 6 cm by 5 cm by 4 cm.',[r'$120\text{ cm}^3$',r'$60\text{ cm}^3$',r'$74\text{ cm}^3$',r'$15\text{ cm}^3$'],0,6*5*4==120),
('12.6',r'Find the circumference of a circle of radius 14 cm. Use $\pi=\frac{22}7$.',['44 cm','88 cm','154 cm','616 cm'],1,2*P*14==88),
('11.4',r'Two angles of a triangle are $55^\circ$ and $65^\circ$. Find the third angle.',[r'$50^\circ$',r'$55^\circ$',r'$60^\circ$',r'$70^\circ$'],2,180-120==60),
('6.8','How long does it take to travel 150 km at 60 km/h?',['2 h','2 h 30 min','3 h','90 min'],1,150/60==2.5),
('1.8','Find the mean of 8, 10, 12 and 14.',['10','11','12','44'],1,mean([8,10,12,14])==11),
('1.9','Round 4,867,392 to the nearest thousand.',['4,867,000','4,868,000','4,870,000','4,800,000'],0,round(4867392,-3)==4867000),
('1.4','Find the HCF of 36 and 60.',['6','12','18','180'],1,gcd(36,60)==12),
('9.1',r'Evaluate $2^3\times 3^2$.',['36','54','72','108'],2,8*9==72),
('4.2',r'Find $\frac23$ of $\frac58$.',[r'$\frac5{12}$',r'$\frac7{11}$',r'$\frac{10}{12}$',r'$\frac34$'],0,F(2,3)*F(5,8)==F(5,12)),
('5.3',r'Work out $0.6\times 0.04$.',['0.24','0.024','2.4','0.0024'],1,F('0.6')*F('0.04')==F('0.024')),
('7.4',f'Increase {Nn}6,000 by 20\\%.',[Nn+'6,200',Nn+'6,600',Nn+'7,200',Nn+'8,000'],2,6000*12/10==7200),
('6.7',f'5 books cost {Nn}3,500. Find the cost of 8 books.',[Nn+'4,800',Nn+'5,000',Nn+'5,600',Nn+'6,000'],2,3500//5*8==5600),
('7.3',f'A dress marked {Nn}12,000 is sold at a 25\\% discount. How much is paid?',[Nn+'3,000',Nn+'9,000',Nn+'10,000',Nn+'11,750'],1,12000*.75==9000),
('3.2','If $a=3$ and $b=2$, find $a^2-2b$.',['2','5','7','13'],1,9-4==5),
('3.5',r'Find the missing number: $\square\div 4+3=10$.',['12','28','40','52'],1,28/4+3==10),
('3.8','The $n$th term of a sequence is $3n-1$. Find the 10th term.',['27','29','30','31'],1,3*10-1==29),
('9.4','Write 25 in base two.',['10011','11001','11010','10101'],1,bin(25)=='0b11001'),
('11.6','Find each interior angle of a regular hexagon.',[r'$60^\circ$',r'$108^\circ$',r'$120^\circ$',r'$135^\circ$'],2,(6-2)*180/6==120),
('12.6',r'Find the area of a circle of radius 7 cm. Use $\pi=\frac{22}7$.',[r'$44\text{ cm}^2$',r'$49\text{ cm}^2$',r'$154\text{ cm}^2$',r'$308\text{ cm}^2$'],2,P*49==154),
('12.11',r'Find the volume of a cylinder of radius 7 cm and height 2 cm. Use $\pi=\frac{22}7$.',[r'$88\text{ cm}^3$',r'$154\text{ cm}^3$',r'$308\text{ cm}^3$',r'$616\text{ cm}^3$'],2,P*49*2==308),
('12.4','A 2 cm square is cut from a rectangle 10 cm by 6 cm. Find the area left.',[r'$52\text{ cm}^2$',r'$56\text{ cm}^2$',r'$60\text{ cm}^2$',r'$64\text{ cm}^2$'],1,60-4==56),
('7.10',f'An electricity meter reads 1,250 units and then 1,330 units. Find the bill at {Nn}70 per unit.',[Nn+'5,600',Nn+'8,750',Nn+'93,100',Nn+'560'],0,80*70==5600),
('7.6','12 of 40 pupils walk to school. Find the pie chart angle for walking.',[r'$12^\circ$',r'$72^\circ$',r'$108^\circ$',r'$120^\circ$'],2,F(12,40)*360==108),
('14.6','A die is thrown. What is the probability of an even prime number?',[r'$\frac16$',r'$\frac13$',r'$\frac12$','0'],0,[k for k in range(1,7) if k%2==0 and k in(2,3,5)]==[2]),
('3.9',r'$2\to 7,\;3\to 10,\;5\to 16$. What does 8 give?',['24','25','26','27'],1,[3*k+1 for k in(2,3,5,8)]==[7,10,16,25]),
]
# ---------- JSCE practice exam 1, paper 1 (Amos's sample paper) ----------
J1=[
('9.5',r'Convert $213_{\text{four}}$ to base ten.',['37','39','43','213'],1,int('213',4)==39),
('9.3','Write 0.000456 in standard form.',[r'$4.56\times 10^{-3}$',r'$4.56\times 10^{-4}$',r'$45.6\times 10^{-5}$',r'$4.56\times 10^4$'],1,F('0.000456')==F('4.56')/10**4),
('9.7',r'Evaluate $\log_{10}1{,}000$.',['1','2','3','10'],2,10**3==1000),
('6.10','$y$ varies directly as $x$, and $y=12$ when $x=4$. Find $y$ when $x=10$.',['3','24','30','40'],2,12/4*10==30),
('7.5',f'Find the amount on {Nn}50,000 at 10\\% compound interest for 2 years.',[Nn+'60,000',Nn+'60,500',Nn+'61,000',Nn+'55,000'],1,F(50000)*F(11,10)**2==60500),
('10.4','Factorise $x^2-5x+6$.',['$(x-2)(x-3)$','$(x+2)(x+3)$','$(x-1)(x-6)$','$(x+1)(x-6)$'],0,expand((x-2)*(x-3))==x**2-5*x+6),
('10.9','Solve $2x+y=7$ and $x-y=2$.',['$x=3,\\;y=1$','$x=1,\\;y=3$','$x=2,\\;y=3$','$x=3,\\;y=-1$'],0,solve([2*x+y-7,x-y-2])=={x:3,y:1}),
('3.10',r'Make $r$ the subject of $A=\pi r^2$, where $r$ is positive.',[r'$r=\frac A\pi$',r'$r=\sqrt{\frac A\pi}$',r'$r=\sqrt{A\pi}$',r'$r=\frac{A^2}{\pi}$'],1,abs(sqrt(pi*5**2/pi)-5)<1e-9),
('3.11','Solve $3-2x<9$.',['$x<-3$','$x>3$','$x>-3$','$x<3$'],2,all((3-2*k<9)==(k>-3) for k in range(-9,9))),
('10.3','Expand $(x+3)^2$.',['$x^2+9$','$x^2+3x+9$','$x^2+6x+9$','$x^2+6x+6$'],2,expand((x+3)**2)==x**2+6*x+9),
('11.13',r'Two similar triangles have lengths in the ratio $1:3$. The smaller has area $5\text{ cm}^2$. Find the area of the larger.',[r'$15\text{ cm}^2$',r'$9\text{ cm}^2$',r'$25\text{ cm}^2$',r'$45\text{ cm}^2$'],3,5*9==45),
('13.2',r'In a right-angled triangle, $\sin\theta=0.6$. Find $\cos\theta$.',['0.4','0.8','0.75','1.33'],1,abs(sqrt(1-.36)-.8)<1e-9),
('13.4',r'From a point 20 m from the foot of a tower, the angle of elevation of the top is $45^\circ$. Find the height of the tower.',['20 m','10 m','28.3 m','40 m'],0,abs(20*tan(pi/4)-20)<1e-9),
('13.1',r'The bearing of $A$ from $B$ is $070^\circ$. Find the bearing of $B$ from $A$.',[r'$070^\circ$',r'$110^\circ$',r'$250^\circ$',r'$290^\circ$'],2,70+180==250),
('12.12',r'Find the volume of a cone of radius 7 cm and height 6 cm. Use $\pi=\frac{22}7$.',[r'$154\text{ cm}^3$',r'$308\text{ cm}^3$',r'$616\text{ cm}^3$',r'$924\text{ cm}^3$'],1,P*49*6/3==308),
('12.13',r'Find the surface area of a sphere of radius 7 cm. Use $\pi=\frac{22}7$.',[r'$154\text{ cm}^2$',r'$308\text{ cm}^2$',r'$462\text{ cm}^2$',r'$616\text{ cm}^2$'],3,4*P*49==616),
('11.8',r'To construct an angle of $45^\circ$, you bisect an angle of',[r'$30^\circ$',r'$60^\circ$',r'$90^\circ$',r'$120^\circ$'],2,90/2==45),
('11.9','The locus of points equidistant from two fixed points $A$ and $B$ is',['the perpendicular bisector of $AB$','a circle with centre $A$','a line parallel to $AB$','the bisector of an angle'],0,True),
('14.4','Find the midpoint of the class 20--29.',['24','24.5','25','29.5'],1,(20+29)/2==24.5),
('14.7','Two coins are tossed. Find P(two tails).',[r'$\frac14$',r'$\frac12$',r'$\frac34$',r'$\frac13$'],0,F(1,2)**2==F(1,4)),
('1.4','Find the LCM of 9, 12 and 15.',['180','360','90','60'],0,lcm(9,12,15)==180),
('5.9','Write 3.14159 correct to 2 significant figures.',['3.1','3.14','3.0','3.142'],0,round(3.14159,1)==3.1),
('9.4',r'Write $1011_{\text{two}}$ in base ten.',['9','10','11','13'],2,int('1011',2)==11),
('2.3','Work out $-7+12-(-3)$.',['2','$-2$','22','8'],3,-7+12+3==8),
('2.4',r'Work out $(-6)\times(-4)\div(-3)$.',['$-8$','8','$-2$','2'],0,-6*-4/-3==-8),
('3.4','Simplify $5x-3y-2x+7y$.',['$3x-4y$','$3x+4y$','$7x+4y$','$3x-10y$'],1,expand(5*x-3*y-2*x+7*y)==3*x+4*y),
('3.5','Solve $4(x-2)=3(x+1)$.',['5','7','11','$-11$'],2,solve(4*(x-2)-3*(x+1))==[11]),
('6.6',f'{Nn}45,000 is shared in the ratio $2:3:4$. Find the smallest share.',[Nn+'10,000',Nn+'15,000',Nn+'20,000',Nn+'5,000'],0,45000//9*2==10000),
('7.5',f'Find the simple interest on {Nn}20,000 at 5\\% per year for 3 years.',[Nn+'300',Nn+'3,000',Nn+'23,000',Nn+'1,000'],1,20000*.15==3000),
('11.4',r'Two interior angles of a triangle are $40^\circ$ and $75^\circ$. Find the exterior angle at the third vertex.',[r'$65^\circ$',r'$105^\circ$',r'$115^\circ$',r'$140^\circ$'],2,40+75==115),
('11.3',r'One of a pair of alternate angles between parallel lines is $68^\circ$. Find the other.',[r'$68^\circ$',r'$112^\circ$',r'$22^\circ$',r'$136^\circ$'],0,True),
('11.6','Find the sum of the interior angles of a pentagon.',[r'$360^\circ$',r'$450^\circ$',r'$540^\circ$',r'$720^\circ$'],2,3*180==540),
('5.8','The shorter sides of a right-angled triangle are 5 cm and 12 cm. Find the hypotenuse.',['17 cm','13 cm','7 cm','15 cm'],1,hypot(5,12)==13),
('12.10',r'A prism has cross-section area $12\text{ cm}^2$ and length 10 cm. Find its volume.',[r'$22\text{ cm}^3$',r'$60\text{ cm}^3$',r'$100\text{ cm}^3$',r'$120\text{ cm}^3$'],3,12*10==120),
('12.11',r'Find the volume of a cylinder of radius 7 cm and height 10 cm. Use $\pi=\frac{22}7$.',[r'$440\text{ cm}^3$',r'$154\text{ cm}^3$',r'$1{,}540\text{ cm}^3$',r'$4{,}620\text{ cm}^3$'],2,P*490==1540),
('1.8','Find the mode of 2, 3, 3, 5, 5, 5, 7.',['3','4.3','5','7'],2,mode([2,3,3,5,5,5,7])==5),
('8.1','In which quadrant is the point $(-2,3)$?',['first','second','third','fourth'],1,True),
('8.2','Find $y$ on the line $y=2x-1$ when $x=3$.',['5','7','6','4'],0,2*3-1==5),
('10.1','Factorise $6x^2-9x$ completely.',['$3x(2x-3)$','$3(2x^2-3x)$','$x(6x-9)$','$6x(x-9)$'],0,expand(3*x*(2*x-3))==6*x**2-9*x),
('5.5','Express 0.85 as a fraction in its lowest terms.',[r'$\frac{17}{20}$',r'$\frac{85}{10}$',r'$\frac45$',r'$\frac{17}2$'],0,F('0.85')==F(17,20)),
('9.1',r'Simplify $2^3\times 2^4\div 2^5$.',['2','4','8','16'],1,2**7//2**5==4),
('9.2','Find the value of $2^0+2^{-1}$.',['1.5','0.5','2','1'],0,1+.5==1.5),
('6.10','$y$ varies inversely as $x$, and $y=6$ when $x=4$. Find $y$ when $x=8$.',['12','2','3','48'],2,24/8==3),
('10.3','Expand $(x-3)(x+5)$.',['$x^2-2x-15$','$x^2+2x-15$','$x^2+2x+15$','$x^2-15$'],1,expand((x-3)*(x+5))==x**2+2*x-15),
('7.8',f'A trader buys goods for {Nn}8,000 and sells them at a loss of 15\\%. Find the selling price.',[Nn+'6,800',Nn+'9,200',Nn+'1,200',Nn+'7,200'],0,8000*.85==6800),
('12.5','Find the area of a trapezium with parallel sides 6 cm and 10 cm and height 5 cm.',[r'$40\text{ cm}^2$',r'$80\text{ cm}^2$',r'$30\text{ cm}^2$',r'$300\text{ cm}^2$'],0,(6+10)/2*5==40),
('11.5','The angles of a quadrilateral are $2x$, $3x$, $4x$ and $x$. Find $x$.',[r'$36^\circ$',r'$30^\circ$',r'$40^\circ$',r'$18^\circ$'],0,360/10==36),
('12.6',r'Find the area of a circle of diameter 42 cm. Use $\pi=\frac{22}7$.',[r'$1{,}386\text{ cm}^2$',r'$132\text{ cm}^2$',r'$693\text{ cm}^2$',r'$5{,}544\text{ cm}^2$'],0,P*21**2==1386),
('1.8','Find the median of 4, 9, 2, 7, 5, 8 and 3.',['5','6','7','4'],0,median([4,9,2,7,5,8,3])==5),
('14.6','A bag holds 4 red and 6 white beads. A bead is picked at random. Find the probability that it is white.',[r'$\frac35$',r'$\frac25$',r'$\frac3{10}$',r'$\frac23$'],0,F(6,10)==F(3,5)),
]
T1=[
('9.4, 9.6',r'(a) Convert $101101_{\text{two}}$ to base ten. \quad (b) Add $342_{\text{five}}+134_{\text{five}}$.',r'(a) 45; (b) $1031_{\text{five}}$',int('101101',2)==45 and int('342',5)+int('134',5)==int('1031',5)),
('9.8, 9.9',r'(a) Simplify $\log 8+\log 125-\log 10$. \quad (b) Solve $2^{x+1}=32$.',r'(a) 2; (b) $x=4$',8*125/10==100 and 2**5==32),
('7.9',f'A phone bought for {Nn}80,000 depreciates by 15\\% each year. Find its value after 2 years.',Nn+'57,800',F(80000)*F(85,100)**2==57800),
('10.9, 10.5','(a) Solve $3x+2y=12$ and $5x-2y=4$. \\quad (b) Factorise $6x^2-x-2$.','(a) $x=2$, $y=3$; (b) $(3x-2)(2x+1)$',solve([3*x+2*y-12,5*x-2*y-4])=={x:2,y:3} and expand((3*x-2)*(2*x+1))==6*x**2-x-2),
('3.10',r'Given $s=\frac12at^2$, make $t$ the subject ($t$ is positive). Find $t$ when $s=100$ and $a=8$.',r'$t=\sqrt{\frac{2s}{a}}$; $t=5$',sqrt(200/8)==5),
('5.8, 13.3, 13.4',r'(a) A ladder 10 m long leans against a wall with its foot 6 m from the wall. Find (i) how high up the wall it reaches, (ii) the angle it makes with the ground. \quad (b) From the top of a cliff 45 m high, the angle of depression of a boat is $30^\circ$. How far is the boat from the foot of the cliff?',r'(a) (i) 8 m, (ii) $53.1^\circ$; (b) 77.9 m',sqrt(64)==8 and round(degrees(acos(.6)),1)==53.1 and round(45/tan(radians(30)),1)==77.9),
('12.12, 14.4',r'(a) A cone has radius 6 cm and height 8 cm. Find its slant height, its curved surface area and its volume. Use $\pi=\frac{22}7$. \quad (b) The marks of 20 pupils are grouped: 0--9 (3), 10--19 (7), 20--29 (6), 30--39 (4). Estimate the mean mark and state the modal class.',r'(a) 10 cm; $188.6\text{ cm}^2$; $301.7\text{ cm}^3$; (b) 20; 10--19',hypot(6,8)==10 and round(float(P*60),1)==188.6 and round(float(P*36*8/3),1)==301.7 and (4.5*3+14.5*7+24.5*6+34.5*4)/20==20),
]
# ---------- JSCE practice exam 2 (new) ----------
J2=[
('1.10','Write MMXLIV as an ordinary number.',['2,044','2,064','2,046','2,144'],0,2000+40+4==2044),
('1.5',r'Work out $48-6\times(5+2)$.',['294','6','20','90'],1,48-42==6),
('1.4','Express 360 as a product of prime factors.',[r'$2^3\times 3^2\times 5$',r'$2^2\times 3^2\times 10$',r'$2^3\times 3\times 15$',r'$2^4\times 3\times 5$'],0,8*9*5==360),
('1.12','Two bells ring every 15 minutes and every 20 minutes. They ring together at 8:00. When do they next ring together?',['8:35','9:00','9:20','8:45'],1,lcm(15,20)==60),
('2.2','The temperature is $-4$ degrees. It rises by 11 degrees. What is it now?',['15 degrees','$-7$ degrees','7 degrees','$-15$ degrees'],2,-4+11==7),
('4.7',r'Simplify $\frac12+\frac34\times\frac23$.',['1',r'$\frac56$',r'$\frac12$',r'$\frac{11}{12}$'],0,F(1,2)+F(3,4)*F(2,3)==1),
('4.10',r'Ada spent $\frac13$ of her money on a book and $\frac12$ of what was left on food. What fraction of her money is left?',[r'$\frac16$',r'$\frac13$',r'$\frac12$',r'$\frac23$'],1,F(2,3)*F(1,2)==F(1,3)),
('4.9','Which fraction is the greatest?',[r'$\frac23$',r'$\frac35$',r'$\frac34$',r'$\frac7{10}$'],2,max(F(2,3),F(3,5),F(3,4),F(7,10))==F(3,4)),
('5.4',r'Work out $7.2\div 0.09$.',['8','80','0.8','800'],1,F('7.2')/F('0.09')==80),
('5.9','Write 0.0070452 correct to 3 significant figures.',['0.007','0.00705','0.00704','0.0070'],1,round(.0070452,5)==.00705),
('5.10','Which number is irrational?',[r'$\sqrt{49}$',r'$\frac{22}7$',r'$\sqrt{12}$',r'$0.\overline{3}$'],2,sqrt(12)%1!=0 and sqrt(49)==7),
('5.5',r'Write $0.\overline{45}$ as a fraction in its lowest terms.',[r'$\frac9{20}$',r'$\frac5{11}$',r'$\frac45$',r'$\frac{45}{100}$'],1,F(45,99)==F(5,11)),
('9.3',r'Work out $(3\times 10^4)\times(2\times 10^3)$ in standard form.',[r'$6\times 10^7$',r'$6\times 10^{12}$',r'$5\times 10^7$',r'$6\times 10^1$'],0,30000*2000==6*10**7),
('9.4','Write 45 in base two.',['101011','101101','110101','100101'],1,int('101101',2)==45),
('9.6',r'Add $1011_{\text{two}}+110_{\text{two}}$.',[r'$10001_{\text{two}}$',r'$10011_{\text{two}}$',r'$1121_{\text{two}}$',r'$11001_{\text{two}}$'],0,int('1011',2)+int('110',2)==int('10001',2)),
('9.2',r'Evaluate $8^{\frac23}$.',['4','6',r'$\frac{16}3$','16'],0,round(8**(2/3))==4),
('9.8',r'Simplify $\log_2 24-\log_2 3$.',['3','8','21','4'],0,2**3==24//3),
('9.9','Solve $3^{x}=81$.',['3','4','9','27'],1,3**4==81),
('6.7','6 workers build a wall in 10 days. How long would 15 workers take at the same rate?',['4 days','25 days','6 days','5 days'],0,60/15==4),
('6.9',r'A map scale is $1:50{,}000$. Two towns are 6 cm apart on the map. What is the real distance?',['3 km','30 km','300 m','12 km'],0,6*50000/100/1000==3),
('6.8','A car travels 90 km in 1 h 30 min. Find its average speed.',['60 km/h','135 km/h','45 km/h','90 km/h'],0,90/1.5==60),
('6.11','$z$ varies jointly as $x$ and $y$. $z=24$ when $x=2$ and $y=3$. Find $z$ when $x=5$ and $y=4$.',['80','60','48','120'],0,24/6*20==80),
('7.7',f'After a 20\\% increase a bag costs {Nn}6,000. What did it cost before?',[Nn+'4,800',Nn+'5,000',Nn+'7,200',Nn+'5,800'],1,6000/1.2==5000),
('7.3',f'A football boot marked {Nn}15,000 has a 10\\% discount. Find the price paid.',[Nn+'1,500',Nn+'13,500',Nn+'14,000',Nn+'16,500'],1,15000*.9==13500),
('7.8',f'By selling a radio for {Nn}9,200 a trader makes a profit of 15\\%. Find the cost price.',[Nn+'7,820',Nn+'8,000',Nn+'8,200',Nn+'10,580'],1,abs(9200/1.15-8000)<1e-6),
('3.6',r'Solve $\frac{x}{3}+\frac{x}{2}=10$.',['12','6','60','10'],0,solve(x/3+x/2-10)==[12]),
('3.7','The sum of three consecutive whole numbers is 72. Find the largest.',['23','24','25','26'],2,23+24+25==72),
('3.10','Make $h$ the subject of $V=lbh$.',[r'$h=\frac{V}{lb}$','$h=V-lb$',r'$h=\frac{lb}{V}$','$h=Vlb$'],0,120/(6*5)==4),
('3.11','Solve $5x-3\\ge 12$.',['$x\\ge 3$','$x\\le 3$','$x\\ge 1.8$','$x\\ge 15$'],0,all((5*k-3>=12)==(k>=3) for k in range(-9,9))),
('10.5','Factorise $x^2-49$.',['$(x-7)^2$','$(x-7)(x+7)$','$(x+7)^2$','$x(x-49)$'],1,expand((x-7)*(x+7))==x**2-49),
('10.2','Factorise $ax+ay+3x+3y$.',['$(a+3)(x+y)$','$(a+x)(3+y)$','$a(x+y)+3$','$3a(x+y)$'],0,expand((a+3)*(x+y))==expand(a*x+a*y+3*x+3*y)),
('10.6',r'Simplify $\frac{x}{4}+\frac{x}{6}$.',[r'$\frac{x}{10}$',r'$\frac{5x}{12}$',r'$\frac{2x}{10}$',r'$\frac{x}{12}$'],1,simplify(x/4+x/6-5*x/12)==0),
('10.7','Solve $x^2+x-12=0$.',['$x=3$ or $x=-4$','$x=-3$ or $x=4$','$x=3$ or $x=4$','$x=6$ or $x=-2$'],0,set(solve(x**2+x-12))=={3,-4}),
('10.11',f'2 pens and 3 books cost {Nn}1,900. 1 pen and 3 books cost {Nn}1,700. Find the cost of one book.',[Nn+'200',Nn+'500',Nn+'600',Nn+'400'],1,2*200+1500==1900 and 200+1500==1700),
('8.2','What is the gradient of the line through $(1,2)$ and $(4,11)$?',['3','9',r'$\frac13$','4'],0,9/3==3),
('8.4','On a distance-time graph, a flat (horizontal) line means the object is',['speeding up','stopped','going home','slowing down'],1,True),
('11.2',r'Three angles on a straight line are $50^\circ$, $x$ and $70^\circ$. Find $x$.',[r'$60^\circ$',r'$240^\circ$',r'$120^\circ$',r'$90^\circ$'],0,180-120==60),
('11.6',r'Each exterior angle of a regular polygon is $40^\circ$. How many sides has it?',['8','9','10','12'],1,360/40==9),
('11.7','How many lines of symmetry has a rectangle that is not a square?',['1','2','4','0'],1,True),
('11.12','A 2 m stick has a shadow of 3 m. At the same time a tree has a shadow of 12 m. How tall is the tree?',['8 m','18 m','11 m','6 m'],0,2/3*12==8),
('11.11','Which of these does \\emph{not} prove that two triangles are congruent?',['SSS','SAS','AAA','ASA'],2,True),
('12.2','A film starts at 18:45 and lasts 1 h 50 min. When does it end?',['20:35','19:95','20:25','21:35'],0,(18*60+45+110)==20*60+35),
('12.7',r'Find the length of an arc of a circle of radius 21 cm with an angle of $60^\circ$. Use $\pi=\frac{22}7$.',['22 cm','11 cm','132 cm','231 cm'],0,2*P*21/6==22),
('12.9','Find the total surface area of a cuboid 5 cm by 4 cm by 3 cm.',[r'$60\text{ cm}^2$',r'$47\text{ cm}^2$',r'$94\text{ cm}^2$',r'$120\text{ cm}^2$'],2,2*(20+15+12)==94),
('12.12','A square pyramid has base side 6 cm and height 10 cm. Find its volume.',[r'$360\text{ cm}^3$',r'$120\text{ cm}^3$',r'$60\text{ cm}^3$',r'$180\text{ cm}^3$'],1,36*10/3==120),
('13.2',r'In a right-angled triangle the hypotenuse is 12 cm and one angle is $30^\circ$. Find the side opposite that angle.',['6 cm','10.4 cm','24 cm','4 cm'],0,round(12*sin(radians(30)),9)==6),
('14.3','The numbers 1, 2, 3 and 4 occur 2, 3, 4 and 1 times. Find the mean.',['2.4','2.5','10','2'],0,(2+6+12+4)/10==2.4),
('14.5','In a class of 30, 18 play football, 15 play basketball and 8 play both. How many play neither?',['5','3','8','0'],0,30-(18+15-8)==5),
('14.7','Two fair dice are thrown. Find the probability that the total is 7.',[r'$\frac16$',r'$\frac1{12}$',r'$\frac7{36}$',r'$\frac1{36}$'],0,F(sum(i+j==7 for i in range(1,7) for j in range(1,7)),36)==F(1,6)),
('14.6','A bag has 3 red, 4 blue and 5 green balls. One is picked at random. Find P(not blue).',[r'$\frac13$',r'$\frac23$',r'$\frac14$',r'$\frac34$'],1,F(8,12)==F(2,3)),
]
T2=[
('1.4, 4.7',r'(a) Find the HCF and the LCM of 48 and 180. \quad (b) Simplify $2\frac12\div\left(1\frac34-\frac12\right)$.','(a) HCF 12, LCM 720; (b) 2',gcd(48,180)==12 and lcm(48,180)==720 and F(5,2)/(F(7,4)-F(1,2))==2),
('9.6, 9.3',r'(a) Work out $1101_{\text{two}}\times 11_{\text{two}}$. \quad (b) Work out $(8.4\times 10^5)\div(2.1\times 10^{-2})$ in standard form.',r'(a) $100111_{\text{two}}$; (b) $4\times 10^7$',int('1101',2)*3==int('100111',2) and F(840000)/F('0.021')==4*10**7),
('7.8, 7.5',f'(a) A trader buys 40 balls for {Nn}60,000 and sells each for {Nn}1,800. Find the profit percent. \\quad (b) She saves the profit for 2 years at 8\\% simple interest per year. How much will she have?',f'(a) 20\\%; (b) {Nn}13,920',40*1800-60000==12000 and F(12000,60000)==F(1,5) and 12000*116==1392000),
('10.10, 8.2','(a) Copy and complete a table for $y=x+1$ and $y=5-x$ with $x=0,1,2,3$. \\quad (b) Draw both lines on one grid. \\quad (c) Use your graph to solve the two equations.','(a) 1, 2, 3, 4 and 5, 4, 3, 2; (c) $x=2$, $y=3$',solve([y-x-1,y-5+x])=={x:2,y:3}),
('10.7, 3.7',r'A rectangular garden is 3 m longer than it is wide. Its area is $40\text{ m}^2$. (a) Write an equation for the width $x$. \quad (b) Solve it. \quad (c) Find the perimeter.','(a) $x(x+3)=40$; (b) $x=5$ ($x=-8$ is not possible); (c) 26 m',set(solve(x*(x+3)-40))=={5,-8} and 2*(5+8)==26),
('13.5, 11.10',r'A boat sails 6 km due north and then 8 km due east. (a) Draw a scale drawing. \quad (b) How far is it from the start? \quad (c) Find its bearing from the start, to the nearest degree.',r'(b) 10 km; (c) $053^\circ$',hypot(6,8)==10 and round(degrees(atan(8/6)))==53),
('14.3, 14.6',r'The goals scored in 20 matches were: 0 goals (4 matches), 1 (6), 2 (5), 3 (3), 4 (2). Find (a) the mode, \quad (b) the median, \quad (c) the mean, \quad (d) the probability that a match chosen at random had more than 2 goals.',r'(a) 1; (b) 1.5; (c) 1.65; (d) $\frac14$',(lambda L:(mode(L),median(L),mean(L),F(sum(v>2 for v in L),20))==(1,1.5,1.65,F(1,4)))([0]*4+[1]*6+[2]*5+[3]*3+[4]*2)),
]
# ---------- America: ready for Algebra 1? ----------
D=[('A. Whole numbers and integers',[
('1.1','Write 4,070,305 in words.','four million, seventy thousand, three hundred five',True),
('1.2','$8{,}003-4{,}678$','3,325',8003-4678==3325),
('1.3',r'$7{,}236\div 12$','603',7236/12==603),
('1.4','Find the GCF and the LCM of 24 and 36.','GCF 12, LCM 72',gcd(24,36)==12 and lcm(24,36)==72),
('1.5',r'$30-2\times(3+4)+6\div 3$','18',30-14+2==18),
('1.14',r'Find $\sqrt{144}$ and $2^3$.','12 and 8',12**2==144),
('2.2, 2.3','$-9+4$ and $-3-(-8)$','$-5$ and 5',-9+4==-5 and -3+8==5),
('2.4, 2.5',r'$(-4)^2+(-18)\div 3$','10',16-6==10)]),
('B. Fractions and decimals',[
('4.1',r'Simplify $\frac{42}{56}$.',r'$\frac34$',F(42,56)==F(3,4)),
('4.4',r'$\frac56-\frac38$',r'$\frac{11}{24}$',F(5,6)-F(3,8)==F(11,24)),
('4.2, 4.3',r'$\frac49\times\frac38$ and $\frac56\div\frac{10}3$',r'$\frac16$ and $\frac14$',F(4,9)*F(3,8)==F(1,6) and F(5,6)/F(10,3)==F(1,4)),
('4.5, 4.6',r'$2\frac13+1\frac34$ and $1\frac12\times 2\frac23$',r'$4\frac1{12}$ and 4',F(7,3)+F(7,4)==4+F(1,12) and F(3,2)*F(8,3)==4),
('5.2, 5.3',r'$12.5-3.78$ and $0.4\times 1.25$','8.72 and 0.5',F('12.5')-F('3.78')==F('8.72') and F('0.4')*F('1.25')==F('0.5')),
('5.4',r'$8.4\div 0.07$','120',F('8.4')/F('0.07')==120),
('5.5',r'Write $\frac58$ as a decimal and 0.36 as a fraction in lowest terms.',r'0.625 and $\frac9{25}$',F(5,8)==F('0.625') and F('0.36')==F(9,25)),
('5.9','Round 4.0762 to 2 decimal places and to 2 significant figures.','4.08 and 4.1',round(4.0762,2)==4.08 and round(4.0762,1)==4.1)]),
('C. Ratios and percents',[
('6.1','A car uses 12 gallons of gas to go 384 miles. How many miles does it go on 1 gallon?','32 miles',384/12==32),
('6.2',r'Solve $\frac{x}{15}=\frac{8}{12}$.','$x=10$',8*15/12==10),
('6.6',r'Share \$60 in the ratio $2:3$.',r'\$24 and \$36',60*2/5==24),
('6.8','A bus travels 135 miles in 2 h 30 min. Find its average speed.','54 miles per hour',135/2.5==54),
('7.1',r'Write 45\% as a fraction in lowest terms and as a decimal.',r'$\frac9{20}$ and 0.45',F(45,100)==F(9,20)),
('7.3',r'Basketball shoes cost \$80. They are 25\% off. Find the sale price.',r'\$60',80*.75==60),
('7.4',r'A price goes from \$40 to \$50. Find the percent increase.',r'25\%',10/40==.25),
('7.5',r'Find the simple interest on \$500 at 4\% per year for 3 years.',r'\$60',500*.12==60)]),
('D. Expressions and equations',[
('3.1','Write as an expression: seven less than twice $n$.','$2n-7$',True),
('3.2','Find $3a^2-b$ when $a=-2$ and $b=5$.','7',3*4-5==7),
('3.3, 3.4','Simplify $4(2x-3)-3x+7$.','$5x-5$',expand(4*(2*x-3)-3*x+7)==5*x-5),
('3.5','Solve $5x-8=2x+13$.','$x=7$',solve(5*x-8-2*x-13)==[7]),
('3.6',r'Solve $\frac{x}{4}-\frac{x}{6}=3$.','$x=36$',solve(x/4-x/6-3)==[36]),
('3.7','A number is doubled and then 9 is added. The answer is 31. Write an equation and solve it.','$2n+9=31$; $n=11$',2*11+9==31),
('3.8',r'Find the next number and the rule for the $n$th term: 5, 8, 11, 14, \ldots','17; $3n+2$',[3*k+2 for k in range(1,6)]==[5,8,11,14,17]),
('3.11','Solve $7-2x>1$.','$x<3$',all((7-2*k>1)==(k<3) for k in range(-9,9)))]),
('E. Exponents, graphs and more algebra',[
('9.1',r'Simplify $x^3\cdot x^4$ and $\frac{x^8}{x^2}$.','$x^7$ and $x^6$',True),
('9.2',r'Find $5^0$ and $2^{-3}$.',r'1 and $\frac18$',F(1,8)==F(2)**-3),
('9.3','Write 0.00042 in scientific notation.',r'$4.2\times 10^{-4}$',F('0.00042')==F('4.2')/10**4),
('8.1','Which quadrant holds the point $(4,-3)$?','Quadrant IV',True),
('8.2','Find the slope of the line through $(2,1)$ and $(5,7)$.','2',6/3==2),
('10.1','Factor $12x+18$ completely.','$6(2x+3)$',expand(6*(2*x+3))==12*x+18),
('10.3','Multiply $(x+4)(x-6)$.','$x^2-2x-24$',expand((x+4)*(x-6))==x**2-2*x-24),
('10.8, 10.9','Solve $x+y=10$ and $x-y=4$.','$x=7$, $y=3$',solve([x+y-10,x-y-4])=={x:7,y:3})]),
('F. Geometry, measurement and data',[
('11.2, 11.3',r'Two parallel lines are cut by a third line. One angle is $115^\circ$. Find the angle beside it on the same straight line.',r'$65^\circ$',180-115==65),
('11.4',r'Two angles of a triangle are $38^\circ$ and $72^\circ$. Find the third.',r'$70^\circ$',180-110==70),
('5.8','The legs of a right triangle are 9 ft and 12 ft. Find the hypotenuse.','15 ft',hypot(9,12)==15),
('12.5','Find the area of a triangle with base 14 in. and height 9 in.',r'$63\text{ in.}^2$',63==14*9/2),
('12.6',r'Find the circumference and the area of a circle of radius 10 cm. Use $\pi=3.14$.',r'62.8 cm and $314\text{ cm}^2$',True),
('12.10','Find the volume of a box 8 in. by 5 in. by 3 in.',r'$120\text{ in.}^3$',120==8*5*3),
('1.8','Find the mean, the median and the range of 6, 9, 4, 9, 7.','7, 7 and 5',mean([6,9,4,9,7])==7 and median([6,9,4,9,7])==7 and 9-4==5),
('14.6','A bag has 5 red and 3 blue marbles. One is picked without looking. Find the probability that it is blue.',r'$\frac38$',True)])]
for name,L in(('CE',CE),('J1',J1),('J2',J2)):
    for i,(t,q,o,c,k) in enumerate(L,1):
        assert k is True or k==True,(name,i,q); assert len(set(o))==4
for L in[T1,T2]+[s[1] for s in D]:
    for t,q,an,k in L: assert k==True,q
topics={l.split('\t')[0] for l in open('contents.tsv')}
for L in[CE,J1,J2,T1,T2]+[s[1] for s in D]:
    for r in L:
        for t in r[0].split(','): assert t.strip() in topics,r
print(len(CE),len(J1),len(J2),len(T1),len(T2),sum(len(s[1]) for s in D),'questions checked')
import random
def spread(L,seed):   # the right answers fall evenly on A, B, C and D, never more than 3 the same in a row
    R=random.Random(seed);n=len(L)
    while True:
        T=[i%4 for i in range(n)];R.shuffle(T)
        if all(len(set(T[i:i+4]))>1 for i in range(n-3)):break
    out=[]
    for (t,q,o,c,k),w in zip(L,T):
        o=list(o);o[c],o[w]=o[w],o[c];out.append((t,q,o,w,k))
    return out
bad=[o for L in(CE,J1,J2) for _,_,o,_,_ in L if any('these' in str(v) or 'above' in str(v) for v in o)];assert not bad,bad
CE,J1,J2=spread(CE,1),spread(J1,2),spread(J2,3)
def obj(L): return '\n'.join(f'\\q{{{t}}}{{{q}\\opts'+''.join(f'{{{v}}}' for v in o)+f'}}{{\\textsf{{\\textbf{{{"ABCD"[c]}}}}}\\enspace {o[c]}}}' for t,q,o,c,k in L)
def th(L): return '\n'.join(f'\\q{{{t}}}{{{q}}}{{{an}}}' for t,q,an,k in L)
two=lambda s:'\\begin{multicols}{2}\\raggedcolumns\n'+s+'\n\\end{multicols}'
key=lambda tag:f'\\backsub{{Answers and Lessons to Review}}The orange number is the lesson. If you missed the question, study that lesson again, then try the question once more.\\par\\vspace{{6pt}}\\showanswers{{{tag}}}'
open('back/exam_ng.tex','w').write(r'''\backpart{Get Ready for Your Examinations}
This book teaches the topics of Primary 1 to JSS 3. These papers help you find what you already know and what to study again.
\begin{enumerate}[leftmargin=1.6em,itemsep=4pt]
\item Sit in a quiet place. Set a timer. Do not use a calculator unless the question needs sines, cosines or tangents.
\item Do every question. Mark the ones you guessed.
\item Check your answers. Each answer names the lesson to study again.
\item Study those lessons. After one week, try the paper again.
\end{enumerate}
The Common Entrance is for Primary 6. The JSCE, also called the BECE, is for JSS 3. The number of questions and the time can change from year to year, so ask your school for this year's instructions.
\startexam{ce}\backsub{Common Entrance Practice Paper}Forty questions. Allow 80 minutes. Do not use a calculator.
'''+two(obj(CE))+'\n'+key('ce')+r'''
\startexam{j1}\backsub{JSCE (BECE) Practice Examination 1, Paper 1: Objective}Answer all 50 questions. Allow 1 hour.
'''+two(obj(J1))+r'''
\backsub{JSCE (BECE) Practice Examination 1, Paper 2: Theory}Answer any five questions (51 to 57). Allow 1 hour 30 minutes. Show all your working.\par
'''+th(T1)+'\n'+key('j1')+r'''
\startexam{j2}\backsub{JSCE (BECE) Practice Examination 2, Paper 1: Objective}Answer all 50 questions. Allow 1 hour.
'''+two(obj(J2))+r'''
\backsub{JSCE (BECE) Practice Examination 2, Paper 2: Theory}Answer any five questions (51 to 57). Allow 1 hour 30 minutes. Show all your working.\par
'''+th(T2)+'\n'+key('j2')+'\n')
s=r'''\backpart{Are You Ready for Algebra 1?}
Take this test before you start Volume 2. It has 6 parts with 8 questions each. It shows you what is strong and what needs one more look.
\begin{enumerate}[leftmargin=1.6em,itemsep=4pt]
\item Take one or two parts a day. Show your work. Do not use a calculator.
\item Check your answers. Each answer names the lesson it comes from.
\item Fill in the table. If you missed any question, study that lesson again and do its practice.
\item If you scored 5 or less in a part, study all the lessons of that part, then take the part again.
\item When every part is 7 or 8, you are ready for Volume 2: Algebra 1 and 2.
\end{enumerate}
\begin{center}\renewcommand{\arraystretch}{1.6}\begin{tabular}{|l|c|c|}\hline\rowcolor{tint}\textbf{Part}&\textbf{First try, out of 8}&\textbf{Second try, out of 8}\\\hline
'''+''.join(f'{t}&&\\\\\\hline\n' for t,_ in D)+r'''\end{tabular}\end{center}
Go by mastery, not by age. Some students are ready at 10 and some at 14. What matters is that the foundation is solid.
\startexam{dg}\backsub{Diagnostic Test}
'''
for t,L in D: s+=f'\\room{{10\\baselineskip}}\\skill{{{t}}}\n'+two(th(L))+'\n'
open('back/exam_us.tex','w').write(s+key('dg')+'\n')
