from chem import *
use('10-01')
E=E0
assert E['Cu']<E['Ag'] and E['Cu']>E['Zn'] and E['Mg']<0 and E['Cl2']>E['Br2']>E['I2'] and E['F2']>E['Cl2']
assert E['Al']<E['Mn']<E['Zn']<E['Cr']<E['Fe']<E['Cd']<E['Co']<E['Ni']<E['Sn']<E['Pb']<0
assert E['Zn']<E['Pb'] and E['Cu']>E['Fe'] and E['Ni']>E['Mg']
done()
