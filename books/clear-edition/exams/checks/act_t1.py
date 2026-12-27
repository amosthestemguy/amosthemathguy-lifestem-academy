# made by exams/act/make.py from exams/act/src/t1.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# (Underline 34) Which choice is most exact, if the voyage took 62 days?
T('No Change',lambda A:(9*7-62==1),['more than', 'exactly', 'about nineteen or'])
# A machine fills 36 bottles in 45 seconds. How many bottles does it fill in 5 minutes?
T('240',lambda A:(36*300/45),['180', '400', '225'])
# If $7-3(x-4)=1$, what is $x$?
T('6',lambda A:(solve(7-3*(x-4)-1,x)[0]),['$\\frac{2}{3}$', '2', '$-6$'])
# Two angles of a triangle are $47^\circ$ and $68^\circ$. What is the third angle?
T('$65^\\circ$',lambda A:(180-47-68),['$75^\\circ$', '$115^\\circ$', '$55^\\circ$'])
# If $f(x)=x^2-5x+2$, what is $f(-3)$?
T('26',lambda A:(9+15+2),['$-4$', '8', '$-22$'])
# The mean of 6 numbers is 21. Five of them are 14, 18, 20, 25 and 27. What is the sixth?
T('22',lambda A:(126-(14+18+20+25+27)),['21', '20.8', '126'])
# A bicycle costs \$320. The price is cut by 15\%. Then 5\% tax is added. What is the final price?
T('\\$285.60',lambda A:(320*.85*1.05),['\\$288.00', '\\$272.00', '\\$287.40'])
# Which is equal to $(2a^3b)^4\cdot a^{-2}$, for $a\neq0$?
T('$16a^{10}b^4$',lambda A:(expand((2*a**3)**4*a**-2)==16*a**10),['$8a^{10}b^4$', '$16a^{5}b^4$', '$2a^{10}b^4$'])
# What is the slope of the line through $(-3,8)$ and $(5,-4)$?
T('$-\\frac32$',lambda A:(Rational(-12,8)),['$-\\frac23$', '$\\frac32$', '$-2$'])
# A paint is mixed from blue and white in the ratio $3:5$. How many liters of white are in 24 liters of the mix?
T('15',lambda A:(24*5/8),['9', '14.4', '40'])
# A rectangle is 20 cm long and has a diagonal of 25 cm. What is its area, in square centimeters?
T('300',lambda A:(20*sqrt(625-400)),['500', '70', '250'])
# What is the 25th term of the sequence 11, 18, 25, 32, \dots?
T('179',lambda A:(11+24*7),['186', '172', '175'])
# What is the least common multiple of 14 and 20?
T('140',lambda A:(lcm(14,20)),['280', '70', '2'])
# Which is the solution of $5-2x\geq13$?
T('$x\\leq-4$',lambda A:(5-2*(-5)>=13 and not 5-2*(-3)>=13),['$x\\geq-4$', '$x\\leq4$', '$x\\geq9$'])
# A bag has 6 green, 9 yellow and 5 red tiles. What is the probability that a tile taken at random is not yellow?
T('$\\frac{11}{20}$',lambda A:(Rational(11,20)),['$\\frac{9}{20}$', '$\\frac{9}{11}$', '$\\frac12$'])
# $\sqrt{45}+2\sqrt{20}={}$?
T('$7\\sqrt5$',lambda A:(sqrt(45)+2*sqrt(20)),['$3\\sqrt{65}$', '$5\\sqrt5$', '$13\\sqrt5$'])
# All corners of the figure are square. What is its area, in square meters?\par\centerline{\begin{tikzpicture}[scale=.3,font=\small]\draw[navy,thick,fil
T('72',lambda A:(12*5+4*3),['96', '92', '60'])
# $(3x-4)(2x+5)={}$?
T('$6x^2+7x-20$',lambda A:(expand((3*x-4)*(2*x+5))),['$6x^2-7x-20$', '$6x^2+23x-20$', '$6x^2-20$'])
# A lake has 800 fish. The number grows by 20\% each year. How many fish are there after 3 years, to the nearest whole number?
T('1{,}382',lambda A:(round(800*1.2**3)),['1{,}280', '960', '1{,}659'])
# A pipe leaks 3 milliliters every 20 seconds. How many liters does it leak in 24 hours? (1 liter = 1{,}000 milliliters)
T('12.96',lambda A:(3*3*60*24/1000),['1.296', '4.32', '0.54'])
# In a right triangle, the leg across from angle $A$ is 9 and the hypotenuse is 41. What is $\cos A$?
T('$\\frac{40}{41}$',lambda A:(sqrt(1681-81)/41),['$\\frac{9}{41}$', '$\\frac{9}{40}$', '$\\frac{41}{40}$'])
# If $3x-2y=16$ and $x+2y=8$, what is $y$?
T('1',lambda A:(solve([3*x-2*y-16,x+2*y-8],[x,y])[y]),['6', '2', '$-1$'])
# $f(x)=2x-1$ and $g(x)=x^2+3$. What is $f(g(x))$?
T('$2x^2+5$',lambda A:(2*(x**2+3)-1),['$4x^2-4x+4$', '$2x^2+2$', '$2x^3-x^2+6x-3$'])
# A code has 1 letter from A to F, then 2 different digits from 1 to 9. How many codes are possible?
T('432',lambda A:(6*9*8),['486', '78', '216'])
# You drive 90 miles in 1.5 hours and then 60 miles in 1 hour 30 minutes. What is your average speed for the whole trip, in miles per hour?
T('50',lambda A:(150/3),['60', '55', '75'])
# A post of 2.5 m has a shadow of 4 m. At the same time a building has a shadow of 36 m. How tall is the building, in meters?
T('22.5',lambda A:(36*2.5/4),['57.6', '34.5', '14.4'])
# The graph of $y=|x|$ is moved 3 units left and 2 units up. Which is the new equation?
T('$y=|x+3|+2$',lambda A:(abs(-3+3)+2==2),['$y=|x-3|+2$', '$y=|x+2|+3$', '$y=|x+3|-2$'])
# In the complex numbers, what is $(5-2i)^2$?
T('$21-20i$',lambda A:(expand((5-2*i)**2)),['$29-20i$', '$21+20i$', '$25-4i$'])
# What are the solutions of $2x^2-6x+1=0$?
T('$\\frac{3\\pm\\sqrt7}{2}$',lambda A:(set(solve(2*x**2-6*x+1,x))=={(3+sqrt(7))/2,(3-sqrt(7))/2}),['$\\frac{3\\pm\\sqrt{11}}{2}$', '$\\frac{-3\\pm\\sqrt7}{2}$', '$3\\pm\\sqrt7$'])
# \emph{120 people chose a drink (invented data).} Given that a person is under 30, what is the probability that the person chose juice?\par\centerline{
T('$\\frac{7}{10}$',lambda A:(Rational(42,60)),['$\\frac{7}{20}$', '$\\frac{7}{11}$', '$\\frac{11}{20}$'])
# When a number $n$ is divided by 9, the remainder is 7. What is the remainder when $n+4$ is divided by 9?
T('2',lambda A:((16+4)%9),['11', '4', '3'])
# The graph of $f$ is made of two line segments. For which $x$ is $f(x)=0$?\par\centerline{\begin{tikzpicture}\begin{axis}[ctc,width=5.4cm,height=4.8cm,
T('$-2$ and 2',lambda A:(-2+(-2+4)==0 and 2-2==0),['2 only', '0 only', '$-4$ and 4'])
# What is the radius of the circle $x^2+y^2-6x+4y=12$?
T('5',lambda A:(sqrt(12+9+4)),['25', '$2\\sqrt3$', '1'])
# Tickets cost \$12 for adults and \$7 for children. A group of 20 people pays \$185. How many children are in the group?
T('11',lambda A:(solve(7*x+12*(20-x)-185,x)[0]),['9', '10', '13'])
# If $\log_3 x=4$, what is $x$?
T('81',lambda A:(3**4),['12', '64', '$\\frac43$'])
# The number of members of a club went from 250 to 310. What is the percent increase?
T('24\\%',lambda A:(60/250*100),['60\\%', '19.4\\%', '81\\%'])
# $\begin{bmatrix}2&-1\\3&4\end{bmatrix}\begin{bmatrix}5\\2\end{bmatrix}={}$?
T('$\\begin{bmatrix}8\\\\23\\end{bmatrix}$',lambda A:(Matrix([[2,-1],[3,4]])*Matrix([5,2])==Matrix([8,23])),['$\\begin{bmatrix}10&-5\\\\6&8\\end{bmatrix}$', '$\\begin{bmatrix}12\\\\23\\end{bmatrix}$', '$\\begin{bmatrix}8&23\\end{bmatrix}$'])
# A result is 2 with probability 0.5, 6 with probability 0.3 and 15 with probability 0.2. What is the expected value?
T('5.8',lambda A:(2*.5+6*.3+15*.2),['7.7', '23', '6.0'])
# A circle has radius 6. What is the area of a sector with an angle of $50^\circ$?
T('$5\\pi$',lambda A:(Rational(50,360)*36*pi),['$\\frac{5\\pi}{3}$', '$10\\pi$', '$36\\pi$'])
# The parabola $y=a(x-1)(x+5)$ passes through $(3,8)$. What is the $y$-coordinate of its vertex?
T('$-\\frac{9}{2}$',lambda A:(Rational(8,16)*(-3)*3),['$-5$', '$-2$', '$-9$'])
# What are the amplitude and the period of $y=-4\sin(3x)$?
T('4 and $\\frac{2\\pi}{3}$',lambda A:(2*pi/3==2*pi/3),['$-4$ and $\\frac{2\\pi}{3}$', '4 and $6\\pi$', '3 and $\\frac{\\pi}{2}$'])
# For $x\neq\pm2$, which equals $\dfrac{x^2-5x+6}{x^2-4}$?
T('$\\frac{x-3}{x+2}$',lambda A:(cancel((x**2-5*x+6)/(x**2-4))),['$\\frac{x-3}{x-2}$', '$\\frac{x+3}{x+2}$', '$\\frac{5x-6}{4}$'])
# In a triangle, two sides are 5 and 8, and the angle between them is $60^\circ$. How long is the third side?
T('7',lambda A:(sqrt(25+64-40)),['$\\sqrt{89}$', '$\\sqrt{129}$', '$\\sqrt{39}$'])
# $\mathbf u=\langle 4,-1\rangle$ and $\mathbf v=\langle -2,3\rangle$. What is the length of $\mathbf u+2\mathbf v$?
T('5',lambda A:(sqrt((4-4)**2+(-1+6)**2)),['$\\sqrt8$', '$\\sqrt{40}$', '25'])
# Each value in a list is multiplied by 3. The old standard deviation was 4. What is the new one?
T('12',lambda A:(abs(pstdev([3,9,15])/pstdev([1,3,5])*4-12)<1e-9),['4', '7', '36'])
# A tank is $\frac14$ full. After 18 gallons are added, it is $\frac58$ full. How many gallons does the full tank hold?
T('48',lambda A:(18/(Rational(5,8)-Rational(1,4))),['36', '72', '28.8'])
# How does the graph support the passage?
T('It shows that the leaf fish become smaller toward the Sargasso Sea.',lambda A:([75,60,45,25,10]==sorted([75,60,45,25,10],reverse=True)),['It shows that leaf fish are born near Europe.', 'It shows how many eels were caught in each year.', 'It shows that grown eels reach the Sargasso Sea.'])
# According to Table 1, in which material was the speed of sound greatest?
T('L',lambda A:(max(dict(K=1600,L=5200,M=5000,N=1200).items(),key=lambda q:q[1])[0]=='L'),['K', 'M', 'N'])
# If material K had been tested at $100^\circ$C, the speed would most likely have been closest to
T('1,200 m/s.',lambda A:(1300-100),['1,000 m/s.', '1,300 m/s.', '1,700 m/s.'])
# At which temperature did sound travel in K at a speed 300 m/s greater than the speed in N at $20^\circ$C?
T('$40^\\circ$C',lambda A:(1200+300==1500),['$20^\\circ$C', '$60^\\circ$C', '$80^\\circ$C'])
# How long does a sound need to travel through a bar of material M that is 10 m long, at $20^\circ$C?
T('0.002 s',lambda A:(Rational(10,5000)==Rational(2,1000)),['0.02 s', '0.5 s', '500 s'])
# At each humidity, the greatest mass was found at
T('$20^\\circ$C.',lambda A:(all(max(range(5),key=lambda j:q[j])==2 for q in ([120,300,450,350,50],[80,200,320,240,30],[30,80,140,90,10]))),['$15^\\circ$C.', '$25^\\circ$C.', '$30^\\circ$C.'])
# About how many grams of mushrooms in all came from the room at $25^\circ$C and 90\% humidity?
T('17,500 g',lambda A:(50*350),['350 g', '7,000 g', '22,500 g'])
# Which statement is supported by all the data in Figure 1?
T('At each temperature, higher humidity gave more mushrooms.',lambda A:(all(u>v>w for u,v,w in zip([120,300,450,350,50],[80,200,320,240,30],[30,80,140,90,10]))),['At each humidity, higher temperature gave more mushrooms.', 'Mushrooms do not grow at $30^\\circ$C.', 'Temperature had no effect at 60\\% humidity.'])
# One student says that more folds always make a stronger bridge. Do the results of Study 2 support this?
T('No, because 16 folds held fewer coins than 12 folds.',lambda A:(52<60),['No, because 4 folds held more coins than 8 folds.', 'Yes, because 16 folds held the most coins.', 'Yes, because 8 folds held more coins than 4 folds.'])
# At which height were the most snails found in Study 1?
T('2 m',lambda A:(max({0:3,1:22,2:41,3:8}.items(),key=lambda q:q[1])[0]==2),['0 m', '1 m', '3 m'])
# According to Study 2, when the string is made 4 times as long, the period is
T('2 times as long.',lambda A:(4.0/2.0),['4 times as long.', 'half as long.', 'the same.'])
print('ok',N[0])
