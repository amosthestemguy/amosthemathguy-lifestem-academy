# made by exams/act/make.py from exams/act/src/04-01.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# Write 360 as a product of primes.
T(None,lambda A:(2**3*3**2*5==360),[])
# Find the greatest common factor and the least common multiple of 24 and 90.
T(None,lambda A:(gcd(24,90)==6 and lcm(24,90)==360),[])
# How many factors does 72 have?
T(None,lambda A:(len(divisors(72))==12),[])
# Two lights flash every 18 s and every 24 s. They flash together now. When will they flash together again?
T(None,lambda A:(lcm(18,24)==72),[])
# You have 42 pens and 70 pads. You make equal bags with none left over. What is the greatest number of bags?
T(None,lambda A:(gcd(42,70)==14),[])
# The pattern $\triangle\ \square\ \circ\ \star$ repeats. What is the 90th shape?
T(None,lambda A:(90%4==2),[])
# What is the units digit of $7^{50}$?
T(None,lambda A:(7**50%10==9),[])
# A number $n$ leaves remainder 5 when it is divided by 8. What is the remainder when $3n$ is divided by 8?
T(None,lambda A:(15%8==7 and 39%8==7),[])
# What is the least positive number that has remainder 1 when divided by 4, by 5 and by 6?\par A~~31\quad B~~61\quad C~~91\quad D~~121
T(None,lambda A:(min(q for q in range(2,200) if q%4==q%5==q%6==1)==61),[])
# Write 84 as a product of primes. 
T('$2^2\\cdot 3\\cdot 7$',lambda A:(4*21==84),[])
# Find the GCF of 36 and 60. 
T('12',lambda A:(gcd(36,60)),[])
# Find the LCM of 12 and 15. 
T('60',lambda A:(lcm(12,15)),[])
# How many factors does 48 have? 
T('10',lambda A:(len(divisors(48))),[])
# What is the remainder when 100 is divided by 7? 
T('2',lambda A:(100%7),[])
# What is the units digit of $3^{23}$? 
T('7',lambda A:(3**23%10),[])
# What is the units digit of $2^{40}$? 
T('6',lambda A:(2**40%10),[])
# List the prime numbers between 20 and 40. 
T('23, 29, 31, 37',lambda A:(list(primerange(20,40))==[23,29,31,37]),[])
# Today is Tuesday. What day will it be in 100 days? 
T('Thursday',lambda A:(100%7==2),[])
# If $n$ is odd, is $n^2+n$ odd or even? 
T('Even',lambda A:(all((q*q+q)%2==0 for q in range(1,20,2))),[])
# Find the greatest prime factor of 210. 
T('7',lambda A:(max(primefactors(210))),[])
# Two buses leave together at 8:00. One leaves every 12 minutes, the other every 20. When do they next leave together? 
T('9:00',lambda A:(lcm(12,20)==60),[])
# What is the least common multiple of 8, 12 and 30?
T('120',lambda A:(lcm(8,12,30)),['60', '240', '2{,}880'])
# Which number is a factor of 90 but not a factor of 60?
T('18',lambda A:(90%18==0 and 60%18!=0),['15', '30', '12'])
# A gardener has 48 roses and 72 lilies. She makes equal bunches with no flowers left. What is the greatest number of bunches?
T('24',lambda A:(gcd(48,72)),['12', '144', '6'])
# The digits of $\frac{4}{11}=0.363636\dots$ repeat. What is the 75th digit after the decimal point?
T('3',lambda A:(int(4*10**75//11)%10),['6', '0', '4'])
# When $n$ is divided by 6, the remainder is 4. What is the remainder when $n+5$ is divided by 6?
T('3',lambda A:((10+5)%6),['9', '5', '1'])
# If $p$ and $q$ are different primes, how many factors does $pq$ have?
T('4',lambda A:(len(divisors(15))),['2', '3', '1'])
# If $k$ is any whole number, which is always odd?
T('$4k+3$',lambda A:(all((4*q+3)%2==1 for q in range(9))),['$3k$', '$k+1$', '$k^2$'])
# What is the least number that must be multiplied by 54 to make a perfect square?
T('6',lambda A:(min(q for q in range(1,60) if sqrt(54*q).is_integer)),['2', '3', '54'])
# If $a<0$ and $b<0$, which must be negative?
T('$a+b$',lambda A:(-2-5<0 and (-2)*(-5)>0 and -2+5>0),['$ab$', '$a-b$', '$\\frac{a}{b}$'])
# How many multiples of 7 are there from 1 to 200?
T('28',lambda A:(200//7),['29', '27', '30'])
print('ok',N[0])
