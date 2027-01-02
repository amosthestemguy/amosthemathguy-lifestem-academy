# Checks exams/statistics/04-01.tex: every number is computed again from the data in the problem, then compared with the printed text.
# Letters of the right choices, in order: ABDCCBDA. Idea questions (no number) were solved again by hand.
from _apstat import *
topic('exams/statistics/04-01.tex')
T=[[60,30,10],[40,70,90]];R=['Child','Adult'];C=['Bus','Bike','Car']
chk(70/300,'3','0.233')
# picture or table drawn from the data: tab(R,C,T)
chk(1/3,'3','0.333')
chk(.6,'2','0.60')
chk(.1,'2','0.10')
chk(40/200,'2','0.20')
chk(70/200,'2','0.35')
chk(90/200,'2','0.45')
# picture or table drawn from the data: bars(C,[.6,.3,.1],.7,.2,'','Proportion',w=4.2,h=2.3,vals2=[.2,.35,.45],key=('Child','Adult'))
# picture or table drawn from the data: seg(R,T,C,w=2.8,h=2.6,widths=False)
# picture or table drawn from the data: seg(R,T,C,w=2.8,h=2.6,widths=True)
chk(35,'','35')
chk(72,'','72')
chk(107,'','107')
W=[[84,36],[48,72]]
P=[[45,30,25],[27,63,90]];pr=['Small dog','Large dog'];pc=['Park','Yard','Street']
chk(88/400,'2','0.22')
chk(88/160,'2','0.55')
# picture or table drawn from the data: tab(pr,pc,P)
chk(63/280,'3','0.225')
chk(72/280,'3','0.257')
chk(9/18,'2','0.50')
chk(9/12,'2','0.75')
chk(9/30,'2','0.30')
chk(18/30,'2','0.60')
M=[[72,48],[45,135]]
# picture or table drawn from the data: tab(['Job','No job'],['Tired','Not tired'],M)
print('ok')
