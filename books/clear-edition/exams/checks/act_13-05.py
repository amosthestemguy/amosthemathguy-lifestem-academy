# made by exams/act/make.py from exams/act/src/13-05.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# In Study 1, by how much did the dough at $40^\circ$C rise?
T('8 cm',lambda A:(11-3),['11 cm', '3 cm', '6 cm'])
print('ok',N[0])
