# Checks exams/statistics/03-02.tex: every number is computed again from the data in the problem, then compared with the printed text.
# Letters of the right choices, in order: ACBDBDCA. Idea questions (no number) were solved again by hand.
from _apstat import *
topic('exams/statistics/03-02.tex')
chk(2*3,'','6')
chk(4*2,'','8')
print('ok')
