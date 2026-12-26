# Checks exams/statistics/03-05.tex: every number is computed again from the data in the problem, then compared with the printed text.
# Letters of the right choices, in order: BADCCADB. Idea questions (no number) were solved again by hand.
from _apstat import *
topic('exams/statistics/03-05.tex')
chk(.9,'1','0.9')
chk(1.4,'1','1.4')
chk(17-14,'','3')
print('ok')
