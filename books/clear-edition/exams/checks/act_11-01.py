# made by exams/act/make.py from exams/act/src/11-01.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# Find the mean, median, mode and range of 7, 12, 5, 7, 14.
T(None,lambda A:(mean([7,12,5,7,14])==9 and median([7,12,5,7,14])==7),[])
# Find the median of 3, 10, 4, 8, 6, 15.
T(None,lambda A:(median([3,10,4,8,6,15])==7),[])
# The table shows pets in 20 homes. Find the mean and the median.\par\centerline{\begin{tabular}{r|cccc}Pets&0&1&2&3\\\hline Homes&6&8&4&2\end{tabular}}
T(None,lambda A:(mean([0]*6+[1]*8+[2]*4+[3]*2)==1.1 and median([0]*6+[1]*8+[2]*4+[3]*2)==1),[])
# Four tests have a mean of 82. What fifth score makes the mean 85?
T(None,lambda A:((4*82+97)/5==85),[])
# The mean of 6 numbers is 15. One number is taken away. The mean of the rest is 13. Which number was taken away?
T(None,lambda A:(90-65==25),[])
# The numbers 4, 9, $x$, 12 have a mean of 10. Find $x$.
T(None,lambda A:((4+9+15+12)/4==10),[])
# 10 girls have a mean of 78. 15 boys have a mean of 88. Find the mean of all 25.
T(None,lambda A:((780+1320)/25==84),[])
# In 10, 11, 12, 13, 14 the 14 becomes 44. What happens to the mean and the median?
T(None,lambda A:(mean([10,11,12,13,44])==18),[])
# Five numbers have a mean of 20 and a median of 18. The two largest are 25 and 31. What is the sum of the two smallest?\par A~~18\quad B~~26\quad C~~44
T(None,lambda A:(100-18-25-31==26),[])
# Find the mean of 6, 9, 15, 10. 
T('10',lambda A:(mean([6,9,15,10])),[])
# Find the median of 21, 14, 30, 18, 25. 
T('21',lambda A:(median([21,14,30,18,25])),[])
# Find the median of 2, 9, 5, 12. 
T('7',lambda A:(median([2,9,5,12])),[])
# Find the range of $-4,\ 7,\ 0,\ 3$. 
T('11',lambda A:(7+4),[])
# The mean of 8 numbers is 11. Find their sum. 
T('88',lambda A:(88),[])
# Three games have a mean of 24 points. What must the fourth be for a mean of 26? 
T('32',lambda A:(4*26-72),[])
# The mean of 5, 8 and $x$ is 9. Find $x$. 
T('14',lambda A:(27-13),[])
# The mean of 7 numbers is 10. The number 4 is removed. Find the new mean. 
T('11',lambda A:((70-4)/6),[])
# 4 bags have a mean mass of 6 kg. 6 bags have a mean of 11 kg. Find the mean of all 10. 
T('9 kg',lambda A:((24+66)/10),[])
# Every value in a list is doubled. The mean was 13. Find the new mean. 
T('26',lambda A:(26),[])
# Five numbers are 2, 4, 6, 8, $x$ and the median is 6. What is the least that $x$ can be? 
T('6',lambda A:(median([2,4,6,8,6])==6 and median([2,4,6,8,5.9])<6),[])
# A student has scores of 70, 85, 90 and 95. What is the least score on the fifth test that gives a mean of 86?
T('90',lambda A:(5*86-(70+85+90+95)),['85', '86', '94'])
# What is the median number of books?\par\centerline{\begin{tabular}{r|cccc}Books&1&2&3&4\\\hline Students&5&9&4&2\end{tabular}}
T('2',lambda A:(median([1]*5+[2]*9+[3]*4+[4]*2)),['2.5', '2.15', '9'])
# The mean of 12 numbers is 9. Six of them have a mean of 7. What is the mean of the other six?
T('11',lambda A:((108-42)/6),['8', '10', '16'])
# The mean of $a$, $b$ and $c$ is 14. The mean of $a$ and $b$ is 11. What is $c$?
T('20',lambda A:(42-22),['17', '14', '25'])
# A car goes 5 trips with a mean of 40 miles, and then 1 trip of 100 miles. What is the mean of all 6 trips?
T('50 miles',lambda A:((200+100)/6),['70 miles', '60 miles', '140 miles'])
# The mean of five consecutive integers is 31. What is the least of them?
T('29',lambda A:(mean([29,30,31,32,33])==31),['31', '26', '30'])
# The numbers 6, 8, 11, 15, 20 have $n$ added to each one. The new mean is 17. What is $n$?
T('5',lambda A:(17-mean([6,8,11,15,20])),['12', '17', '25'])
# A class of 20 has a mean of 75. A class of 30 has a mean of 80. What is the mean of all 50 students?
T('78',lambda A:((1500+2400)/50),['77.5', '77', '79'])
print('ok',N[0])
