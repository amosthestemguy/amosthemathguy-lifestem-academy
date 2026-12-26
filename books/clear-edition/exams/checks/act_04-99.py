# made by exams/act/make.py from exams/act/src/04-99.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# What is the greatest prime number that is a factor of 330?
T('11',lambda A:(max(primefactors(330))),['33', '5', '55'])
# The ratio of cats to dogs in a shelter is $5:3$. There are 56 animals, all cats or dogs. How many are cats?
T('35',lambda A:(56*5/8),['21', '40', '28'])
# A 24-inch wire is cut into 3 pieces in the ratio $1:2:5$. How long is the longest piece, in inches?
T('15',lambda A:(24*5/8),['3', '6', '5'])
# A map uses 1.5 inches for 20 miles. Two towns are 6 inches apart on the map. How many miles apart are they?
T('80',lambda A:(6/1.5*20),['60', '120', '180'])
# A \$45 jacket is on sale for \$36. What is the percent off?
T('20\\%',lambda A:((45-36)/45*100),['25\\%', '9\\%', '80\\%'])
# $y$ varies inversely with $x$. When $x=6$, $y=10$. What is $y$ when $x=15$?
T('4',lambda A:(6*10/15),['25', '9', '19'])
# A hose gives 9 gallons a minute. How many gallons is that in 2 hours and 20 minutes?
T('1{,}260',lambda A:(9*140),['1{,}980', '1{,}080', '140'])
# A car travels at 72 kilometers per hour. How many meters does it travel in one second?
T('20',lambda A:(72000/3600),['12', '43.2', '1{,}200'])
# What is 0.4\% of 2{,}500?
T('10',lambda A:(.004*2500),['100', '1{,}000', '1'])
# A town had 12{,}000 people. It grew 10\% in one year and lost 5\% the next. How many people were there then?
T('12{,}540',lambda A:(12000*1.1*.95),['12{,}600', '12{,}500', '11{,}400'])
# A number $n$ has remainder 3 when divided by 5. What is the remainder when $2n$ is divided by 5?
T('1',lambda A:(16%5),['6', '3', '2'])
# After a 12\% raise, a worker earns \$1{,}008 a week. What was the pay before?
T('\\$900',lambda A:(1008/1.12),['\\$887.04', '\\$996', '\\$880'])
# A bus goes 90 miles at 45 miles per hour, then 90 miles at 60 miles per hour. Which is closest to its average speed, in miles per hour?
T('51.4',lambda A:(180/(2+1.5)),['52.5', '50.0', '54.2'])
# Bells A, B and C ring every 6, 8 and 9 minutes. They ring together at noon. When will all three next ring together?
T('1:12 p.m.',lambda A:(lcm(6,8,9)==72),['12:23 p.m.', '12:54 p.m.', '7:12 p.m.'])
# Rice costs \$1.80 for 3 pounds at one shop and \$4.00 for 8 pounds at another. How much less per pound is the cheaper one?
T('\\$0.10',lambda A:(1.8/3-4/8),['\\$2.20', '\\$0.44', '\\$0.50'])
# 3 workers paint a hall in 8 hours. All work at the same speed. How many hours would 4 workers need?
T('6',lambda A:(3*8/4),['$10\\frac23$', '7', '4'])
# If $a$ is odd and $b$ is even, which must be odd?
T('$ab+a$',lambda A:(all((u*v+u)%2==1 for u in (1,3,5) for v in (2,4))),['$ab$', '$a+a$', '$b(a+1)$'])
# 35\% of a number is 63. What is 50\% of the number?
T('90',lambda A:(63/.35/2),['180', '31.5', '126'])
# A floor is 12 feet by 9 feet. Tiles are squares with sides of 6 inches. How many tiles cover the floor?
T('432',lambda A:(24*18),['216', '108', '18'])
# The numerator and the denominator of a fraction are in the ratio $2:7$. Their sum is 45. What is the denominator?
T('35',lambda A:(45*7/9),['10', '25', '5'])
print('ok',N[0])
