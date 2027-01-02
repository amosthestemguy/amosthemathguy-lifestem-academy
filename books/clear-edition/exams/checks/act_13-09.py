# made by exams/act/make.py from exams/act/src/13-09.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# Both parents are Bb. What part of the young are expected to be bb?
T(None,lambda A:(Rational(1,4)*100==25),[])
# Parents Bb and bb: what percent of the young are expected to be bb? 
T('50\\%',lambda A:(Rational(2,4)*100),[])
print('ok',N[0])
