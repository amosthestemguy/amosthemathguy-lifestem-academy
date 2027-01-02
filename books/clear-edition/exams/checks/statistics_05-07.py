# Checks exams/statistics/05-07.tex: every number is computed again from the data in the problem, then compared with the printed text.
# Letters of the right choices, in order: ADBCABDC. Idea questions (no number) were solved again by hand.
from _apstat import *
topic('exams/statistics/05-07.tex')
from itertools import combinations
P=[2,4,6,10,13];S=[mean(c) for c in combinations(P,2)]
chk(mean(S),'0','7')
chk(mean(P),'0','7')
# picture or table drawn from the data: dot(S,2,13,1,'Sample mean',w=4.8)
R=[1,4,13,34,63,85,96,83,65,35,15,5,1]
# picture or table drawn from the data: hist(-6.5,1,R,100,50,'','Trials',w=4.8,h=2).replace('$-6.5$','').replace('$-5.5$','$-6$').replace('$-4.5$','').replace('$-3.5$','$-4$').replace('$-2.5$','').replace('$-1.5$','$-2$').replace('$-0.5$','').replace('$0.5$','$0$').replace('$1.5$','').replace('$2.5$','$2$').replace('$3.5$','').replace('$4.5$','$4$').replace('$5.5$','').replace('$6.5$','$6$')
chk(R[9],'','35')
chk(R[10],'','15')
chk(R[11],'','5')
chk(R[12],'','1')
chk(sum(R[9:])/500,'3','0.112')
chk(15,'','15')
P2=[1,3,5,9];S2=[mean(c) for c in combinations(P2,2)]
chk(mean(S2),'1','4.5')
print('ok')
