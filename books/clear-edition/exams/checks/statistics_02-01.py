# Checks exams/statistics/02-01.tex: every number is computed again from the data in the problem, then compared with the printed text.
# Letters of the right choices, in order: ABDCCBAD. Idea questions (no number) were solved again by hand.
from _apstat import *
topic('exams/statistics/02-01.tex')
a=[4,7,8,10,16];b=[12,15,15,18,20,28]
chk(mean(a),'','9')
chk(med(a),'','8')
chk(mean(b),'','18')
chk(med(b),'1','16.5')
chk(42/2,'','21')
chk(8*14,'','112')
chk(8*14,'','112')
chk(8*14+32,'','144')
chk(144/9,'','16')
fv=[0,1,2,3,4];fc=[3,8,10,6,3]
chk(sum(x*y for x,y in zip(fv,fc)),'','58')
chk(58/30,'2','1.93')
# picture or table drawn from the data: tab(list(map(str,fv)),['Homes'],[[c] for c in fc],corner='Phones',total=False)
p=[38,40,41,43,48];q=[38,40,41,43,148]
chk(mean(p),'','42')
chk(med(p),'','41')
chk(mean(q),'','62')
chk(med(q),'','41')
r=[41,44,47,50,52,55,58,60,63,66,68,70,73,75,78,81,84,88,91,96]
chk(lst(r),'','41, 44, 47, 50, 52, 55, 58, 60, 63, 66, 68, 70, 73, 75, 78, 81, 84, 88, 91, 96')
chk(14/20,'0%','70\\%')
# picture or table drawn from the data: scat([0,10,20,30,40,50],[0,20,50,75,90,100],(0,50,10),(0,100,25),'Time (minutes)','Percent of trips',w=4.6,h=2.6)[:-17]
chk(mean([6,9,11,14,15]),'','11')
chk(mean([21,5,13,9,17,25]),'','15')
chk(med([21,5,13,9,17,25]),'','15')
chk(60-46,'','14')
chk(88/11,'','8')
chk(38/50*100,'','76')
chk(27/20,'2','1.35')
chk(9.5,'1','9.5')
chk((160+186)/2,'','173')
chk(160+186/25,'2','167.44')
chk((25*160+186)/26,'','161')
chk((60+300)/40,'','9')
chk((6*30+10*10)/40,'','7')
chk(mean([1,9,10,10,11]),'1','8.2')
chk(mean([85,90,95,100,110,120,130,140,750]),'','180')
print('ok')
