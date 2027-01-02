from chem import *
use('04-07')
ox=lambda total,lig:total-lig
assert [ox(1,-2),ox(-4,-6),ox(3,0),ox(-2,-4),ox(-3,-6),ox(2,-1),ox(2,-1)]==[3,2,3,2,3,3,3]
ck(3,'+3');ck(1.7e7,'1.7e7')
done()
