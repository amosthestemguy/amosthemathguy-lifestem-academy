# made by exams/act/make.py from exams/act/src/t2.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# (Underline 39) Which choice makes the sentence most grammatically acceptable?
T('the air is at',lambda A:(30+40==70),['No Change', 'the air had been at', 'the air being at'])
# (Underline 46) The writer wants to show how useful the system is. Which choice does this best?
T('No Change',lambda A:(2**6-1==63),["He used his father's tools to make the dots.", 'It was his own idea.', 'It was made in the same year as other codes.'])
# On a map, 2 cm stands for 15 km. Two towns are 7 cm apart on the map. How many kilometers apart are they?
T('52.5',lambda A:(7*15/2),['105', '37.5', '30'])
# Solve $\frac{x}{3}+\frac{x}{4}=14$.
T('24',lambda A:(solve(x/3+x/4-14,x)[0]),['98', '49', '12'])
# Two parallel lines are cut by a third line. One angle is $3x+10$ degrees. The matching (corresponding) angle is $5x-32$ degrees. What is $x$?
T('21',lambda A:(solve(3*x+10-5*x+32,x)[0]),['73', '25.25', '11'])
# What is the domain of $f(x)=\sqrt{2x-6}$?
T('$x\\geq3$',lambda A:(2*3-6==0),['$x\\geq-3$', '$x>6$', '$x\\neq3$'])
# What is the median of 7, 15, 3, 9, 12, 4?
T('8',lambda A:(median([7,15,3,9,12,4])),['9', '8.5', '7'])
# A shop buys a lamp for \$40 and adds 60\%. Later it sells the lamp at 25\% off. What is the profit?
T('\\$8',lambda A:(40*1.6*.75-40),['\\$14', '\\$24', '\\$16'])
# Which is equal to $\dfrac{6\times10^{8}}{1.5\times10^{-3}}$?
T('$4\\times10^{11}$',lambda A:(6*10**8*1000/Rational(3,2)),['$4\\times10^{5}$', '$9\\times10^{5}$', '$4\\times10^{-24}$'])
# Which line is perpendicular to $y=\frac23x+1$ and passes through $(4,1)$?
T('$y=-\\frac32x+7$',lambda A:(Rational(-3,2)*4+7==1),['$y=-\\frac32x+1$', '$y=\\frac32x-5$', '$y=\\frac23x-\\frac53$'])
# What is the greatest common factor of 84 and 126?
T('42',lambda A:(gcd(84,126)),['21', '14', '252'])
# Two similar triangles have matching sides of 6 and 15. The smaller has perimeter 20. What is the perimeter of the larger?
T('50',lambda A:(20*15/6),['29', '8', '125'])
# In a geometric sequence the first term is 5 and the fourth term is 40. What is the sixth term?
T('160',lambda A:(5*2**5),['80', '320', '75'])
# 18 is 45\% of which number?
T('40',lambda A:(18/.45),['8.1', '25.5', '4'])
# Which is a factor of $x^2-3x-28$?
T('$x-7$',lambda A:((x**2-3*x-28).subs(x,7)==0),['$x+7$', '$x-4$', '$x-14$'])
# The probability of rain is 0.3 on Saturday and 0.4 on Sunday, and the two days do not affect each other. What is the probability of rain on both days?
T('0.12',lambda A:(.3*.4),['0.7', '0.1', '0.58'])
# What is $27^{2/3}$?
T('9',lambda A:(9**3==27**2),['18', '6', '81'])
# A cylinder with radius 3 and height 10 is filled with water. All the water is poured into a box with a base of 6 by 5. How deep is the water in the bo
T('9.4',lambda A:(round(float(3*pi),1)),['3.1', '6.0', '28.3'])
# What are the solutions of $3x^2-10x-8=0$?
T('4 and $-\\frac23$',lambda A:(set(solve(3*x**2-10*x-8,x))=={4,Rational(-2,3)}),['$-4$ and $\\frac23$', '2 and $-\\frac43$', '8 and $-\\frac13$'])
# $\log_2 6+\log_2\frac{16}{3}={}$?
T('5',lambda A:(simplify(log(6,2)+log(Rational(16,3),2)-5)==0),['32', '$\\log_2\\frac{34}{3}$', '8'])
# A car uses 8 liters of fuel for each 100 km. Fuel costs \$1.50 a liter. What does the fuel for 350 km cost?
T('\\$42',lambda A:(3.5*8*1.5),['\\$28', '\\$52.50', '\\$65.63'])
# A ladder of 8 m makes an angle of $65^\circ$ with the ground. How high up the wall does it reach?
T('$8\\sin65^\\circ$',lambda A:(8*sin(65*pi/180)<8),['$8\\cos65^\\circ$', '$8\\tan65^\\circ$', '$\\frac{8}{\\sin65^\\circ}$'])
# Which point is in the solution of both $y>x-2$ and $x+y\leq4$?
T('$(1,2)$',lambda A:([(u,v) for u,v in ((1,2),(3,1),(2,3),(4,-1)) if v>u-2 and u+v<=4]==[(1,2)]),['$(3,1)$', '$(2,3)$', '$(4,-1)$'])
# $f(x)=\dfrac{x+4}{3}$. What is $f^{-1}(x)$?
T('$3x-4$',lambda A:(expand(((3*x-4)+4)/3)==x),['$3x+4$', '$\\frac{3}{x+4}$', '$\\frac{x-4}{3}$'])
# In how many ways can a team of 3 be chosen from 9 people?
T('84',lambda A:(comb(9,3)),['504', '27', '729'])
# Machine A does a job in 6 hours, and machine B in 3 hours. How long do both together need for the job?
T('2 hours',lambda A:(1/(Rational(1,6)+Rational(1,3))),['4.5 hours', '9 hours', '1.5 hours'])
# What is the distance between $(-2,5)$ and $(4,-3)$?
T('10',lambda A:(sqrt(36+64)),['14', '$2\\sqrt7$', '$\\sqrt{10}$'])
# What is the vertex of $y=x^2-8x+11$?
T('$(4,-5)$',lambda A:(expand((x-4)**2-5)==x**2-8*x+11),['$(-4,59)$', '$(4,11)$', '$(8,11)$'])
# Which equals $\dfrac{10}{3+i}$?
T('$3-i$',lambda A:(simplify(10/(3+i)-3+i)==0),['$3+i$', '$\\frac{10}{3}+10i$', '$\\frac{5(3-i)}{4}$'])
# Which is the solution of $|2x-5|<9$?
T('$-2<x<7$',lambda A:(abs(2*-2-5)==9 and abs(2*7-5)==9),['$-7<x<2$', '$x<7$', '$x<-2$ or $x>7$'])
# The line of best fit $y=2.5x+14$ gives the predicted height $y$ of a plant, in centimeters, after $x$ weeks. After 8 weeks one plant is 37 cm tall. Ho
T('3 cm more',lambda A:(37-(2.5*8+14)==3),['3 cm less', '17 cm more', '23 cm more'])
# A rope of 96 cm is cut into three parts in the ratio $3:4:5$. How long is the longest part?
T('40 cm',lambda A:(96*5/12),['32 cm', '24 cm', '60 cm'])
# The table shows a function $g$. What is $g(g(2))$?\par\centerline{\begin{tabular}{c|ccccc}$x$&1&2&3&4&5\\\hline$g(x)$&5&4&1&3&2\end{tabular}}
T('3',lambda A:({1:5,2:4,3:1,4:3,5:2}[{1:5,2:4,3:1,4:3,5:2}[2]]),['4', '8', '16'])
# $AB$ is a diameter of a circle and $C$ is another point on the circle. $AC=8$ and $BC=6$. What is the area of the circle?
T('$25\\pi$',lambda A:(25*pi),['$100\\pi$', '$10\\pi$', '$48\\pi$'])
# A phone plan costs \$18 a month and \$0.05 for each minute. Another costs \$10 and \$0.09. For how many minutes do they cost the same?
T('200',lambda A:(8/.04),['160', '57', '700'])
# The point $(6,-2)$ is on the graph of $y=f(x)$. Which point is on the graph of $y=f(x-3)+5$?
T('$(9,3)$',lambda A:((6+3,-2+5)==(9,3)),['$(3,3)$', '$(9,-7)$', '$(11,1)$'])
# Two bells ring together at noon. One rings every 18 minutes, the other every 24 minutes. When do they next ring together?
T('1:12 p.m.',lambda A:(lcm(18,24)==72),['12:42 p.m.', '12:48 p.m.', '7:12 p.m.'])
# What is the determinant of $\begin{bmatrix}4&-3\\2&5\end{bmatrix}$?
T('26',lambda A:(Matrix([[4,-3],[2,5]]).det()),['14', '20', '8'])
# \emph{200 students, invented data.} What percent of the students who walk are in grade 11?\par\centerline{\begin{tabular}{r|cc}&Walk&Ride\\\hline Grad
T('40\\%',lambda A:(36/90*100),['36\\%', '18\\%', '66.7\\%'])
# A square has a diagonal of $7\sqrt2$. What is its perimeter?
T('28',lambda A:(4*7),['14', '49', '$28\\sqrt2$'])
# If $\sin\theta=\frac{5}{13}$ and $90^\circ<\theta<180^\circ$, what is $\cos\theta$?
T('$-\\frac{12}{13}$',lambda A:(-sqrt(1-Rational(25,169))),['$\\frac{12}{13}$', '$-\\frac{5}{12}$', '$\\frac{8}{13}$'])
# What is the solution of $\dfrac{3}{x}=\dfrac{5}{x+4}$?
T('6',lambda A:(solve(3*(x+4)-5*x,x)[0]),['2', '10', '$\\frac12$'])
# In a triangle, side $a=10$ is across from $30^\circ$. Side $b$ is across from $45^\circ$. How long is $b$?
T('$10\\sqrt2$',lambda A:(20*sin(pi/4)),['15', '$5\\sqrt2$', '$10\\sqrt3$'])
# $\mathbf a=\langle 3,-2\rangle$ and $\mathbf b=\langle -1,4\rangle$. What is $2\mathbf a-\mathbf b$?
T('$\\langle 7,-8\\rangle$',lambda A:((6+1,-4-4)==(7,-8)),['$\\langle 5,0\\rangle$', '$\\langle 4,-6\\rangle$', '$\\langle 7,0\\rangle$'])
# A school with 1{,}200 students asks 80 students chosen at random. 28 of them want a chess club. About how many of all the students want one?
T('420',lambda A:(1200*28/80),['336', '34', '780'])
# A car costs \$20,000 and loses 15\% of its value each year. Which gives its value after $t$ years?
T('$20{,}000(0.85)^t$',lambda A:(abs((1-.15)-.85)<1e-9),['$20{,}000(0.15)^t$', '$20{,}000(1.15)^t$', '$20{,}000-3{,}000t$'])
# A boat goes 24 km down a river in 2 hours and comes back in 3 hours. How fast is the water, in km per hour?
T('2',lambda A:((12-8)/2),['4', '10', '1'])
# From paragraph 2 it can be inferred that a town 26 miles west of another had its noon about
T('two minutes later.',lambda A:(26/13==2),['two minutes earlier.', 'thirteen minutes later.', 'one hour earlier.'])
# According to the passage, the time zones became a law of the United States
T('35 years after the railroads began to use them.',lambda A:(1918-1883),['on the day of two noons.', 'a week after the change.', 'before the railroads agreed on them.'])
# In summer, between which two depths did the temperature change most?
T('5 m and 10 m',lambda A:([1,10,5,2].index(max(23-22,22-12,12-7,7-5))==1),['0 m and 5 m', '10 m and 15 m', '15 m and 20 m'])
# A kind of fish needs water that is colder than $15^\circ$C and has at least 5 mg/L of oxygen. Of the depths in Table 1, where can it live in summer?
T('At 10 m only',lambda A:([d for d,t_,o in ((0,23,8.5),(5,22,8.4),(10,12,6.0),(15,7,3.1),(20,5,1.4)) if t_<15 and o>=5]==[10]),['At 5 m and 10 m', 'At 10 m and 15 m', 'At 0 m only'])
# With a weight of 4 N, which list puts the four springs in order from the smallest stretch to the largest?
T('3, 2, 1, 4',lambda A:(sorted({3:4,2:8,1:16,4:24}.items(),key=lambda q:q[1])==[(3,4),(2,8),(1,16),(4,24)]),['4, 1, 2, 3', '3, 2, 4, 1', '2, 3, 1, 4'])
# If spring 1 keeps the same pattern, a weight of 10 N will stretch it
T('40 cm.',lambda A:(32/8*10),['36 cm.', '32 cm.', '20 cm.'])
# The stretch of one spring did not keep a constant pattern. Which spring, and where?
T('Spring 3, above 6 N',lambda A:((14-6)/2>1),['Spring 3, below 6 N', 'Spring 2, above 4 N', 'Spring 1, above 6 N'])
# Spring 1 hangs with a stretch of 20 cm. The weight on it is
T('5 N.',lambda A:(20/4),['4 N.', '10 N.', '80 N.'])
# Which surface was cooler than the air at 10 p.m.?
T('Grass',lambda A:(19<22<25),['Concrete', 'White road', 'Black road'])
# From 2 p.m. to 10 p.m., which surface lost the most degrees?
T('Black road',lambda A:(max(58-33,47-31,39-25,33-19)==25),['Concrete', 'White road', 'Grass'])
# In Study 2, each time the width grew by 4 cm, the time
T('grew by 0.6 s.',lambda A:(abs(1.8-1.2-.6)<1e-9 and abs(3.0-2.4-.6)<1e-9),['grew by 0.4 s.', 'doubled.', 'fell by 0.6 s.'])
# From 1960 until today the depth of the lake fell by
T('18 m, which is 45\\% of the depth in 1960.',lambda A:((40-22,18/40)==(18,.45)),['18 m, which is 82\\% of the depth in 1960.', '22 m, which is 55\\% of the depth in 1960.', '62 m, which is more than the depth in 1960.'])
print('ok',N[0])
