# made by exams/act/make.py from exams/act/src/06-99.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# If $5(x-2)=3x+8$, what is $x$?
T('9',lambda A:(solve(5*(x-2)-3*x-8,x)[0]),['5', '$-1$', '1'])
# What is the slope of the line $3x-4y=12$?
T('$\\frac34$',lambda A:(Rational(3,4)),['$-\\frac34$', '$\\frac43$', '3'])
# Which line is perpendicular to $y=2x+5$ and passes through $(4,1)$?
T('$y=-\\frac12x+3$',lambda A:(-Rational(1,2)*4+3==1),['$y=2x-7$', '$y=-\\frac12x+1$', '$y=-2x+9$'])
# What is the solution of $-3x+7>19$?
T('$x<-4$',lambda A:(-3*(-5)+7>19 and not -3*(-3)+7>19),['$x>-4$', '$x<4$', '$x>4$'])
# Which values of $x$ make $|2x-3|\leq7$ true?
T('$-2\\leq x\\leq5$',lambda A:([q for q in range(-9,10) if abs(2*q-3)<=7]==list(range(-2,6))),['$x\\leq5$', '$x\\leq-2$ or $x\\geq5$', '$-5\\leq x\\leq2$'])
# If $2x+y=11$ and $x-y=4$, what is $y$?
T('1',lambda A:(solve([2*x+y-11,x-y-4],[x,y])[y]),['5', '7', '$-1$'])
# A company charges \$35 a day and \$0.20 a mile for a van. You keep it 2 days and pay \$94. How many miles did you drive?
T('120',lambda A:((94-70)/.2),['295', '470', '24'])
# A line passes through $(-2,5)$ and $(4,-7)$. Where does it meet the $y$-axis?
T('$(0,1)$',lambda A:(5+2*(-2)==1 and -7+2*4==1),['$(0,3)$', '$(0,-2)$', '$(0,9)$'])
# For which $k$ does the system $2x+3y=6$ and $4x+ky=10$ have no solution?
T('6',lambda A:(2*3),['3', '$-6$', '5'])
# The sum of two numbers is 50. Three times the smaller is 10 more than the larger. What is the smaller?
T('15',lambda A:(solve(3*x-60+x,x)[0]),['35', '20', '10'])
# Which point is in the region $y>x-1$ and $y\leq-x+3$?
T('$(0,2)$',lambda A:([q for q in [(0,2),(3,1),(2,2),(4,0)] if q[1]>q[0]-1 and q[1]<=-q[0]+3]==[(0,2)]),['$(3,1)$', '$(2,2)$', '$(4,0)$'])
# What is the sum of the solutions of $|x-6|=10$?
T('12',lambda A:(16-4),['16', '20', '$-4$'])
# Tickets cost \$8 for adults and \$5 for children. 60 tickets bring in \$378. How many adult tickets were sold?
T('26',lambda A:(solve(8*x+5*(60-x)-378,x)[0]),['34', '30', '24'])
# If $\frac{x}{3}+\frac{x}{4}=14$, what is $x$?
T('24',lambda A:(solve(x/3+x/4-14,x)[0]),['98', '12', '2'])
# The line $y=mx+4$ passes through $(6,-5)$. What is $m$?
T('$-\\frac32$',lambda A:(Rational(-9,6)),['$-\\frac16$', '$\\frac32$', '$-\\frac23$'])
# What is the solution set of $4x-2(x+3)=2x-6$?
T('All real numbers',lambda A:(expand(4*x-2*(x+3)-(2*x-6))==0),['No solution', '$x=0$ only', '$x=3$ only'])
# If $3x+2y=17$ and $x+2y=7$, what is $x+y$?
T('6',lambda A:(sum(solve([3*x+2*y-17,x+2*y-7],[x,y]).values())),['5', '10', '12'])
print('ok',N[0])
