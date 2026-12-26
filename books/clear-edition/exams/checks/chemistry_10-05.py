from chem import *
use('10-05')
assert atoms('CH3CH2OH')[0]==atoms('CH3OCH3')[0]=={'C':2,'H':6,'O':1}
assert all(44<mm(f)<46.2 for f in ('CH3CH2CH3','CH3OCH3','CH3CH2OH'))
done()
