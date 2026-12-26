# Checks exams/statistics/01-03.tex: every number is computed again from the data in the problem, then compared with the printed text.
# Letters of the right choices, in order: BCDAACBD. Idea questions (no number) were solved again by hand.
from _apstat import *
topic('exams/statistics/01-03.tex')
d=[2,3,3,4,4,4,5,5,6,9]
# picture or table drawn from the data: dot(d,1,10,1,'Trips to the park')
chk(4/10,'1','0.4')
s=[42,45,51,53,53,58,60,64,67,75]
# picture or table drawn from the data: stem(s,unit=' years')
L=[61,64,72,72,75,83];R=[58,66,69,74,81,87,90]
chk(min(L),'','61')
chk(max(L),'','83')
chk(min(R),'','58')
chk(max(R),'','90')
# picture or table drawn from the data: stem(R,key=False,left=L)
w=[12,14,17,21,22,23,25,26,28,28,31,33,34,37,42,45,46,58,59,33];B=bins(w,10,10,5);assert sum(B)==20
chk(lst(sorted(w)),'','12, 14, 17, 21, 22, 23, 25, 26, 28, 28, 31, 33, 33, 34, 37, 42, 45, 46, 58, 59')
chk(B[0],'','3')
chk(B[1],'','7')
chk(B[2],'','5')
chk(B[3],'','3')
chk(B[4],'','2')
# picture or table drawn from the data: hist(10,10,B,8,2,'Waiting time (minutes)','People')
chk(10/20,'2','0.50')
B2=bins(w,10,5,10)
# picture or table drawn from the data: hist(10,5,B2,5,1,'Waiting time (minutes)','People',every=2)
rf=[.10,.25,.35,.20,.10]
chk(.2+.1,'2','0.30')
chk(.3*80,'','24')
# picture or table drawn from the data: hist(0,10,rf,.4,.1,'Length (cm)','Relative frequency')
chk(8/12,'2','0.67')
p=[0,1,1,1,2,2,3,3,5,8,0,1]
# picture or table drawn from the data: dot(p,0,8,1,'Pets')
chk(4/12,'2','0.33')
chk(4+9+6+1,'','20')
chk(1-.15-.4-.3,'2','0.15')
h=[2,6,9,5,3]
# picture or table drawn from the data: hist(50,10,h,10,2,'High temperature (degrees F)','Days',w=4.8,h=2.2)
chk(sum(h),'','25')
chk(8/25,'2','0.32')
chk(6/30,'2','0.20')
chk(.15*40,'','6')
chk(3/12,'2','0.25')
chk(8/12,'2','0.67')
chk(', '.join(map(str,bins([62,88,75,91,70,84,77,68,95,73,82,79,86,71,90],60,10,4))),'','2, 6, 4, 3')
chk(7/15,'2','0.47')
print('ok')
