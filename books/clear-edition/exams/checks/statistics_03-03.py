# Checks exams/statistics/03-03.tex: every number is computed again from the data in the problem, then compared with the printed text.
# Letters of the right choices, in order: ABDCACBD. Idea questions (no number) were solved again by hand.
from _apstat import *
topic('exams/statistics/03-03.tex')
chk(60/1200,'0%','5\\%')
chk(900/60,'','15')
chk(2400//80,'','30')
print('ok')
