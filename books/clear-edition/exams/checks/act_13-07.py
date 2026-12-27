# made by exams/act/make.py from exams/act/src/13-07.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# A model says that the number of fish falls by 5 for every 5 degrees. Do the data fit?
T(None,lambda A:([35-40,29-35,14-29]==[-5,-6,-15]),[])
# On wood, glue M holds how many times as much as glue K? 
T('4.5',lambda A:(900/200),[])
print('ok',N[0])
