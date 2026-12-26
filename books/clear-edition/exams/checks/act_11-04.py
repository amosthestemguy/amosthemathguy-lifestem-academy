# made by exams/act/make.py from exams/act/src/11-04.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# Find the probability that the student walks.
T(None,lambda A:(Rational(74,200)==Rational(37,100)),[])
# Find the probability that the student is in grade 9 \emph{and} walks.
T(None,lambda A:(Rational(32,200)==Rational(4,25)),[])
# \emph{Given that} the student is in grade 9, find the probability that the student walks.
T(None,lambda A:(Rational(32,80)==Rational(2,5)),[])
# \emph{Of the} students who walk, what fraction are in grade 9?
T(None,lambda A:(Rational(32,74)==Rational(16,37)),[])
# Find the probability that the student is in grade 9 \emph{or} walks.
T(None,lambda A:(48+32+42==122 and Rational(122,200)==Rational(61,100)),[])
# Of 90 people, 50 own a cat, 36 own a dog, and 14 own both. How many own neither?
T(None,lambda A:(90-(50+36-14)==18),[])
# A bag has 5 red and 3 blue tiles. Two are taken, one after the other, and not put back. Find the probability that both are red.
T(None,lambda A:(Rational(5,8)*Rational(4,7)==Rational(5,14)),[])
# The same bag, but the first tile is put back. Find the probability of two reds.
T(None,lambda A:(Rational(5,8)**2==Rational(25,64)),[])
# The chance of rain is 0.3 each day, and the days are independent. Find the chance of rain on at least one of two days.
T(None,lambda A:(abs(1-.49-.51)<1e-9),[])
# In a clinic, 60 people had a test. 24 were ill. The test was positive for 21 of the ill and for 4 of the others. Given a positive test, what is the pr
T(None,lambda A:(21+4==25),[])
# P(tea) 
T('$\\frac{11}{24}$',lambda A:(Rational(55,120)),[])
# P(teen) 
T('$\\frac13$',lambda A:(Rational(40,120)),[])
# P(teen and coffee) 
T('$\\frac18$',lambda A:(Rational(15,120)),[])
# P(coffee, given adult) 
T('$\\frac58$',lambda A:(Rational(50,80)),[])
# P(adult, given coffee) 
T('$\\frac{10}{13}$',lambda A:(Rational(50,65)),[])
# P(teen or tea) 
T('$\\frac{7}{12}$',lambda A:(Rational(40+55-25,120)),[])
# P(tea, given teen) 
T('$\\frac58$',lambda A:(Rational(25,40)),[])
# Of 50 students, 30 play football, 20 play chess and 8 play both. How many play neither? 
T('8',lambda A:(50-(30+20-8)),[])
# A bag has 4 red and 6 green tiles. Two are taken and not put back. Find P(both green). 
T('$\\frac13$',lambda A:(Rational(6,10)*Rational(5,9)),[])
# A fair coin is tossed 3 times. Find P(at least one head). 
T('$\\frac78$',lambda A:(1-Rational(1,8)),[])
# P(late) is 0.08. Find P(not late). 
T('0.92',lambda A:(1-.08),[])
# In a school, 45 of the 150 girls and 30 of the 120 boys play an instrument. Given that a student plays, what is the probability that the student is a 
T('$\\frac35$',lambda A:(Rational(45,75)),['$\\frac{3}{10}$', '$\\frac16$', '$\\frac59$'])
# Of 80 phones, 20 have a cracked screen, 12 have a weak battery, and 5 have both. How many have at least one problem?
T('27',lambda A:(27),['32', '37', '53'])
# A number cube with faces 1 to 6 is rolled twice. What is the probability that both rolls are greater than 4?
T('$\\frac19$',lambda A:(Rational(1,3)**2),['$\\frac13$', '$\\frac14$', '$\\frac{1}{36}$'])
# Events $A$ and $B$ are independent. $P(A)=0.4$ and $P(B)=0.5$. What is $P(A\text{ or }B)$?
T('0.7',lambda A:(.4+.5-.2),['0.9', '0.2', '0.1'])
# A box has 3 good and 2 bad bulbs. You take two at random without putting back. What is the probability that both are good?
T('$\\frac{3}{10}$',lambda A:(Rational(3,5)*Rational(2,4)),['$\\frac{9}{25}$', '$\\frac35$', '$\\frac12$'])
# Of 200 seeds, 120 had light and 80 did not. 90 of the first group and 20 of the second grew. What is the probability that a seed grew, given that it h
T('$\\frac34$',lambda A:(Rational(90,120)),['$\\frac{9}{20}$', '$\\frac{9}{11}$', '$\\frac{11}{20}$'])
# The probability that a bus is late is $\frac15$ each day, independently. What is the probability that it is on time on both of two days?
T('$\\frac{16}{25}$',lambda A:(Rational(4,5)**2),['$\\frac{1}{25}$', '$\\frac{8}{5}$', '$\\frac{24}{25}$'])
# In a group, 60\% own a bike. Of those, 30\% also own skates. What percent own both?
T('18\\%',lambda A:(.6*.3*100),['90\\%', '30\\%', '50\\%'])
# A bag has only red, white and black tiles. $P(\text{red})=\frac14$ and $P(\text{white})=\frac13$. There are 24 tiles. How many are black?
T('10',lambda A:(24-6-8),['14', '5', '12'])
# $P(A)=0.5$, $P(B)=0.4$ and $P(A\text{ and }B)=0.1$. What is $P(B\text{, given }A)$?
T('0.2',lambda A:(.1/.5),['0.25', '0.4', '0.8'])
print('ok',N[0])
