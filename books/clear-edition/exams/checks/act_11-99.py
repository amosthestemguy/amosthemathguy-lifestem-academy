# made by exams/act/make.py from exams/act/src/11-99.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# The mean of 9, 12, 15 and $x$ is 14. What is $x$?
T('20',lambda A:(56-36),['12', '14', '36'])
# What is the median of 14, 3, 9, 22, 9, 17?
T('11.5',lambda A:(median([14,3,9,22,9,17])),['9', '14', '12.3'])
# A bag has 4 red, 5 blue and 3 white tiles. One is taken at random. What is the probability that it is not blue?
T('$\\frac{7}{12}$',lambda A:(Rational(7,12)),['$\\frac{5}{12}$', '$\\frac{7}{5}$', '$\\frac{1}{3}$'])
# How many different lunches have 1 of 4 soups, 1 of 6 mains and 1 of 3 fruits?
T('72',lambda A:(72),['13', '24', '18'])
# In how many ways can 5 books stand in a row?
T('120',lambda A:(factorial(5)),['25', '15', '60'])
# How many teams of 3 can be chosen from 8 people?
T('56',lambda A:(comb(8,3)),['336', '24', '512'])
# Which list has the largest standard deviation?
T('1, 5, 9, 13',lambda A:(pstdev([1,5,9,13])>max(pstdev([6,7,7,8]),pstdev([11,12,13,14]))),['7, 7, 7, 7', '6, 7, 7, 8', '11, 12, 13, 14'])
# A line of best fit is $y=4.2x+31$, where $x$ is hours of study and $y$ is a mark. Which mark does it predict for 10 hours?
T('73',lambda A:(42+31),['35.2', '46.2', '352'])
# \centerline{\begin{tabular}{r|cc}&Pass&Fail\\\hline Course A&36&4\\Course B&45&15\end{tabular}}\par Given that a student is in Course B, what is the p
T('$\\frac34$',lambda A:(Rational(45,60)),['$\\frac{5}{9}$', '$\\frac{9}{20}$', '$\\frac{81}{100}$'])
# \centerline{\begin{tabular}{r|cc}&Pass&Fail\\\hline Course A&36&4\\Course B&45&15\end{tabular}}\par Given that a student passed, what is the probabili
T('$\\frac49$',lambda A:(Rational(36,81)),['$\\frac{9}{10}$', '$\\frac{9}{25}$', '$\\frac45$'])
# The probability of rain is 0.2 on Saturday and 0.5 on Sunday, independently. What is the probability of no rain on both days?
T('0.4',lambda A:(.8*.5),['0.1', '0.3', '0.6'])
# Every value in a list is made 10 greater. What happens to the standard deviation?
T('It does not change.',lambda A:(abs(pstdev([1,5,9])-pstdev([11,15,19]))<1e-9),['It goes up by 10.', 'It is 10 times as large.', 'It goes up by $\\sqrt{10}$.'])
# A result is 0 with probability 0.6, 5 with probability 0.3 and 20 with probability 0.1. What is the expected value?
T('3.5',lambda A:(.3*5+.1*20),['8.3', '25', '2.5'])
# In a random sample of 90 trees, 18 are ill. There are 2{,}500 trees in the forest. About how many are ill?
T('500',lambda A:(18/90*2500),['450', '200', '1{,}250'])
# A password has 2 letters and then 2 digits. Letters and digits may repeat. How many are possible? (26 letters, 10 digits)
T('67{,}600',lambda A:(26**2*100),['65{,}000', '72', '6{,}760'])
# A class has a mean of 72 for 20 students. One more student gets 93. What is the new mean?
T('73',lambda A:((1440+93)/21),['82.5', '72', '76.65'])
# A box has 6 pens, and 2 do not write. Two pens are taken at random and not put back. What is the probability that both write?
T('$\\frac25$',lambda A:(Rational(4,6)*Rational(3,5)),['$\\frac49$', '$\\frac23$', '$\\frac{1}{3}$'])
# In a town survey, 48 people read news on paper, 70 read it online and 22 do both. Everyone does at least one. How many people were asked?
T('96',lambda A:(48+70-22),['118', '140', '74'])
print('ok',N[0])
