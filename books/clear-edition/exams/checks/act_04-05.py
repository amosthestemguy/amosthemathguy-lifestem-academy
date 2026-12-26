# made by exams/act/make.py from exams/act/src/04-05.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# A pump fills 45 liters in 6 minutes. How long does it need for 210 liters?
T(None,lambda A:(210/(45/6)==28),[])
# A car uses 5 gallons for 160 miles. Fuel costs \$3.50 a gallon. What does a trip of 400 miles cost?
T(None,lambda A:(400/(160/5)*3.5==43.75),[])
# Ana types 240 words in 4 minutes. Ben types 210 words in 3 minutes. Together, how long do they need for 1,950 words?
T(None,lambda A:(1950/(240/4+210/3)==15),[])
# You drive 120 miles at 60 miles per hour and return at 40 miles per hour. What is your average speed?
T(None,lambda A:(240/(120/60+120/40)==48),[])
# A runner goes 6 km in 30 minutes, then 4 km in 30 minutes. What is the average speed in km per hour?
T(None,lambda A:((6+4)/(0.5+0.5)==10),[])
# A \$80 coat is 30\% off. Then 5\% tax is added. What do you pay?
T(None,lambda A:(abs(80*.7*1.05-58.8)<1e-9),[])
# A price goes up 20\%, then down 20\%. What is the total change?
T(None,lambda A:(abs(1.2*.8-.96)<1e-9),[])
# After a 15\% raise, a worker earns \$20.70 an hour. What was the old pay?
T(None,lambda A:(abs(20.7/1.15-18)<1e-9),[])
# 40\% of the 150 students play a sport. Of those, 25\% swim. How many swim?
T(None,lambda A:(150*.4*.25==15),[])
# A 12-ounce box costs \$3.00. An 18-ounce box costs \$4.05. What percent less per ounce is the large box?\par A~~2.5\%\quad B~~10\%\quad C~~11\%\quad D
T(None,lambda A:(abs((3/12-4.05/18)/(3/12)-.1)<1e-9),[])
# A tap drips 18 mL in 4 minutes. How many mL is that in one hour? 
T('270 mL',lambda A:(18/4*60),[])
# 5 notebooks cost \$8.75. What do 8 cost? 
T('\\$14.00',lambda A:(8.75/5*8),[])
# Drive 150 miles at 50 miles per hour, then 150 miles at 75. Find the average speed. 
T('60 miles per hour',lambda A:(300/(150/50+150/75)),[])
# A \$60 bag is 25\% off. Then 8\% tax is added. What do you pay? 
T('\\$48.60',lambda A:(60*.75*1.08),[])
# A price goes up 10\%, then up 10\% again. What is the total change? 
T('Up 21\\%',lambda A:(abs(1.1*1.1-1.21)<1e-9),[])
# After a 20\% cut, a phone costs \$240. What was the old price? 
T('\\$300',lambda A:(240/.8),[])
# A printer makes 45 pages in 2 minutes. How long for 360 pages? 
T('16 minutes',lambda A:(360/22.5),[])
# One pipe fills 5 gallons a minute. Another fills 7. How long for 180 gallons together? 
T('15 minutes',lambda A:(180/12),[])
# A town of 8{,}000 grows by 5\%, then by 10\%. Find the new number. 
T('9{,}240',lambda A:(8000*1.05*1.1),[])
# 60\% of 250 people voted. 30\% of the voters chose Lee. How many chose Lee? 
T('45',lambda A:(250*.6*.3),[])
# Change 15 meters per second to kilometers per hour. 
T('54 kilometers per hour',lambda A:(15*3600/1000),[])
# A tree of 12 feet grows to 15 feet. Find the percent increase. 
T('25\\%',lambda A:((15-12)/12*100),[])
# A cyclist rides 30 miles at 15 miles per hour, then 30 miles at 10 miles per hour. What is the average speed, in miles per hour?
T('12',lambda A:(60/(30/15+30/10)),['12.5', '25', '13'])
# A store buys a lamp for \$40. It adds 50\%. Later it takes 20\% off. What is the final price?
T('\\$48',lambda A:(40*1.5*.8),['\\$52', '\\$60', '\\$32'])
# Paint covers 350 square feet per gallon. A room has 1{,}200 square feet of wall. Paint is sold only in whole gallons at \$28. What is the cost of one 
T('\\$112',lambda A:(ceil(1200/350)*28),['\\$84', '\\$96', '\\$98'])
# In a class, 12 of 30 students wear glasses. In the school, the percent is the same. There are 450 students. How many wear glasses?
T('180',lambda A:(12/30*450),['150', '270', '37.5'])
# A price falls from \$250 to \$200. By what percent must it now rise to return to \$250?
T('25\\%',lambda A:((250-200)/200*100),['20\\%', '50\\%', '125\\%'])
# A machine makes 8 parts every 3 minutes. Working 7 hours a day, how many days does it need for 5{,}600 parts?
T('5',lambda A:(5600/(8/3*60*7)),['6', '15', '35'])
# $A$ is 150\% of $B$. What percent of $A$ is $B$?
T('$66\\frac23$\\%',lambda A:(abs(1/1.5-2/3)<1e-9),['50\\%', '150\\%', '75\\%'])
# A plane flies 2{,}100 miles in 4 hours 12 minutes. What is its average speed, in miles per hour?
T('500',lambda A:(2100/4.2),['509.7', '525', '420'])
# A bank account of \$500 gains 4\% each year. How much is in it after 2 years?
T('\\$540.80',lambda A:(500*1.04**2),['\\$540.00', '\\$520.00', '\\$580.00'])
# Tea costs \$9 a pound and dried mint \$6 a pound. You mix 2 pounds of tea with 4 pounds of mint. What is the cost per pound of the mix?
T('\\$7.00',lambda A:((2*9+4*6)/6),['\\$7.50', '\\$8.00', '\\$42.00'])
print('ok',N[0])
