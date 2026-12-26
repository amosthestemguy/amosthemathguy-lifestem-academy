# made by exams/act/make.py from exams/act/src/06-03.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# Write in symbols: 7 less than three times a number is 20. Find the number.
T(None,lambda A:(3*9-7==20),[])
# Write in symbols: twice the sum of a number and 4 is 5 more than the number. Find the number.
T(None,lambda A:(2*(-3+4)==-3+5),[])
# The product of 6 and a number, minus 5, is 31.
T(None,lambda A:(6*6-5==31),[])
# A plumber charges \$45 to come and \$30 for each hour. Write the cost $C$ for $h$ hours. How many hours cost \$165?
T(None,lambda A:(30*4+45==165),[])
# Gym A costs \$20 to join and \$15 a month. Gym B costs \$50 to join and \$10 a month. When is the cost the same?
T(None,lambda A:(15*6+20==10*6+50),[])
# A rope of 50 feet is cut in two pieces. One is 8 feet longer than the other. How long is each?
T(None,lambda A:(21+29==50),[])
# Three consecutive even integers have the sum 78. What is the greatest?
T(None,lambda A:(24+26+28==78),[])
# A jar has 40 coins, all nickels (5\textcent) and dimes (10\textcent). They are worth \$3.10. How many dimes are there?
T(None,lambda A:(10*22+5*18==310),[])
# Maya is 4 times as old as Leo. In 6 years she will be twice as old as he is. How old is Leo?
T(None,lambda A:(4*3+6==2*(3+6)),[])
# A phone plan costs \$25 a month and \$0.10 for each text after the first 200. Which expression gives the cost, in dollars, for $t$ texts, when $t>200$
T(None,lambda A:(abs(25+.1*(210-200)-26)<1e-9),[])
# Five more than twice a number is 33. Find the number. 
T('14',lambda A:(solve(2*x+5-33,x)[0]),[])
# Three times a number is 12 more than the number. Find the number. 
T('6',lambda A:(solve(3*x-x-12,x)[0]),[])
# The sum of two consecutive integers is 95. Find them. 
T('47 and 48',lambda A:(47+48==95),[])
# The sum of three consecutive odd integers is 57. Find the least. 
T('17',lambda A:(17+19+21==57),[])
# A cab costs \$4 plus \$2.50 a mile. A ride costs \$24. How many miles? 
T('8 miles',lambda A:((24-4)/2.5),[])
# A rectangle is 3 times as long as it is wide. Its perimeter is 64 cm. Find the width. 
T('8 cm',lambda A:(64/8),[])
# Two numbers add to 40. One is 4 more than twice the other. Find the smaller. 
T('12',lambda A:(solve(x+2*x+4-40,x)[0]),[])
# A shop sells pens at \$2 and pads at \$5. It sells 30 items for \$96. How many pads? 
T('12',lambda A:(solve(5*x+2*(30-x)-96,x)[0]),[])
# Sam is 24 and Eli is 6. In how many years will Sam be 3 times as old as Eli? 
T('3 years',lambda A:(solve(24+x-3*(6+x),x)[0]),[])
# A club has 5 more girls than boys. There are $g$ girls. Which expression gives the number of members?
T('$2g-5$',lambda A:((2*8-5)==8+3),['$2g+5$', '$g-5$', '$g+5$'])
# A ticket costs \$9 for adults and \$5 for children. A group of 14 pays \$98. How many adults are there?
T('7',lambda A:(solve(9*x+5*(14-x)-98,x)[0]),['6', '8', '9'])
# Half of a number is 7 less than the number. What is the number?
T('14',lambda A:(solve(x/2-x+7,x)[0]),['7', '3.5', '21'])
# A printer costs \$90. Each ink set costs \$22. You have \$200. What is the greatest number of ink sets you can buy with the printer?
T('5',lambda A:(floor((200-90)/22)),['4', '6', '9'])
# The average of $x$, $x+4$ and 20 is 14. What is $x$?
T('9',lambda A:(solve((2*x+24)/3-14,x)[0]),['5', '7', '13'])
# Plan A costs \$30 a month. Plan B costs \$12 a month and \$0.06 a minute. For how many minutes is the cost the same?
T('300',lambda A:((30-12)/.06),['180', '500', '700'])
# The larger of two numbers is 3 times the smaller. Their difference is 18. What is the larger?
T('27',lambda A:(3*solve(3*x-x-18,x)[0]),['9', '24', '54'])
# $n$ friends share a \$120 bill equally. If 2 more friends join, each pays \$3 less. Which equation is true?
T('$\\frac{120}{n}-\\frac{120}{n+2}=3$',lambda A:(120/8-120/10==3),['$\\frac{120}{n+2}-\\frac{120}{n}=3$', '$\\frac{120}{n}-3=\\frac{120}{n-2}$', '$\\frac{120}{n+2}=3$'])
print('ok',N[0])
