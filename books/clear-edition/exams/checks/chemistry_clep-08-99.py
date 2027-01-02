from chem import *
use('clep/08-99')
l=math.log10;ck(-l(.005),'2.30');ck(1e-3,'1.0e-3');ck(1e-5,'1.0e-5');x=math.sqrt(1.8e-6);ck(x,'1.3e-3');ck(14+l(x),'11.13');ck(-l(1.8e-5),'4.74')
done()
