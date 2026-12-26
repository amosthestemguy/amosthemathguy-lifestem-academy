from chem import *
use('01-09')
q=dict(Al=3,O=-2,Ca=2,NO3=-1,Na=1,CO3=-2,Fe3=3,SO4=-2,Li=1,Mg=2,N=-3,NH4=1,PO4=-3,K=1,Cr2O7=-2,Cu=2,OH=-1,Sn=2,F=-1)
from math import gcd
def r(a,b):x,y=abs(q[b]),abs(q[a]);g=gcd(x,y);return x//g,y//g
assert r('Al','O')==(2,3) and r('Ca','NO3')==(1,2) and r('Na','CO3')==(2,1) and r('Fe3','SO4')==(2,3) and r('Li','O')==(2,1) and r('Mg','N')==(3,2) and r('NH4','PO4')==(3,1) and r('K','Cr2O7')==(2,1) and r('Cu','OH')==(1,2) and r('Al','SO4')==(2,3) and r('Ca','PO4')==(3,2) and r('Sn','F')==(1,2)
# names re-done by hand
done()
