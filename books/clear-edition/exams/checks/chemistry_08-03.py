from chem import *
use('08-03')
l=lambda x:-math.log10(x);q=math.sqrt;W=1e-14
ck(W/4.9e-10,'2.0e-5');k=W/1.8e-5;ck(k,'5.6e-10');ck(q(k*.1),'7.5e-6');ck(l(q(k*.1)),'5.13');ck(14-l(q(k*.1)),'8.87');ck(q(k*.2),'1.1e-5');ck(l(q(k*.2)),'4.98');ck(W/4.3e-7,'2.3e-8')
ck(W/4.5e-4,'2.2e-11');ck(14-l(q(W/6.8e-4*.1)),'8.08');ck(l(q(k*.1)),'5.13');ck(14-l(q(W/4.9e-10*.1)),'11.15')
done()
