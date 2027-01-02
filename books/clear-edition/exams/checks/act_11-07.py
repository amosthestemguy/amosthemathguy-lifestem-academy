# made by exams/act/make.py from exams/act/src/11-07.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# In a random sample of 80 students, 28 ride a bike to school. The school has 1,200 students. About how many ride a bike?
T(None,lambda A:(28/80*1200==420),[])
# A worker catches 60 fish, marks them and lets them go. Later she catches 50, and 4 have marks. About how many fish are in the lake?
T(None,lambda A:(60*50/4==750),[])
# A spinner gives 0, 5 or 10 points with probabilities 0.5, 0.3 and 0.2. Find the expected value.
T(None,lambda A:(abs(5*.3+10*.2-3.5)<1e-9),[])
# A store expects 0, 1 or 2 broken cups in a box, with probabilities 0.80, 0.15 and 0.05. How many broken cups should it expect in 400 boxes?
T(None,lambda A:(abs(400*.25-100)<1e-9),[])
# A game costs nothing. You win 12 points with probability $\frac14$ and lose 3 points if you do not. Find the expected value.
T(None,lambda A:(12*Rational(1,4)-3*Rational(3,4)==Rational(3,4)),[])
# In a random sample of 40 lamps, 3 do not work. About how many of 2{,}000 lamps do not work? 
T('150',lambda A:(3/40*2000),[])
# 45 birds are marked. Later 60 are caught, and 9 have marks. About how many birds are there? 
T('300',lambda A:(45*60/9),[])
# A result is 4 with probability 0.6 and 9 with probability 0.4. Find the expected value. 
T('6',lambda A:(4*.6+9*.4),[])
# A number cube has faces 1 to 6. Find the expected value of one roll. 
T('3.5',lambda A:(mean([1,2,3,4,5,6])),[])
# A machine makes 0, 1 or 2 mistakes with probabilities 0.7, 0.2 and 0.1. Find the expected number of mistakes. 
T('0.4',lambda A:(.2+.2),[])
# In a random sample, 62\% like a plan. The town has 15{,}000 people. About how many like it? 
T('9{,}300',lambda A:(.62*15000),[])
# In a random sample of 150 voters, 63 support a new road. There are 20{,}000 voters. Which is the best estimate of the number who support it?
T('8{,}400',lambda A:(63/150*20000),['6{,}300', '12{,}600', '9{,}450'])
# A ticket wins \$20 with probability 0.05, \$5 with probability 0.10, and nothing if not. What is the expected win for one ticket?
T('\\$1.50',lambda A:(20*.05+5*.1),['\\$12.50', '\\$25.00', '\\$3.75'])
# The expected number of points for one shot is 1.2. About how many points should a player expect from 50 shots?
T('60',lambda A:(50*1.2),['51.2', '42', '120'])
# $X$ is 1, 2 or 3. $P(1)=0.2$ and $P(2)=0.5$. What is the expected value of $X$?
T('2.1',lambda A:(.2+1+.9),['2', '1.2', '3'])
# A lake has 120 marked fish. In a random catch of 80 fish, 6 are marked. Which is the best estimate of the number of fish in the lake?
T('1{,}600',lambda A:(120*80/6),['720', '960', '9{,}600'])
print('ok',N[0])
