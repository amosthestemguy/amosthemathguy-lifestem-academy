from chem import *
use('04-06')
ox=lambda q,rest,n:(q-rest)/n
assert [ox(0,2-8,1),ox(-2,-14,2),ox(1,4,1),ox(-1,-6,1),ox(0,-4,1),ox(-1,-6,1),ox(-2,-8,2),ox(0,3-8,1)]==[6,6,-3,5,4,5,3,5]
ck(6,'6')
# half-reactions are balanced for atoms and charge by done()
done()
