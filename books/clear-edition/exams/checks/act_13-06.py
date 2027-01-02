# made by exams/act/make.py from exams/act/src/13-06.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# Four trials give 24.1, 24.0, 24.2 and 24.1 s. The true time is 26.0 s. Precise? Accurate?
T(None,lambda A:(mean([24.1,24.0,24.2,24.1])==24.1),[])
# How many drops were made in Study 1 in all? 
T('20',lambda A:(4*5),[])
# Study 3: which drop from 5 m would you expect, if the trend goes on?
T('3.2 s',lambda A:(round(2.6+.6,1)),['2.6 s', '2.8 s', '5.0 s'])
print('ok',N[0])
