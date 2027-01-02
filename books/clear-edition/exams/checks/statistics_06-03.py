# Checks exams/statistics/06-03.tex: every number is computed again from the data in the problem, then compared with the printed text.
# Letters of the right choices, in order: ADCBACDB. Idea questions (no number) were solved again by hand.
from _apstat import *
topic('exams/statistics/06-03.tex')
chk(.027,'3','0.027')
n1=1.96**2*.25/.03**2;n2=1.645**2*.2*.8/.04**2
chk(f'{n1:,.1f}','raw','1,067.1')
chk(n2,'1','270.6')
Z=1.96**2*.25/.05**2
chk(Z,'2','384.16')
chk(1.96**2*.09/.0025,'1','138.3')
chk(.08/3,'3','0.027')
f=lambda z,p,m:z*z*p*(1-p)/m/m
chk(f(1.96,.5,.04),'2','600.25')
chk(f'{f(1.645,.35,.02):,.1f}','raw','1,539.1')
chk(f(2.576,.5,.05),'1','663.6')
iv=zint1(312,480,.95)
chk(iv[0],'3','0.607')
chk(iv[1],'3','0.693')
chk(f(1.96,.65,.03),'1','971.1')
print('ok')
