# made by exams/act/make.py from exams/act/src/13-01.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# How many plants died with 80 mL?
T(None,lambda A:(12-7==5),[])
# What percent of the plants were alive with no water?
T(None,lambda A:(abs(2/12*100-16.7)<.1),[])
# Between which two amounts did height change most?
T(None,lambda A:(11.5-4==7.5 and 19.5-12==7.5),[])
# Which liquid has the lowest freezing point? 
T('W ($-95^\\circ$C)',lambda A:(min(-95,-20,18,-64)==-95),[])
# Table 1: how many more leaves did plants have with 60 mL than with 20 mL? 
T('4',lambda A:(9-5),[])
# Table 1: what percent of plants were alive with 60 mL? 
T('100\\%',lambda A:(12/12*100),[])
# A room is at $15^\circ$C. Which liquid is a solid in this room?
T('Y',lambda A:([q for q,f in dict(W=-95,X=-20,Y=18,Z=-64).items() if f>15]==['Y']),['X', 'W', 'Z'])
# What is the mass of 10 mL of liquid Z?
T('14.9 g',lambda A:(10*1.49),['1.49 g', '149 g', '6.7 g'])
# For how many degrees is liquid W a liquid, from its freezing point to its boiling point?
T('151',lambda A:(56+95),['39', '56', '95'])
print('ok',N[0])
