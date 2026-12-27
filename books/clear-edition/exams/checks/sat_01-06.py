from _sat import *
import math
def ineq(e,want,v=x):
    s=solveset(e,v,S.Reals);assert s==want,(e,s);return True
F=Rational
P("Write as an inequality: a number $n$ is at least 12.","$n\\ge12$",True)
P("Write as an inequality: the speed $s$ is no more than 80.","$s\\le80$",True)
P("Write as an inequality: the price $p$ is under \\$30.","$p<30$",True)
P("Solve: 4 more than three times $x$ is at most 25.","$x\\le7$",ineq(3*x+4<=25,Interval(-oo,7)))
P("Solve $20-5x\\ge35$.","$x\\le-3$",ineq(20-5*x>=35,Interval(-oo,-3)))
P("Pens cost \\$3. What is the largest number of pens you can buy with \\$20?","6",math.floor(20/3))
P("A bus seats 48. How many buses are needed for 200 people?","5",math.ceil(200/48))
P("Solve $7\\le3x+1\\le16$.","$2\\le x\\le5$",ineq(7<=3*x+1,Interval(2,oo)) and ineq(3*x+1<=16,Interval(-oo,5)))
M("A child must be at least 110 cm tall to ride. Which inequality gives the heights $h$ that are allowed?","$h\\ge110$",["$h\\le110$","$h>110$","$h<110$"],True,'110 itself is allowed')
M("A bag may weigh no more than 23 kg. It weighs 1.8 kg empty. Which inequality gives the weight $w$ of the things inside?","$w+1.8\\le23$",["$w-1.8\\le23$","$w+1.8\\ge23$","$1.8w\\le23$"],True,'bag and things together')
M("Solve $-2x+9<1$.","$x>4$",["$x<4$","$x>-4$","$x<-4$"],ineq(-2*x+9<1,Interval.open(4,oo)),'divide by $-2$ and turn the sign')
M("A plan costs \\$15 a month and \\$0.10 a message. Lea wants to pay less than \\$25. How many messages can she send at most?","99",["100","101","250"],math.ceil((25-15)/.1)-1,'$m<100$')
M("A runner has 9 km done and runs 6 km each day. After how many more days is the total over 50 km?","7",["6","8","5"],math.floor(F(50-9,6))+1,'$9+6d>50$, $d>6.8$')
M("The sum of two whole numbers is less than 40. One is 3 times the other. What is the greatest possible value of the larger one?","27",["30","28","9"],3*max(q for q in range(50) if 4*q<40),'$4s<40$, so $s$ is at most 9')
M("A thermometer may be wrong by at most 0.5 degrees. It shows 37.2. Which gives the true temperature $T$?","$36.7\\le T\\le37.7$",["$T\\le37.7$","$36.2\\le T\\le38.2$","$37.2\\le T\\le37.7$"],True,'0.5 less to 0.5 more')
M("A truck uses 9 to 12 liters of fuel for each 100 km. Which gives the fuel $f$ for 300 km?","$27\\le f\\le36$",["$9\\le f\\le12$","$25\\le f\\le33$","$27\\le f\\le33$"],(9*3,12*3)==(27,36),'3 times 9 and 3 times 12')
M("Adult tickets are \\$8 and child tickets are \\$5. A club wants at least \\$600 from at most 90 tickets. Which system fits?","$8a+5c\\ge600$, $a+c\\le90$",["$8a+5c\\le600$, $a+c\\ge90$","$8a+5c\\ge600$, $a+c\\ge90$","$13(a+c)\\ge600$, $a+c\\le90$"],True,'money at least; tickets at most')
M("A tank holds 400 L and leaks 3 L each hour. For how many whole hours does it hold more than 250 L?","49",["50","51","83"],max(q for q in range(200) if 400-3*q>250),'$400-3h>250$, $h<50$')
M("Tomas has 60 minutes. Each math problem takes 4 minutes, and checking takes 10 minutes in all. What is the greatest number of problems he can do?","12",["13","15","17"],math.floor(F(50,4)),'$4n+10\\le60$, $n\\le12.5$')
M("Company A rents a car for \\$50 plus \\$0.20 a mile. Company B rents it for \\$30 plus \\$0.30 a mile. For which miles $m$ is A cheaper?","$m>200$",["$m<200$","$m>80$","$m<800$"],ineq(50+F(1,5)*x<30+F(3,10)*x,Interval.open(200,oo)),'$20<0.1m$')
assert ineq(90-6*x>30,Interval.open(-oo,10)) and math.floor(520/45)==11 and math.ceil(500/7)==72
finish('exams/sat/01-06.tex',16)
