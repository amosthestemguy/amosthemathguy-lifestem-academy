from chem import *
use('07-03')
assert (2**2)/2==2 and 2/2**2==.5
# directions: moles of gas left/right and sign of dH
def vol(l,r):return 'left' if l<r else 'right' if l>r else 'none'
assert [vol(3,2),vol(1,2),vol(2,2),vol(1,1+1),vol(4,2)]==['right','left','none','left','right']
assert rxn(Hf,{'N2O4':1},{'NO2':2})>0 and rxn(Hf,{'SO2':2,'O2':1},{'SO3':2})<0
done()
