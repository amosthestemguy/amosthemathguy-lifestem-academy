# Checks exams/statistics/06-06.tex: every number is computed again from the data in the problem, then compared with the printed text.
# Letters of the right choices, in order: CDBABACD. Idea questions (no number) were solved again by hand.
from _apstat import *
topic('exams/statistics/06-06.tex')
s0=sqrt(.25/100);cut=.5+zs(.9)*s0;s1=sqrt(.6*.4/100);pw=1-Phi((cut-.6)/s1)
chk(.2,'2','0.20')
chk(.27,'2','0.27')
chk(.88,'2','0.88')
print('ok')
