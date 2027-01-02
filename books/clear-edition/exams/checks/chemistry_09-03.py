from chem import *
use('09-03')
l=math.log;RT=RJ*298/1000
ck(33/RT,'13.32');ck(math.exp(33/RT),'6.1e5');ck(RT*1000,'2478');ck(-l(1.8e-5),'10.93');ck(-RT*l(1.8e-5),'27.1');ck(l(.01),'-4.605');ck(RT*l(.01),'-11.4');ck(2.8+RT*l(.01),'-8.6')
assert 16.5<100/RT/l(10)<17.7;ck(math.exp(2/RT),'2');ck(math.exp(-2/RT),'0.4')
ck(-l(1.8e-10),'22.44');ck(-RT*l(1.8e-10),'55.6');ck(86.2-300.1,'-213.9')
ck(math.exp(10/RT),'57');ck(math.exp(-10/RT),'0.018');ck(-RT*l(1e5),'-28.5');ck(-RT*l(6.8e-4),'18.1');ck(-5+RT*l(100),'+6.4');ck(math.exp(-20000/RJ/500),'8.1e-3');ck(-15,'-15');ck(-RT*l(1.1e-10),'56.8');ck(math.exp((20+298*.05)/RT),'1.3e6');ck(RT*l(10),'5.7')
done()
