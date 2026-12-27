# made by exams/act/make.py from exams/act/src/12-08.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# In which season was the growth smallest? 
T('Winter (from 300 to 350)',lambda A:(min(500-400,800-500,500-400,350-300)==50),[])
# According to the graph, by how much did the number of people on foot grow in summer?
T('300 per day',lambda A:(800-500),['100 per day', '800 per day', '500 per day'])
print('ok',N[0])
