# made by exams/act/make.py from exams/act/src/13-08.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# What percent of the hives were empty? 
T('30\\%',lambda A:(60/200*100),[])
print('ok',N[0])
