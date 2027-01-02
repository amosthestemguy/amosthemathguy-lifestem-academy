# Checks exams/statistics/01-04.tex: every number is computed again from the data in the problem, then compared with the printed text.
# Letters of the right choices, in order: CDBACDBA. Idea questions (no number) were solved again by hand.
from _apstat import *
topic('exams/statistics/01-04.tex')
# picture or table drawn from the data: hist(0,10,[14,9,5,3,2,1],15,5,'Age (years)','People',h=2.1)
# picture or table drawn from the data: hist(0,2,[1,2,4,9,14],15,5,'Score','Students',h=2.1)
# picture or table drawn from the data: hist(480,10,[2,6,11,12,6,2],15,5,'Weight (grams)','Loaves',h=2.1)
# picture or table drawn from the data: hist(10,5,[3,10,6,2,5,11,4],15,5,'Height (cm)','Plants',h=2.1)
# picture or table drawn from the data: hist(0,1,[10,9,11,10,10,9,11,10,11,9],15,5,'Last digit','Numbers',h=2.1)
g=[2,3,3,4,4,4,5,5,6,14]
# picture or table drawn from the data: dot(g,0,16,2,'Days of leave')
v=[1,2,2,3,3,3,4,4,5,5,6,7,9,15]
# picture or table drawn from the data: dot(v,0,16,2,'Waiting time (minutes)')
chk(30/40,'0%','75\\%')
# picture or table drawn from the data: hist(0,1,[6,13,11,5,3,2],15,5,'Repair time (hours)','Repairs',h=2.1)
# picture or table drawn from the data: dot([10,11,11,12,12,12,12,13,13,14,20],9,21,2,'Length of a nail (mm)')
# picture or table drawn from the data: hist(0,20,[22,15,7,4,2],25,5,'Emails','Workers',w=4.6,h=2)
# picture or table drawn from the data: dot([1,2,2,3,3,3,4,4,5,5,6,8,9,12,18],0,20,4,'Books')
chk(7/15,'2','0.47')
print('ok')
