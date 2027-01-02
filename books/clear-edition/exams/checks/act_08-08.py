# made by exams/act/make.py from exams/act/src/08-08.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# Find the 20th term of 5, 8, 11, 14, \dots
T(None,lambda A:(5+19*3==62),[])
# The 1st term is 40 and the common difference is $-6$. Find the 9th term.
T(None,lambda A:(40-48==-8),[])
# The 3rd term is 13 and the 8th term is 38. Find $d$ and the 1st term.
T(None,lambda A:(3+2*5==13 and 3+7*5==38),[])
# Which term of 7, 11, 15, \dots{} is 99?
T(None,lambda A:(7+23*4==99),[])
# Find the 6th term of 3, 6, 12, \dots
T(None,lambda A:(3*2**5==96),[])
# Find the 5th term of 81, $-27$, 9, \dots
T(None,lambda A:(81*Rational(-1,3)**4==1),[])
# The 2nd term is 10 and the 4th term is 40. All terms are positive. Find the 1st term.
T(None,lambda A:(5*2==10 and 5*2**3==40),[])
# Find the sum of the first 20 terms of 5, 8, 11, \dots
T(None,lambda A:(sum(5+3*q for q in range(20))==670),[])
# Find $2+4+8+\dots+256$.
T(None,lambda A:(sum(2**q for q in range(1,9))==510),[])
# A theater has 18 seats in row 1. Each row has 2 more seats than the row before. How many seats are in row 15?\par A~~30\quad B~~46\quad C~~48\quad D~~
T(None,lambda A:(18+28==46 and sum(18+2*q for q in range(15))==480),[])
# Find the 12th term of 9, 13, 17, \dots 
T('53',lambda A:(9+11*4),[])
# Find the 7th term of 2, 6, 18, \dots 
T('1{,}458',lambda A:(2*3**6),[])
# Find the 10th term of 50, 43, 36, \dots 
T('$-13$',lambda A:(50-63),[])
# Find the common ratio: 48, 36, 27, \dots 
T('$\\frac34$',lambda A:(Rational(36,48)),[])
# Find the sum of the first 10 terms of 3, 7, 11, \dots 
T('210',lambda A:(sum(3+4*q for q in range(10))),[])
# Find $1+2+3+\dots+60$. 
T('1{,}830',lambda A:(sum(range(61))),[])
# The 1st term is 6 and the 5th is 26. The sequence is arithmetic. Find $d$. 
T('5',lambda A:((26-6)/4),[])
# $a_1=3$ and $a_n=2a_{n-1}+1$. Find $a_4$. 
T('31',lambda A:(2*(2*(2*3+1)+1)+1),[])
# Which term of 2, 5, 8, \dots{} is 62? 
T('The 21st',lambda A:(2+20*3==62),[])
# What is the 50th term of 7, 10, 13, \dots?
T('154',lambda A:(7+49*3),['157', '150', '147'])
# The first term of a geometric sequence is 5 and the third is 45. If all terms are positive, what is the fourth?
T('135',lambda A:(45*3),['65', '405', '85'])
# Which formula gives the $n$th term of 12, 9, 6, 3, \dots?
T('$15-3n$',lambda A:([15-3*q for q in (1,2,3,4)]==[12,9,6,3]),['$12-3n$', '$9+3n$', '$12n-3$'])
# You save \$10 in week 1, \$15 in week 2, \$20 in week 3, and so on. How much have you saved in all after 12 weeks?
T('\\$450',lambda A:(sum(10+5*q for q in range(12))),['\\$65', '\\$390', '\\$600'])
# A ball drops 16 feet. Each bounce is half as high as the drop before it. How high is the 4th bounce?
T('1 foot',lambda A:(16*Rational(1,2)**4),['2 feet', '4 feet', '0.5 foot'])
# In an arithmetic sequence, $a_4=20$ and $a_{10}=2$. What is $a_7$?
T('11',lambda A:((20+2)/2),['9', '$-3$', '14'])
# What is the sum of the first 5 terms of 4, 12, 36, \dots?
T('484',lambda A:(sum(4*3**q for q in range(5))),['324', '160', '976'])
# The numbers 6, $x$, 24 are part of a geometric sequence of positive numbers. What is $x$?
T('12',lambda A:(sqrt(6*24)),['15', '18', '9'])
# How many terms are in 15, 22, 29, \dots, 141?
T('19',lambda A:((141-15)/7+1),['18', '20', '126'])
# $a_1=100$. Each term is 10\% less than the term before. Which is closest to $a_4$?
T('72.9',lambda A:(abs(100*.9**3-72.9)<1e-9),['70', '65.6', '81'])
print('ok',N[0])
