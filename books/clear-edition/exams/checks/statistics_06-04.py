# Checks exams/statistics/06-04.tex: every number is computed again from the data in the problem, then compared with the printed text.
# Letters of the right choices, in order: ACBDDABC. Idea questions (no number) were solved again by hand.
from _apstat import *
topic('exams/statistics/06-04.tex')
chk(112,'','112')
chk(48,'','48')
chk(7.2,'1','7.2')
s=sqrt(.21/160)
chk(s,'4','0.0362')
# picture or table drawn from the data: norm(.7,s,(),'$\\hat p$ if $H_0$ is true',[.63,.7,.77],w=5,h=1.6)
chk(.05,'2','0.05')
chk(.04,'3','0.040')
chk(sqrt(.21/100),'3','0.046')
chk(.4,'3','0.400')
chk(sqrt(.2/100),'3','0.045')
print('ok')
