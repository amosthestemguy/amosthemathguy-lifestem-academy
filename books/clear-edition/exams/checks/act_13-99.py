# made by exams/act/make.py from exams/act/src/13-99.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# As the temperature rose from $-20^\circ$C to $40^\circ$C, the time for battery T
T('increased and then decreased.',lambda A:([1,2,4,6,8,7,5].index(8)==4),['increased all the time.', 'decreased all the time.', 'did not change.'])
# According to Figure 1 and Table 1, which battery gives the most hours for each dollar at $20^\circ$C?
T('T, with 8 hours for \\$1',lambda A:(max(13/2,12/5,8/1)==8),['R, with 13 hours for \\$1', 'S, with 12 hours for \\$1', 'S, with 2.4 hours for \\$1'])
# A hiker needs a light battery for a mountain at $-20^\circ$C. Do the data support the choice of battery S?
T('Yes, because S lasted longest at $-20^\\circ$C and has the smallest mass.',lambda A:(max(2,8,1)==8 and min(23,15,19)==15),['Yes, because S is the cheapest.', 'No, because R lasted longest at $-20^\\circ$C.', 'No, because T has the smallest mass.'])
# Do the results of Study 2 support the claim that any living plants hold soil better than dead straw?
T('No, because young grass lost more soil than straw.',lambda A:(30>22),['No, because thick grass lost more soil than straw.', 'Yes, because thick grass lost the least soil.', 'Yes, because the tray with no cover lost the most soil.'])
# A hill with no plants has a slope of $20^\circ$. According to Study 3, when the water increases from 2 L to 4 L, the soil washed out becomes
T('more than twice as large.',lambda A:(160>2*60),['exactly twice as large.', 'less than twice as large.', 'half as large.'])
print('ok',N[0])
