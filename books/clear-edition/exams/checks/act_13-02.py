# made by exams/act/make.py from exams/act/src/13-02.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# During which 5 minutes did the metal cup lose the most heat?
T(None,lambda A:(max(80-60,60-47,47-38,38-32)==20),[])
# After 20 minutes, how much warmer was the tea in foam than in clay?
T(None,lambda A:(69-51==18),[])
# According to Figure 1, at which time was the temperature in the metal cup closest to $30^\circ$C?\par A~~5 minutes\quad B~~10 minutes\quad C~~15 minut
T(None,lambda A:(min([(abs(v-30),u) for u,v in [(5,60),(10,47),(15,38),(25,28)]])[1]==25),[])
# Figure 2: at which places were more moths than flies caught? 
T('Field, garden and forest',lambda A:([q for q,(u,v) in dict(field=(30,60),garden=(20,30),forest=(50,60),lake=(80,40)).items() if v>u]==['field','garden','forest']),[])
# Figure 2: how many insects were caught in the forest in all? 
T('110',lambda A:(50+60),[])
# Figure 1: how many degrees did the clay cup lose in the first 10 minutes? 
T('18 degrees',lambda A:(80-62==18),[])
# Figure 2: the number of flies at the lake is how many times the number of moths there?
T('2',lambda A:(80/40),['4', '40', '0.5'])
# Figure 2: at which place was the total number of insects smallest?
T('Garden',lambda A:(min(dict(field=90,garden=50,forest=110,lake=120).items(),key=lambda q:q[1])[0]=='garden'),['Field', 'Forest', 'Lake'])
# Figure 1: the difference between the foam cup and the metal cup from 5 to 25 minutes
T('increases.',lambda A:([77-60,74-47,71-38,69-32,67-28]==[17,27,33,37,39]),['decreases.', 'stays the same.', 'increases and then becomes zero.'])
# Figure 2: moths were what fraction of all insects caught in the field?
T('$\\frac23$',lambda A:(Rational(60,90)),['$\\frac12$', '$\\frac13$', '$\\frac34$'])
print('ok',N[0])
