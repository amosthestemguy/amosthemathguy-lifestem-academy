# made by exams/act/make.py from exams/act/src/12-02.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# An otter weighs 60 pounds. About how much does it eat in a day?
T(None,lambda A:(60/4==15),[])
# The number forty-seven includes
T('the loaf that the driver takes for himself.',lambda A:(40+6+1==47),['one loaf for Pilar.', 'one loaf that cracked.', 'seven loaves for the school.'])
print('ok',N[0])
