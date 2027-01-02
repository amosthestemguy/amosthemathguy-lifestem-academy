from chem import *
use('02-05')
ck(614-348,'266')
# sigma/pi by atom count: sigma = atoms-1 for chains without rings; pi = rest
def sp(n,db,tb=0):return n-1,db+2*tb
assert sp(6,1)==(5,1) and sp(4,0,1)==(3,2) and sp(8,1)==(7,1) and sp(8,0)==(7,0) and sp(2,0,1)==(1,2) and sp(3,2)==(2,2) and sp(3,0,1)==(2,2) and sp(9,1)==(8,1) and sp(7,1,1)[1]==3
# lycopene C40H56: 13 C=C, 11 conjugated; hybridizations by hand from group counts
done()
