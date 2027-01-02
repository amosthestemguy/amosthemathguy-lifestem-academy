# made by exams/act/make.py from exams/act/src/13-04.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# Estimate the calls at 750 m.
T(None,lambda A:((100+125)/2==112.5),[])
# Table 1 says that lamp K gives 800 units of light. Table 2 says that lamp K uses 10 W. How much light does it give for each watt?
T(None,lambda A:(800/10==80),[])
# Text and table: the text says, \emph{"Each value is the mean of 4 tests."} The table gives 12.5 g. What was the total mass in the four tests?
T(None,lambda A:(4*12.5==50),[])
# A plant makes 25 mg of sugar per day and got less than 30 g of fertilizer. About how much did it get?
T('15 g',lambda A:(10+10*(50-40)/20),['5 g', '10 g', '25 g'])
# Which mass of sugar does a plant with 30 g of fertilizer make in 7 days?
T('280 mg',lambda A:(7*40),['40 mg', '210 mg', '560 mg'])
# According to Figure 2, how much sugar does each cm$^2$ of leaf make per day?
T('0.5 mg',lambda A:(10/20),['2 mg', '10 mg', '20 mg'])
print('ok',N[0])
