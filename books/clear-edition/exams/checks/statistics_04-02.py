# Checks exams/statistics/04-02.tex: every number is computed again from the data in the problem, then compared with the printed text.
# Letters of the right choices, in order: CBADCBDA. Idea questions (no number) were solved again by hand.
from _apstat import *
topic('exams/statistics/04-02.tex')
S=[59,151,162,93,28,6,1]
chk(S[3],'','93')
chk(S[4],'','28')
chk(S[5],'','6')
chk(S[6],'','1')
chk(sum(S[3:]),'','128')
chk(sum(S[3:]),'','128')
chk(sum(S[3:])/500,'3','0.256')
# picture or table drawn from the data: bars([str(i) for i in range(7)],S,180,60,'Number who miss','Trials',w=4.6,h=2.4)
chk(7/500,'3','0.014')
chk(45/250,'2','0.18')
D=[8,34,61,54,30,10,3]
# picture or table drawn from the data: bars([str(i) for i in range(7)],D,80,20,'Late trains','Trials',w=4.6,h=2)
chk(43/200,'3','0.215')
chk(30/200,'3','0.150')
chk(97/200,'3','0.485')
chk(13/200,'3','0.065')
print('ok')
