# Checks exams/statistics/02-04.tex: every number is computed again from the data in the problem, then compared with the printed text.
# Letters of the right choices, in order: DACBDBAC. Idea questions (no number) were solved again by hand.
from _apstat import *
topic('exams/statistics/02-04.tex')
# picture or table drawn from the data: box([('',(2,5,8,17,30),[])],0,32,4,'Minutes')
# picture or table drawn from the data: box([('',(10,28,40,46,50),[])],0,55,10,'Score')
A=('Store A',(2,6,9,12,19),[]);B=('Store B',(5,11,14,17,22),[31])
# picture or table drawn from the data: box([A,B],0,34,4,'Waiting time (minutes)',w=5)
# picture or table drawn from the data: box([A,B],0,34,4,'Waiting time (minutes)',w=5)
o=[4,5,5,6,6,6,7,7,8];n=[1,2,4,5,6,8,9,10,12]
assert med(o)==med(n)==6
# picture or table drawn from the data: dot(o,0,13,1,'',w=4.9,name='Line 1')
# picture or table drawn from the data: dot(n,0,13,1,'Minutes late',w=4.9,name='Line 2')
L=[52,55,58,61,63,64,70];R=[61,68,72,74,75,79,83,86];
chk(med(L),'','61')
chk(med(R),'1','74.5')
chk(med(R)-med(L),'1','13.5')
# picture or table drawn from the data: stem(R,key=False,left=L)
# picture or table drawn from the data: tab(['X','Y'],['$n$','Mean','SD'],[['40','24','5.0'],['40','22','1.5']],total=False,corner='Phone')
C=('East',(14,20,26,30,38),[]);D=('West',(10,18,21,24,33),[45])
# picture or table drawn from the data: box([C,D],8,48,8,'Speed (miles per hour)',w=4.7)
# picture or table drawn from the data: tab(['Red','Blue'],['Min','$Q_1$','Med','$Q_3$','Max'],[['40','90','120','150','200'],['60','100','110','125','260']],total=False,corner='Team')
chk(150+90,'','240')
chk(125+37.5,'1','162.5')
print('ok')
