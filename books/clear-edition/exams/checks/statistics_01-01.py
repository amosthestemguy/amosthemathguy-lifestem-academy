# Checks exams/statistics/01-01.tex: every number is computed again from the data in the problem, then compared with the printed text.
# Letters of the right choices, in order: DBACADBCA. Idea questions (no number) were solved again by hand.
from _apstat import *
topic('exams/statistics/01-01.tex')
chk(24*60/6,'','240')
chk(212/400,'0%','53\\%')
chk(102/170,'1z','0.6')
print('ok')
