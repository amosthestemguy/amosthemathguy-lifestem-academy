from chem import *
use('04-05')
# conjugate pairs differ by one H and one charge: (formula H count, charge)
for a,b in [((2,0),(1,-1)),((4,1),(3,0)),((1,-1),(0,-2)),((2,-1),(1,-2)),((2,0),(1,-1))]: assert a[0]-b[0]==1 and a[1]-b[1]==1
done()
